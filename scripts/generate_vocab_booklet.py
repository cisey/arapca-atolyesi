"""Build the selected digital-only vocabulary booklet from versioned course data."""
import copy, json, html, re
from pathlib import Path
from pypdf import PdfReader


def build_vocab_booklet(data, browser, out):
    data=copy.deepcopy(data)
    out=Path(out)
    E=html.escape
    # Short learning counterparts and cues keyed by stable source-card ID.
    override = {
        'p10-094': '…dığı şey ile; …ması nedeniyle',
        'p10-095': '…dığı şey hakkında / …den',
        'p10-096': '…dığı şeyde; konuda',
        'p10-098': '…dığı şeye; … için',
        'p10-099': '…dığı şeyden; …den dolayı',
        'p10-102': '… olduğunu; ki (bağlama göre)',
        'p10-103': 'Ancak; sadece',
        'p10-104': 'Sanki; …miş gibi',
        'p10-107': '…den; hakkında',
        'p10-110': 'İçin; ait (bağlama göre)',
        'p10-111': '…den; …dan; bir kısmı',
        'p10-112': '…e doğru; …e kadar',
        'p10-113': 'Hatta; …e kadar (bağlama göre)',
        'p10-114': 'Üstünde; üzerine; aleyhine',
        'p10-116': 'Ve (bağlama göre diğer görevler)',
        'p11-117': 'Gerçekleşme, vurgu veya ihtimal',
        'p11-118': '…ecek (gelecek zaman)',
        'p11-119': '…ecek (gelecek zaman)',
        'p11-122': 'Elbette; gerçekten (vurgu)',
        'p11-123': '…sın; …sin (emir lâmı)',
        'p11-124': 'Belirli isim takısı',
        'p11-128': 'Her; bütün; tümü',
        'p11-129': 'Gerçekten; şüphesiz',
        'p11-130': '… olduğunu; ki',
        'p11-131': 'Sanki; …miş gibi',
        'p11-135': 'Eğer; şayet (bağlama göre)',
        'p11-136': 'Nesne zamiri tabanı + ek',
        'p11-138': '…dığı zaman; henüz …madı',
        'p11-139': 'Eğer … olsaydı',
        'p12-142': 'Rab; sahip, terbiye eden (bağlama göre)',
        'p12-143': 'Çok merhametli',
        'p12-146': 'Çok şükreden / şükre karşılık veren',
        'p12-148': 'Çok bağışlayan',
        'p12-152': 'Vekil; güvenilip dayanılan',
        'p12-154': 'Son; ahiret (dişil biçim)',
        'p12-156': 'Güvenilir; emin',
        'p12-159': 'Tövbeleri çokça kabul eden',
        'p13-170': 'Daha çok; en çok; çoğu',
        'p13-173': 'Daha yakın; daha düşük / az',
        'p13-175': 'Daha doğru yolda; daha iyi rehber',
        'p13-176': 'Daha layık; öncelikli; daha yakın',
        'p13-179': 'Çok bilen; bilgisi geniş',
        'p13-184': 'Merhametli; esirgeyen',
        'p13-185': 'Pek büyük; çok ulu',
        'p13-187': 'Şerefli; değerli; cömert',
        'p13-188': 'Lütufkâr; incelikleri bilen',
        'p14-189': 'Resûl; elçi',
        'p14-190': 'Nebî; peygamber',
        'p14-191': 'Nebîler; peygamberler',
        'p14-205': 'Şeytan (çoğulu: şeytanlar)',
        'p14-206': 'Firavun',
        'p14-207': 'Âd kavmi',
        'p14-209': 'Ayet; işaret; mucize (bağlama göre)',
        'p14-210': 'Açık delil; açık kanıt',
        'p14-212': 'Koyun, keçi, sığır, deve gibi hayvanlar',
        'p14-218': 'Gündüz',
        'p15-221': 'Arkadaş; yoldaş; ... ehli (bağlama göre)',
        'p15-222': 'Akıbet; son; sonuç',
        'p15-226': 'Buluşma; kavuşma; görüşme',
        'p15-227': 'Belirlenmiş; adı konmuş',
        'p15-230': 'Vay haline; yazıklar olsun',
        'p15-234': 'Ücret; ödül; ecir (bağlama göre)',
        'p15-235': 'Belirlenmiş süre; ecel',
        'p15-237': 'Elem verici; acı veren',
        'p15-238': 'Sevap; ödül; mükâfat',
        'p15-240': 'Karşılık; ceza ya da mükâfat',
        'p15-241': 'Bahçe; cennet (bağlama göre)',
        'p15-244': 'Saat; zaman dilimi; kıyamet saati',
        'p16-246': 'Takvâ; Allah’a karşı gelmekten sakınma',
        'p16-247': 'Hak; gerçek; hakikat',
        'p16-250': 'Hamd; övgü ve şükür',
        'p16-251': 'Din; hesap/karşılık (bağlama göre)',
        'p16-252': 'Zekât; arınma (bağlama göre)',
        'p16-253': 'Şahit, tanık; şehit (bağlama göre)',
        'p16-256': 'Nur; ışık; aydınlık',
        'p16-257': 'Bir; kimse; eşsiz tek (bağlama göre)',
        'p16-260': 'Şahitlik; tanıklık; görünen (bağlama göre)',
        'p16-262': 'Ahit; söz; antlaşma',
        'p16-263': 'Gayb; görülmeyen, bilinmeyen',
        'p16-265': 'Kelime; söz',
        'p16-268': 'Bir (eril / dişil)',
        'p17-272': 'Hayır; iyilik; daha iyi / mal (bağlama göre)',
        'p17-276': 'Günah; sakınca; vebal',
        'p17-277': 'Haram; yasak; dokunulmaz (bağlama göre)',
        'p17-279': 'Hadis; söz; haber; anlatı',
        'p17-282': 'Otorite; yetki; delil (bağlama göre)',
        'p17-283': 'Lütuf; fazilet; üstünlük',
        'p17-285': 'Mülkiyet; hükümranlık',
        'p17-289': 'Azap; sıkıntı; güç/şiddet (bağlama göre)',
        'p17-291': 'Aynı; eşit; fark etmez (bağlama göre)',
        'p18-294': 'Baba; babacığım; babalar',
        'p18-295': 'Eş; çift; tür (bağlama göre)',
        'p18-299': 'Baba; anne ve baba (ikili)',
        'p18-306': 'Göz; su kaynağı (bağlama göre)',
        'p18-307': 'Gözler; bakışlar; görme yetileri',
        'p18-311': 'Göğüs; gönül (bağlama göre)',
        'p18-314': 'Nefis; kişi; benlik (bağlama göre)',
        'p19-321': 'Sırat; yol',
        'p19-322': 'Âlem; âlemler (çoğul)',
        'p19-324': 'Yerleşim yeri; kasaba, şehir',
        'p19-327': 'Mescit; cami',
        'p19-328': 'Yer; mevki/itibar (ikinci biçim)',
        'p19-329': 'Ümmet; topluluk; millet',
        'p19-330': 'Kavim; halk; topluluk',
        'p19-334': 'Dişi; kadın (bağlama göre)',
        'p19-335': 'Kul; köle (bağlama göre)',
        'p19-337': 'İnkâr edenler (bağlama göre)',
        'p19-340': 'Dost; koruyucu; veli (bağlama göre)',
        'p6-001': 'Bu (eril tekil)',
        'p6-002': 'Şu / o (eril tekil)',
        'p6-003': 'Bu (dişil tekil)',
        'p6-004': 'Şu / o (dişil tekil)',
        'p6-005': 'Bunlar (çoğul)',
        'p6-006': 'Şunlar / onlar (çoğul)',
        'p6-007': 'O ki (eril tekil)',
        'p6-008': 'O ki (dişil tekil)',
        'p6-009': 'Onlar ki (eril ya da karma çoğul)',
        'p6-010': 'Bu / bunlar (insan dışı çoğul)',
        'p6-011': 'Şu / şunlar (insan dışı çoğul)',
        'p6-012': 'O ki (insan dışı çoğul)',
        'p6-013': 'İlah yoktur',
        'p6-014': 'Ancak Allah (cc)',
        'p6-015': 'Hayır!; asla',
        'p6-016': 'Gelecek zaman olumsuzluğu',
        'p6-017': 'Geçmiş zaman olumsuzluğu',
        'p6-018': 'Olumsuzluk edatı (bağlama göre)',
        'p6-019': 'Değil (isim cümlesinde)',
        'p6-020': 'Evet (olumsuzluğu reddeden cevap)',
        'p6-023': 'Hariç; ancak (istisna)',
        'p7-025': 'Onun (eril tekil)',
        'p7-026': 'Onların (eril / karma çoğul)',
        'p7-027': 'Senin (eril tekil)',
        'p7-028': 'Sizin (eril / karma çoğul)',
        'p7-031': 'Onun (dişil tekil)',
        'p7-032': 'Onların (dişil çoğul)',
        'p7-033': 'Senin (dişil tekil)',
        'p7-034': 'İkisinin (ikili)',
        'p7-035': 'Siz ikinizin (ikili)',
        'p7-036': 'O (eril tekil)',
        'p7-037': 'Onlar (eril / karma çoğul)',
        'p7-038': 'Sen (eril tekil)',
        'p7-039': 'Siz (eril / karma çoğul)',
        'p7-042': 'O (dişil tekil)',
        'p7-043': 'Onlar (dişil çoğul)',
        'p7-044': 'Sen (dişil tekil)',
        'p8-049': 'Önünde; karşısında; öncesinde',
        'p8-052': 'Arkasında; ötesinde',
        'p8-057': 'Bulunduğu yerde; nerede',
        'p8-060': 'Kim; kimse (bağlama göre)',
        'p8-064': 'Kaç; nice (bağlama göre)',
        'p8-070': '… olmasaydı; neden …mıyor/madı?',
        'p9-071': '… sahibi (eril)',
        'p9-072': '… sahibi (dişil)',
        'p9-074': 'Ehl; aile; mensuplar',
        'p9-075': 'Aile; hanedan; yakın çevre',
        'p9-076': 'Dikkat!; …mez misiniz?',
        'p9-080': 'Örnek; mesel',
        'p9-081': 'Kimden; …kimseden',
        'p9-082': 'Önce; …den önce',
        'p9-085': '…dığı zaman (geçmiş)',
        'p9-086': '…ınca; …dığı zaman (koşul/zaman)',
        'p9-087': 'Sonra; ardından',
        'p9-090': 'Yanında; katında; nezdinde',
        'p9-093': '…mamak; …masın',
    }
    cue_override = {
        'p10-094': 'Soru biçimi بِمَ; burada araç veya sebep.',
        'p10-095': 'Soru biçimi عَمَّ; burada konu ya da ayrılma.',
        'p10-096': 'Soru biçimi فِيمَ; burada bir konu/yer.',
        'p10-098': 'Soru biçimi لِمَ; burada amaç, sebep ya da yönelme.',
        'p10-099': 'Soru biçimi مِمَّ; burada parça veya neden.',
        'p10-100': 'Bir konuya gelince… diye düşün; cevap çoğu zaman فَ ile.',
        'p10-108': 'Kutunun içinde anahtar var.',
        'p10-110': 'Birine ait bir şey veya onun için yapılan iş.',
        'p10-111': 'Evden çık veya bir grubun bir kısmı.',
        'p10-113': 'Bir zamanın sonuna kadar; bağlama göre.',
        'p10-114': 'Üzerine koy; bazen birine yüklenen sorumluluk.',
        'p10-116': 'Bağlama göre bağlaç ya da yemin edatı.',
        'p11-117': 'Fiilin zamanı ve cümle bağlamına bak.',
        'p11-118': 'Fiile bitişik gelecek eki; kesin yakınlık kuralı yok.',
        'p11-119': 'Ayrı yazılan gelecek edatı; kesin uzaklık kuralı yok.',
        'p11-122': 'Vurgu için لَ; لِ ile karıştırma.',
        'p11-123': 'Bir başkası yapsın: muzâriyi cezm eder.',
        'p11-128': 'Her bir kişi veya bütün grup.',
        'p11-129': 'Cümleyi gerçekten diye vurgula; tek başına yemin değildir.',
        'p11-135': 'Şart kurar; إِلَّا ile olumsuzluk da olabilir.',
        'p11-136': 'إِيَّاكَ: seni/sana; fiilden önce vurgu oluşturabilir.',
        'p11-138': 'Geçmiş olayın zamanı veya henüz gerçekleşmemiş eylem.',
        'p11-139': 'Gerçekleşmemiş varsayım ya da bağlama göre keşke.',
        'p12-142': "Fâtiha 1:2'de âlemlerin Rabbi.",
        'p12-143': 'Rahmet ve merhamet kavramını hatırla.',
        'p12-146': "Kulun şükrü; Allah'ın şükre mükâfat vermesi.",
        'p12-148': 'Bağışlama anlamını güçlü biçimde hatırla.',
        'p12-152': 'Bir işi güvenilerek kendisine bırakılan.',
        'p12-154': 'Âhir son, âhiret ahiret; آخَر diğer ile karıştırma.',
        'p12-156': 'Güvenilir kişi; örneğin Şuarâ 26:107.',
        'p12-159': 'Allah için tövbeleri kabul eden; kul için çok tövbe eden.',
        'p13-170': 'Bir topluluğun çoğu veya daha büyük miktar.',
        'p13-173': 'Mesafe, miktar veya düzey karşılaştırması.',
        'p13-176': 'Birine daha yakın veya daha çok hak sahibi.',
        'p13-179': 'Çok bilgi sahibi; عَلِيم ile عَالِم farklı kalıplardır.',
        'p13-184': 'Rahmet; غَفُور ise bağışlama anlamında.',
        'p13-185': 'Büyüklük anlamı; kararlılık (عَزْم) ile karıştırma.',
        'p13-187': 'Değerli bir şey veya cömert bir kişi.',
        'p13-188': 'İncelik, lütuf ve en gizli ayrıntıları bilme; bağlama göre.',
        'p14-189': 'Elçi; çoğulu رُسُل.',
        'p14-190': 'Peygamber anlamını hatırla.',
        'p14-191': 'İlk iki biçim hâl ekleriyle değişir; üçüncüsü kırık çoğuldur.',
        'p14-205': 'Olumsuz telkin için uyarı simgesi; İblis özel addır.',
        'p14-209': 'Kur’an ayeti veya bir işaret/delil; bağlama bak.',
        'p14-210': 'Bir iddiayı açıklığa kavuşturan kanıt.',
        'p14-218': 'Gece değil, gündüz vakti.',
        'p15-221': 'Ashâb-ı Kehf: mağara arkadaşları / mağara ehli.',
        'p15-226': 'Buluşmak, karşılaşmak veya kavuşmak.',
        'p15-227': 'Zamanı önceden belirlenmiş bir vade.',
        'p15-230': 'Bir kınama veya uyarı ifadesi.',
        'p15-234': 'Emeğin karşılığı; evlilik bağlamında mehir de olabilir.',
        'p15-235': 'Belirli bir sürenin sonu veya vadesi.',
        'p15-238': '3:145’te dünya ve ahiret mükâfatı.',
        'p15-241': 'Bahçe ile ahiretteki Cennet; bağlama bak.',
        'p15-244': 'Saatten bahsederken bağlama bak: zaman veya kıyamet.',
        'p16-246': 'Sakınma ve Allah’a karşı sorumluluk bilinci.',
        'p16-247': 'Hakikat ya da birinin hakkı; bağlama göre.',
        'p16-250': 'Fâtiha 1:2’de Allah’a övgü ve hamd.',
        'p16-251': 'Bağlamına göre din veya karşılık/hesap.',
        'p16-252': 'Zekât ibadeti; 18:81’de arınma/temizlik anlamı.',
        'p16-253': 'Tanıklık anlamı ile şehit anlamını ayır.',
        'p16-256': 'Karanlığı aydınlatan ışık.',
        'p16-257': 'Parantezdeki biçim dişil ‘bir’; bağlama göre.',
        'p16-260': 'Gayb ile görünen arasındaki karşıtlığı 59:22’de hatırla.',
        'p16-262': 'Verilen söz veya yapılan antlaşma.',
        'p16-263': 'Duyularla veya bilginle erişemediğin şey.',
        'p16-265': 'Bir söz veya kelime; bağlamını oku.',
        'p16-268': 'Bir sayısını iki dilbilgisel biçimle hatırla.',
        'p17-272': '2:180’de mal; diğer bağlamlarda iyilik ve daha hayırlı.',
        'p17-276': 'لَا جُنَاحَ: bir sakınca, günah yok.',
        'p17-277': 'Mescid-i Haram: dokunulmaz; diğer bağlamda yasak.',
        'p17-279': 'Kur’an’da söz/haber; yalnız hadis rivayeti anlamına gelmez.',
        'p17-282': 'Yetki veya delil olarak düşün.',
        'p17-283': 'Bir nimet/lütuf veya üstünlük.',
        'p17-285': 'Sahiplik veya egemenlik alanını düşün.',
        'p17-287': 'İki hâl biçimi; ikisi de hepsi anlamında.',
        'p17-289': 'Güçlü bir etki, sıkıntı veya azap.',
        'p17-291': 'İki seçeneğin eşit olduğunu düşün.',
        'p18-294': 'Baba, hitap biçimi ve çoğul babalar.',
        'p18-295': 'Eşleşen iki kişi ya da bir tür düşün.',
        'p18-299': 'Baba ile iki ebeveyni bildiren biçimi ayır.',
        'p18-306': 'Göz veya pınar; bağlama bak (76:6; 90:8).',
        'p18-311': 'Göğüste saklanan duyguları düşün.',
        'p18-313': 'Yürüyen ayak رِجْلٌ; adam رَجُل.',
        'p18-314': 'Kişinin kendisi ve benliği; 2:48’de kişi/can.',
        'p19-321': 'Fâtiha 1:6’daki doğru yolu hatırla.',
        'p19-322': 'Fâtiha 1:2’deki âlemleri hatırla.',
        'p19-324': 'Bir kasaba veya şehir; yalnız küçük köy demek değildir.',
        'p19-328': 'Haritadaki yer ile toplumsal mevkiyi ayır.',
        'p19-329': 'Ortak özellik taşıyan bir topluluğu düşün.',
        'p19-330': 'Bir halkı veya topluluğu düşün.',
        'p19-334': 'Yalnız kadın değil, genel olarak dişi.',
        'p19-335': 'Kulluk veya kölelik; 16:75’te köle, 17:1’de kul.',
        'p19-337': "57:20'de ‘çiftçiler’ şeklinde de karşılanır.",
        'p19-340': 'Koruyan ya da yakınlık gösteren kişi; bağlama bak.',
        'p6-001': 'Yakındaki kitabı göster: bu kitap.',
        'p6-002': 'Uzaktaki kitabı göster: şu kitap.',
        'p6-003': 'Yakındaki dişil isim: bu.',
        'p6-004': 'Uzaktaki dişil nesne: şu.',
        'p6-005': 'Yakındaki arkadaş grubu: bunlar.',
        'p6-006': 'Uzakta bulunan insan grubu: şunlar.',
        'p6-007': 'O ki çalışıyor: yaptığı işle tanıt.',
        'p6-008': 'O ki okuyor: yaptığı işle tanıt.',
        'p6-009': 'Onlar ki çalışıyorlar: bir grup.',
        'p6-010': 'Yakındaki kitaplar: bunlar.',
        'p6-011': 'Uzaktaki kitaplar: şunlar.',
        'p6-012': 'Cansız çoğul isme bağlanan açıklama.',
        'p6-013': 'Tevhid ifadesi iki kart birlikte okunur.',
        'p6-014': 'Önceki kartla birlikte: ancak Allah vardır.',
        'p6-016': 'Muzâri fiilde geleceğe yönelik olumsuzluk.',
        'p6-017': 'Muzâri fiille geçmiş olumsuzluk.',
        'p6-018': 'Olumsuzluk; başka bağlamlarda soru veya ilgi zamiri olabilir.',
        'p6-019': 'İsim cümlesinde olumsuzluk; parantezdeki biçim dişildir.',
        'p7-026': 'Karma grupta da kullanılır; ekin görevi bağlama bağlı.',
        'p7-028': 'Birden çok kişiye seslen: siz; karma grupta da.',
        'p7-029': 'İsimde benim; fiilde nesne eki biçimi farklı olabilir.',
        'p7-030': 'İsimde bizim; fiilde biz veya bizi anlamı olabilir.',
        'p7-031': 'Dişil isim ve insan dışı çoğulda da kullanılabilir.',
        'p7-042': 'Dişil isim veya insan dışı çoğul: o.',
        'p8-049': 'Yer veya zaman bağlamına bak: önünde / öncesinde.',
        'p8-052': 'Duvarın arkası veya sınırın ötesi.',
        'p8-057': 'Bulunduğu yeri düşün; حيثما ayrı biçimdir.',
        'p8-060': 'Kapıyı kim çaldı? مِنْ ile karıştırma.',
        'p8-064': 'Kaç kitap? Bazen nice anlamında.',
        'p8-070': 'Olmayan bir koşulu ya da teşvik sorusunu düşün.',
        'p9-071': 'Cümledeki görevine göre üç biçimi var.',
        'p9-072': 'Dişil isimle sahiplik özelliğini bağla.',
        'p9-073': 'Bir grup bilgi sahibi; bazı yazılı harfler okunmaz.',
        'p9-074': 'Ev halkı veya bir topluluğa mensup kişiler.',
        'p9-075': 'Bir ailenin ya da hanedanın mensupları.',
        'p9-076': 'Dikkat çağrısı veya olumsuz soru.',
        'p9-077': 'Övgü fiili; نَعَمْ (evet) ile karıştırma.',
        'p9-080': 'Örnek veya mesel; مِثْل (benzer) ile karıştırma.',
        'p9-081': 'Kimden? veya … kimseden; bağlama bak.',
        'p9-082': 'İkinci işten önceki zamanı düşün.',
        'p9-087': 'Bir olay bitti, ardından diğeri.',
        'p9-090': 'Birinin yanında; مِنْ لَدُنْ ile birinin katından.',
        'p9-093': 'أَنْ + لَا: bir işin yapılmaması.',
    }
    groups=data['vocabGroups'];
    def tr_title(text):
     return re.sub(r'(?<!\S)([a-zçğıöşü])',lambda m:{'i':'İ','ı':'I'}.get(m[1],m[1].upper()),text)
    for g in groups:
     g['topic']=g['topic'].replace('(sol)','(1)').replace('(sağ)','(2)')
     if g['id']=='g11':g['topic']='Fiil ve isim ekleri'
     g['topic']=tr_title(g['topic']);g['category']=tr_title(g['category'])
    allcards=data['vocab']; assert len(groups)==28 and len(allcards)==340
    sheets=[]; ids=[]; cardPages=[]
    # A released, verified comic link belongs only to its matching group page.
    comic_topics={'g4': 'https://cisey.github.io/arapca-atolyesi/kutuphanede-gonullu-ekip.html', 'g5': 'https://cisey.github.io/arapca-atolyesi/kayip-anahtarin-pesinde.html', 'g6': 'https://cisey.github.io/arapca-atolyesi/mavi-defter-nerede.html', 'g15': 'https://cisey.github.io/arapca-atolyesi/bir-senlik-on-iki-karsilastirma.html', 'g16': 'https://cisey.github.io/arapca-atolyesi/firtinadan-sonra.html', 'g18': 'https://cisey.github.io/arapca-atolyesi/bir-gun-bin-isaret.html', 'g23': 'https://cisey.github.io/arapca-atolyesi/bir-iyilik-gunu.html', 'g24': 'https://cisey.github.io/arapca-atolyesi/bir-bahcenin-bereketi.html', 'g25': 'https://cisey.github.io/arapca-atolyesi/bir-album-uc-nesil.html', 'g26': 'https://cisey.github.io/arapca-atolyesi/keremin-iyilik-gunu.html', 'g27': 'https://cisey.github.io/arapca-atolyesi/evden-kasabaya.html', 'g28': 'https://cisey.github.io/arapca-atolyesi/toplulugun-sozlugu.html'}
    def pagination(i,group=None):
     link=f'<a href="{E(comic_topics[group])}">Çizgiromanla çalış →</a>' if group in comic_topics else ''
     return f'<footer><span>{link}</span><strong>{i:02d} / 31</strong></footer>'
    def intro(i,kind,inner):return f'<main class="sheet {kind}">{inner}{pagination(i)}</main>'
    coverbody="<main class=\"sheet digital-cover mosaic-cover\"><div class=\"top\"><div class=\"brand\" lang=\"ar\">ع</div><div class=\"line\"></div></div><div class=\"copy\"><h1>Kur’an’da<br>En Sık Geçen<br>Kelimeler</h1><p>Kelime Çalışma Kartları</p></div><div class=\"mosaic\"><div class=\"tile\"><span class=\"ico\">☀️</span><span class=\"ar\" lang=\"ar\" dir=\"rtl\">شَمْس</span><span class=\"tr\">güneş</span></div><div class=\"tile\"><span class=\"ico\">💧</span><span class=\"ar\" lang=\"ar\" dir=\"rtl\">مَاء</span><span class=\"tr\">su</span></div><div class=\"tile\"><span class=\"ico\">📖</span><span class=\"ar\" lang=\"ar\" dir=\"rtl\">كِتَاب</span><span class=\"tr\">kitap</span></div><div class=\"tile\"><span class=\"ico\">🌙</span><span class=\"ar\" lang=\"ar\" dir=\"rtl\">قَمَر</span><span class=\"tr\">ay</span></div></div></main>"
    covercss=".digital-cover{background:#f5f2eb;justify-content:space-between}.digital-cover .top{height:27mm;display:flex;align-items:center;justify-content:space-between}.digital-cover .brand{height:24mm;width:24mm;border-radius:7mm;background:#176a5e;color:white;font-size:45pt}.digital-cover .top .line{background:#176a5e;width:34mm;height:1mm}.digital-cover .copy{padding:7mm 0 5mm}.digital-cover h1{font-size:42pt}.digital-cover p{color:#58645e}.digital-cover .mosaic{display:grid;grid-template-columns:repeat(2,1fr);grid-template-rows:repeat(2,1fr);gap:4mm;height:122mm}.digital-cover .tile{border:1px solid #d6ddd4;background:#fffdf8;border-radius:10mm;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:2mm}.digital-cover .tile:nth-child(2),.digital-cover .tile:nth-child(3){background:#e2f0e8}.digital-cover .tile .ico{font-family:\"Segoe UI Emoji\";font-size:30pt}.digital-cover .tile .ar{font-family:\"Traditional Arabic\",\"Segoe UI\",sans-serif;font-size:33pt;color:#176a5e;font-weight:700;line-height:1.05}.digital-cover .tile .tr{font-size:13pt;color:#58645e;font-weight:600}"
    covercss+='.digital-cover{width:210mm;height:297mm;position:relative;overflow:hidden;padding:15mm 15mm 13mm;display:flex;flex-direction:column;isolation:isolate}.digital-cover h1{font-size:42pt;line-height:1.09;letter-spacing:-1.5pt;margin:0;font-weight:750;color:#252d2b}.digital-cover p{font-size:16pt;line-height:1.4;margin:6mm 0 0;letter-spacing:.05pt;font-weight:500}.digital-cover .brand{font-family:"Traditional Arabic","Segoe UI",sans-serif;line-height:1;display:grid;place-items:center;font-weight:600}.digital-cover .line{border-radius:99px}.digital-cover .ar{min-width:0;flex:none;text-align:center;white-space:nowrap}'
    sheets.append(coverbody)

    tocrows=[]
    for i,g in enumerate(groups,3):
     count=sum(c['group']==g['id'] for c in allcards)
     tocrows.append(f'<a class="tocrow" href="#{g["id"]}"><span class="tocnum">{i-2:02d}</span><span class="toctext"><b>{E(g["topic"])}</b><small>{E(g["category"])} · {count} kart</small></span><strong>{i:02d}</strong></a>')
    sheets.append(intro(2,'toc','<header><h2>İçindekiler</h2></header><p class="tocintro">Arapça kelimeyi oku, karşılığını ve hatırlatıcı ikonu hatırla. Her gün bir konu seç.</p><div class="tocgrid"><div>'+''.join(tocrows[:14])+'</div><div>'+''.join(tocrows[14:])+'</div></div><a class="tocsource" href="#source">Kaynak Ve Teşekkür <b>31</b></a>'))
    for i,g in enumerate(groups,3):
     rows=[c for c in allcards if c['group']==g['id']]
     cardPages.append({'page':i,'group':g['id'],'ids':[c['id'] for c in rows]})
     items=[]; dense=len(rows)>12
     for j,c in enumerate(rows):
      k=c['id'];ids.append(k)
      if g['id']=='g1':
       meaning=override[k];mnemonic=cue_override[k];ico='📚' if k in ('p6-010','p6-011') else c['visual']
      else:
       meaning=override.get(k,c.get('learningCounterpart') or c['tr'])
       mnemonic=cue_override.get(k,c.get('mnemonic','')).replace('; kişiyi resmetme.','.').replace('; kişiyi tasvir etme.','.')
       ico=c.get('visual','✦')
       if c.get('addedName'):mnemonic=''
      items.append(f'<article class="card" data-card="{E(k)}"><div class="head"><div class="icon" aria-hidden="true">{E(ico)}</div><div class="ar" lang="ar" dir="rtl">{E(c["ar"])}</div></div><div class="meaning">{E(meaning)}</div><div class="mnemonic">{E(mnemonic)}</div></article>')
     note='<div class="legend">Eril/dişil, ismin dilbilgisel türüdür; yalnız erkek/kadın anlamına gelmez.</div>' if g['id']=='g1' else '<div class="legend">Ekler fiil, isim ve edata göre farklı görevler üstlenebilir.</div>' if g['id']=='g3' else '<div class="legend">Özel adların Arapça yazımını Türkçedeki karşılığıyla eşleştir.</div>' if g['id']=='g17' else ''
     cols=3 if dense else 2; nr=(len(rows)+cols-1)//cols
     sheets.append(f'<main id="{g["id"]}" class="sheet topic {"dense" if dense else ""}"><header><div class="sub"><h2>{E(g["topic"])}</h2><span class="count">{E(g["category"])} · {len(rows)} kart</span></div>{note}</header><section class="grid" style="grid-template-columns:repeat({cols},minmax(0,1fr));grid-template-rows:repeat({nr},minmax(0,1fr))">'+''.join(items)+'</section>'+pagination(i,g['id'])+'</main>')
    assert ids==[c['id'] for g in groups for c in allcards if c['group']==g['id']] and len(set(ids))==340
    sheets.append(intro(31,'sources','''<header id="source"><h2>Kaynak Ve Teşekkür</h2></header><div class="sourcepanel"><span class="eyebrow">ANA KAYNAK</span><h3>Kur’an-ı Kerim’de En Sık Geçen 500 Kelime</h3><p>Dilimizde olmayan 275 kelime. İlim Talibi.</p><p>Bu kitapçık, kaynak kitabın basılı 1–14. sayfalarındaki kelimelerden 340 çalışma kartı oluşturur. İkonlar ve çağrışımlar öğrenmeye yardımcı olmak için eklenmiştir. 340 kart, 340 farklı kök veya 500 kelimenin tamamı anlamına gelmez.</p><p><a href="https://www.ilimtalibi.com/FileUpload/ks438996/File/kuran_500_kelime_v3_p.pdf">Orijinal PDF dosyasını aç</a> · <a href="https://www.ilimtalibi.com/">İlim Talibi</a></p></div><div class="sourcepanel thanks"><span class="eyebrow">TEŞEKKÜR</span><p>İlim Talibi ekibine, öğrenme çalışmalarına katkıları ve 27 Aralık 2026 tarihinde verdikleri kullanım izni için teşekkür ederiz.</p></div><div class="sourcepanel"><span class="eyebrow">ÇALIŞMA NOTU</span><p>Kartlardaki Türkçe karşılıklar ve çağrışımlar, kelimeleri tanımak içindir; her ayette aynı anlam geçerli olmayabilir. Bazı özel adların Türkçe karşılıkları ve kısa dilbilgisi açıklamaları sonradan eklenmiştir. Kaynak yazımı ve öğrenme karşılığı farklı olduğunda ayrıntıları çevrimiçi kaynak ve denetim kayıtlarından inceleyebilirsin. Tüm kartlar için uzman denetimi henüz tamamlanmamıştır.</p><p><a href="https://cisey.github.io/arapca-atolyesi/">Çevrimiçi çalışma sayfası</a> · <a href="https://cisey.github.io/arapca-atolyesi/kaynaklar.html">Kaynaklar ve kullanım izni bilgisi</a></p></div>'''))
    css="@page{size:A4;margin:0}*{box-sizing:border-box}html,body{margin:0;background:#fff;color:#172b27;font-family:\"Segoe UI\",Arial,sans-serif;-webkit-print-color-adjust:exact;print-color-adjust:exact}\n.sheet{width:210mm;height:297mm;padding:9.5mm 10.5mm 8.5mm;display:flex;flex-direction:column;background:#fbfaf6}\nheader{display:flex;flex-direction:column;padding:0 0 3.3mm;border-bottom:1px solid #b4c9bd;gap:1.3mm;margin-bottom:3.5mm}\nh1{font-size:17pt;font-weight:700;color:#246552;margin:0;letter-spacing:-.3pt}\n.sub{display:flex;align-items:baseline;justify-content:space-between;gap:2mm}h2{font-size:14pt;margin:0;font-weight:650;color:#1e322c}.count{font-size:9pt;color:#647771}\n.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));grid-template-rows:repeat(6,minmax(0,1fr));gap:2.4mm 2.6mm;flex:1;min-height:0}\n.card{border:1px solid #d6e2da;background:#fff;border-radius:3.5mm;padding:2.7mm 3.7mm 2.6mm;display:flex;flex-direction:column;min-height:0;gap:1.25mm;justify-content:center;overflow:hidden;break-inside:avoid}\n.head{display:flex;align-items:center;justify-content:space-between;gap:2mm;min-height:13mm}\n.icon{flex:0 0 14mm;width:14mm;height:14mm;border-radius:2.8mm;background:#e7f2eb;display:flex;align-items:center;justify-content:center;font-size:26pt;font-family:\"Segoe UI Emoji\",\"Segoe UI Symbol\",sans-serif}\n.ar{font-family:\"Arabic Typesetting\",\"Traditional Arabic\",\"Segoe UI\",sans-serif;font-size:30pt;font-weight:bold;text-align:right;line-height:1.12;color:#17352d;min-width:0;flex:1}\n.meaning{font-size:13pt;font-weight:700;line-height:1.14;margin:0;color:#214f42}\n.source{font-size:8.2pt;color:#667471;line-height:1.16}\n.mnemonic{font-size:10pt;color:#63746c;line-height:1.19;margin-top:1mm;font-weight:400}\n.note{font-size:8.8pt;line-height:1.17;color:#66736d}\n .legend{font-size:8.2pt;color:#65746c;margin-top:.3mm} footer{display:flex;justify-content:space-between;padding-top:2.5mm;margin-top:3.2mm;border-top:1px solid #cfdbd1;font-size:8.1pt;color:#63746c}\na{color:#346e5a;text-decoration:underline}.draft{color:#8b5c20}\n"+'''
    .sheet:not(:last-child){break-after:page}.sheet:last-child{break-after:auto}
    header{gap:1mm;margin-bottom:3mm;padding-bottom:2.4mm}h2{font-size:19pt}
    .topic .grid{flex:1;min-height:0}.topic footer{font-size:9pt;padding-top:1.8mm;margin-top:2.5mm}
    .topic .card{overflow:visible}.topic .ar{overflow-wrap:anywhere}
    .dense .card{padding:2mm;gap:.9mm}.dense .head{gap:1mm;min-height:9mm}
    .dense .icon{flex-basis:10mm;width:10mm;height:10mm;font-size:20pt}.dense .ar{font-size:22pt}
    .dense .meaning{font-size:10.5pt}.dense .mnemonic{font-size:8.4pt;margin-top:.6mm}
    .tocintro{color:#59746a;font-size:11pt;margin:0 0 4mm}
    .tocgrid{display:grid;grid-template-columns:1fr 1fr;gap:5mm;flex:1;min-height:0}
    .tocrow{height:16.1mm;display:flex;align-items:center;gap:2mm;border-bottom:1px solid #cfdbd1;text-decoration:none;color:#214f42}
    .tocnum{font-size:9pt;color:#749183;font-weight:bold}.toctext{flex:1;min-width:0}.toctext b{font-size:10.6pt;display:block;line-height:1.1}.toctext small{font-size:7.8pt;color:#65746c;display:block;line-height:1.2;margin-top:.7mm}.tocrow strong{font-size:10pt;text-align:right}
    .tocsource{display:flex;justify-content:space-between;background:#e7f2eb;border-radius:3mm;padding:3mm;text-decoration:none;font-size:11pt;margin-top:5mm}
    .sourcepanel{padding:6mm 7mm;border:1px solid #d6e2da;border-radius:5mm;background:#fff;margin:3mm 0 2mm}.sourcepanel h3{font-size:18pt;color:#214f42;margin:2mm 0}.sourcepanel p{font-size:12pt;line-height:1.5;margin:2mm 0}.eyebrow{font-size:10pt;color:#246552;font-weight:700;letter-spacing:1px}.thanks{background:#e9f4eb}.sources footer{margin-top:auto}
    '''
    css+=covercss
    doc='<!doctype html><html lang="tr"><meta charset="UTF-8"><title>Kur’an’da En Sık Geçen Kelimeler</title><style>'+css+'</style><body>'+''.join(sheets)+'</body></html>'

    page=browser.new_page(viewport={'width':794,'height':1123},device_scale_factor=1.5)
    page.route('**/*',lambda r:r.abort())
    page.set_content(doc); page.evaluate('document.fonts.ready');page.emulate_media(media='print')
    # fit only outlier Arabic and text, never clip
    result=page.evaluate("""()=>{const cards=[...document.querySelectorAll('.card')];for(const c of cards){const a=c.querySelector('.ar'),m=c.querySelector('.meaning'),n=c.querySelector('.mnemonic');let f=parseFloat(getComputedStyle(a).fontSize);while((a.getBoundingClientRect().height>c.clientHeight*.48||a.scrollWidth>a.clientWidth+1)&&f>20){f-=1;a.style.fontSize=f+'px'};for(let i=0;i<12 && c.scrollHeight>c.clientHeight+1;i++){let v=parseFloat(getComputedStyle(m).fontSize),w=parseFloat(getComputedStyle(n).fontSize);if(v>12)m.style.fontSize=(v-.5)+'px';if(w>10.5)n.style.fontSize=(w-.4)+'px'}};return {cards:cards.length,overflow:cards.filter(c=>c.scrollHeight>c.clientHeight+2||c.scrollWidth>c.clientWidth+2).map(c=>c.dataset.card),pages:[...document.querySelectorAll('.sheet')].map(s=>({id:s.id||s.className,overflow:s.scrollHeight>s.clientHeight+2||s.scrollWidth>s.clientWidth+2,children:[...s.children].filter(x=>x.getBoundingClientRect().bottom>s.getBoundingClientRect().bottom+1).map(x=>x.className)}))}}""")
    print('LAYOUT',json.dumps(result,ensure_ascii=False),flush=True)
    assert result['cards']==340 and not result['overflow'] and not any(x['overflow'] or x['children'] for x in result['pages'])
    pdf=out/'kelime-kartlari.pdf';page.pdf(path=str(pdf),prefer_css_page_size=True,print_background=True)
    assert page.locator('article.card').evaluate_all('(els)=>els.map(e=>e.dataset.card)')==ids
    assert page.locator('article.card .ar').all_text_contents()==[c['ar'] for g in groups for c in allcards if c['group']==g['id']]
    (out/'kelime-kartlari.html').write_text(page.content(),encoding='utf-8')
    page.close()

    reader=PdfReader(pdf)
    assert len(reader.pages)==31
    assert len(reader.pages[1].get('/Annots',[]))==29
    assert len(reader.pages[-1].get('/Annots',[]))==4
    return cardPages
