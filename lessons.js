const LESSONS = [
  {
    "title": "Besmele · edat ve isim tamlaması",
    "ar": "بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ",
    "focus": "بِ harf-i ceri isme bitişir. İsim ile Allah arasında isim tamlaması kurulur.",
    "sura": "Fâtiha",
    "verse": 1,
    "words": [
      {
        "ar": "بِسْمِ",
        "role": "edat",
        "note": "بِ ‘ile/vasıtasıyla’ edatıdır; اِسْم ‘isim/ad’. Edattan sonra gelen isim burada esrelidir; Allah lafzıyla tamlama kurar.",
        "parts": "بِ + اِسْم"
      },
      {
        "ar": "اللَّهِ",
        "role": "isim",
        "note": "Özel isim. Önceki isim kelimesinin tamlayanı, yani muzâfun ileyh olduğu için mecrurdur.",
        "parts": ""
      },
      {
        "ar": "الرَّحْمَٰنِ",
        "role": "sıfat",
        "note": "Allah lafzıyla bağlantılı niteleme, esreyle biter. İki rahmet isminin ayrıntılı anlamını bu ders keskin bir kurala indirgemez.",
        "parts": ""
      },
      {
        "ar": "الرَّحِيمِ",
        "role": "sıfat",
        "note": "Önceki nitelemeyle aynı gramer ilişkisinde, mecrur. Rahmetle ilgili isimdir.",
        "parts": ""
      }
    ],
    "questions": [
      {
        "prompt": "بِسْمِ başındaki بِ hangi görevde?",
        "options": [
          "Geçmiş zaman fiili",
          "Harf-i cer / edat",
          "Çoğul kişi zamiri"
        ],
        "correct": 1,
        "explanation": "بِ isimle birleşir, burada ‘adıyla’ karşılığı kurar."
      },
      {
        "prompt": "بِسْمِ اللَّهِ ifadesi kimin adıyla anlamı taşır?",
        "options": [
          "Allah'ın adı",
          "Konuşanın adı",
          "Bir günün adı"
        ],
        "correct": 0,
        "explanation": "İsim ile Allah lafzı tamlama oluşturur."
      },
      {
        "prompt": "الرَّحْمَٰنِ ve الرَّحِيمِ bu ayette hangi görevi üstlenir?",
        "options": [
          "Emir fiilleri",
          "Soru kelimeleri",
          "Allah'ı niteleyen isim/sıfatlar"
        ],
        "correct": 2,
        "explanation": "İkisi de rahmetle ilgili nitelemelerdir."
      }
    ]
  },
  {
    "title": "Övgü · isim cümlesi ve aitlik",
    "ar": "الْحَمْدُ لِلَّهِ رَبِّ الْعَالَمِينَ",
    "focus": "الْحَمْدُ cümlenin başlangıç ismidir. لِلَّهِ ile aitlik ilişkisi kurulur; رَبِّ الْعَالَمِينَ isim tamlamasıdır.",
    "sura": "Fâtiha",
    "verse": 2,
    "words": [
      {
        "ar": "الْحَمْدُ",
        "role": "isim",
        "note": "الْ ismi belirli yapar; isim cümlesinde mübteda, ötreyle merfûdur. Hamd, şükürle ilişkili ama nüanslıdır.",
        "parts": "الْ + حَمْدُ"
      },
      {
        "ar": "لِلَّهِ",
        "role": "edat",
        "note": "لِ harf-i ceridir; burada aitlik kurar. Allah lafzı mecrurdur; bütün edat grubu isim cümlesinde haberdir.",
        "parts": "لِ + اللَّهِ"
      },
      {
        "ar": "رَبِّ",
        "role": "isim",
        "note": "Allah'ı niteleyen mecrur isim. Ardındaki âlemler kelimesiyle tamlama oluşturur.",
        "parts": ""
      },
      {
        "ar": "الْعَالَمِينَ",
        "role": "isim",
        "note": "Çoğul anlamlı isim; رَبِّ ile tamlamada ikinci unsur, mecrur. Sonundaki ـِينَ burada cer hâlini gösterir.",
        "parts": "الْ + عَالَمِينَ"
      }
    ],
    "questions": [
      {
        "prompt": "الْحَمْدُ başındaki الْ ne yapar?",
        "options": [
          "Emir kipi yapar",
          "Olumsuzluk katar",
          "İsmi belirli yapar"
        ],
        "correct": 2,
        "explanation": "الْ belirlilik takısıdır."
      },
      {
        "prompt": "لِلَّهِ içindeki لِ burada hangi ilişkiyi bildirir?",
        "options": [
          "Geçmiş zaman",
          "Aitlik",
          "Soru"
        ],
        "correct": 1,
        "explanation": "Allah'a ait oluşu ifade eden edat grubudur."
      },
      {
        "prompt": "رَبِّ الْعَالَمِينَ yapısı hangisidir?",
        "options": [
          "İsim tamlaması",
          "İki emir",
          "Olumsuz fiil"
        ],
        "correct": 0,
        "explanation": "İki isim tamlama kurar."
      }
    ]
  },
  {
    "title": "Rahmet nitelemeleri · önceki cümleyle bağlantı",
    "ar": "الرَّحْمَٰنِ الرَّحِيمِ",
    "focus": "Ayet sonu, dilbilgisel bağın mutlaka bittiği anlamına gelmez. Bu iki niteleme önceki Allah lafzına bağlıdır.",
    "sura": "Fâtiha",
    "verse": 3,
    "words": [
      {
        "ar": "الرَّحْمَٰنِ",
        "role": "sıfat",
        "note": "Allah'ı rahmet yönünden niteleyen mecrur isim/sıfat; önceki bağlantı sürer.",
        "parts": ""
      },
      {
        "ar": "الرَّحِيمِ",
        "role": "sıfat",
        "note": "Rahmetle ilgili ikinci ilahî niteleme; mecrur. Ayrıntılı teolojik açıklama kapsam dışında.",
        "parts": ""
      }
    ],
    "questions": [
      {
        "prompt": "3. ayetteki iki kelime hangi adla bağlantılıdır?",
        "options": [
          "Yevm (gün)",
          "Allah lafzı",
          "Konuşanın kişi zamiri"
        ],
        "correct": 1,
        "explanation": "İkisi de önceki Allah lafzıyla ilişkilidir."
      },
      {
        "prompt": "الرَّحِيمِ bu ayette fiil mi, niteleme mi?",
        "options": [
          "Emir fiili",
          "Bağlaç",
          "Niteleme (isim/sıfat)"
        ],
        "correct": 2,
        "explanation": "Rahmet bildiren bir isim/sıfattır."
      },
      {
        "prompt": "Ayet sonu her zaman dilbilgisi bağlantısının sonu mudur?",
        "options": [
          "Hayır, bağlantı devam edebilir",
          "Evet, her zaman",
          "Yalnız çoğullarda"
        ],
        "correct": 0,
        "explanation": "Bu ayette nitelemeler önceki ifadeyle bağlantılıdır."
      }
    ]
  },
  {
    "title": "Hesap günü · iç içe isim tamlaması",
    "ar": "مَالِكِ يَوْمِ الدِّينِ",
    "focus": "مَالِكِ يَوْمِ الدِّينِ zincirinde iki isim tamlaması vardır. دِين burada bağlamsal bir anlam taşır.",
    "sura": "Fâtiha",
    "verse": 4,
    "words": [
      {
        "ar": "مَالِكِ",
        "role": "isim",
        "note": "مَلَكَ ‘sahip oldu’ fiiliyle bağlantılı ism-i fâil. Önceki Allah lafzına bağlı, mecrur; gün ile tamlama kurar.",
        "parts": ""
      },
      {
        "ar": "يَوْمِ",
        "role": "isim",
        "note": "Gün anlamındaki mecrur isim; hem mâlik hem de hesap/karşılık kelimesiyle tamlama ilişkisi kurar.",
        "parts": ""
      },
      {
        "ar": "الدِّينِ",
        "role": "isim",
        "note": "Din/itaat gibi başka anlamları da vardır; bu ayette hesap/karşılık bağlamı. Tamlamanın son unsuru mecrurdur.",
        "parts": "الْ + دِينِ"
      }
    ],
    "questions": [
      {
        "prompt": "مَالِكِ bu ayette hangi tür isimdir?",
        "options": [
          "Sahip olanı bildiren ism-i fâil",
          "Soru zamiri",
          "Emir fiili"
        ],
        "correct": 0,
        "explanation": "مَلَكَ fiiliyle bağlantılı yapan/sahip olan ismidir."
      },
      {
        "prompt": "يَوْمِ kelimesinin temel anlamı?",
        "options": [
          "Yol",
          "Gün",
          "Övgü"
        ],
        "correct": 1,
        "explanation": "يَوْم gün anlamına gelir."
      },
      {
        "prompt": "الدِّينِ bu ayette hangi bağlamı taşır?",
        "options": [
          "Her zaman yalnız ödünç borç",
          "Her zaman genel din adı",
          "Hesap ve karşılık"
        ],
        "correct": 2,
        "explanation": "Bağlama göre hesap/karşılık anlamı öne çıkar."
      }
    ]
  },
  {
    "title": "Kulluk ve yardım · nesne ve biz fiilleri",
    "ar": "إِيَّاكَ نَعْبُدُ وَإِيَّاكَ نَسْتَعِينُ",
    "focus": "إِيَّاكَ nesne zamiridir ve fiilden önce gelir. نَعْبُدُ ve نَسْتَعِينُ birinci çoğul şahıs muzâri fiilleridir.",
    "sura": "Fâtiha",
    "verse": 5,
    "words": [
      {
        "ar": "إِيَّاكَ",
        "role": "zamir",
        "note": "İkinci tekil kişiyi gösteren bağımsız nesne zamiri. Fiilden önce gelmesi burada ‘yalnız sana’ vurgusuyla karşılanır; إِيَّا tek başına her zaman ‘yalnız’ demek değildir.",
        "parts": "إِيَّا + كَ"
      },
      {
        "ar": "نَعْبُدُ",
        "role": "fiil",
        "note": "Birinci çoğul muzâri (biz). Kök ع ب د; mâzi عَبَدَ. نَ başlangıcı burada biz öznesini bildirir.",
        "parts": "نَ + عْبُدُ"
      },
      {
        "ar": "وَإِيَّاكَ",
        "role": "zamir",
        "note": "وَ bağlacı bağlantı kurar; bağımsız nesne zamiri tekrar edilir.",
        "parts": "وَ + إِيَّاكَ"
      },
      {
        "ar": "نَسْتَعِينُ",
        "role": "fiil",
        "note": "Birinci çoğul muzâri, X. kalıp; kök ع و ن, mâzi اِسْتَعَانَ. Yardım etmek değil, yardım istemek anlamındadır.",
        "parts": "نَ + سْتَعِينُ"
      }
    ],
    "questions": [
      {
        "prompt": "إِيَّاكَ hangi kişi ve görevde kullanılmıştır?",
        "options": [
          "1. çoğul özne zamiri",
          "3. çoğul isim",
          "2. tekil kişi nesne zamiri"
        ],
        "correct": 2,
        "explanation": "Fiilin nesnesi olarak muhatabı belirtir."
      },
      {
        "prompt": "نَعْبُدُ fiilinin öznesi?",
        "options": [
          "Biz",
          "O",
          "Siz"
        ],
        "correct": 0,
        "explanation": "Bu muzâri fiil birinci çoğul şahıstır."
      },
      {
        "prompt": "نَسْتَعِينُ burada ne bildirir?",
        "options": [
          "Geçmişte yardım ettiler",
          "Biz yardım isteriz",
          "Yardım edin (emir)"
        ],
        "correct": 1,
        "explanation": "Birinci çoğul muzâri: yardım istemek."
      }
    ]
  },
  {
    "title": "Doğru yol · emir biçimi ve bitişik zamir",
    "ar": "اِهْدِنَا الصِّرَاطَ الْمُسْتَقِيمَ",
    "focus": "اِهْدِنَا emir biçiminde bir dua/istektir. نَا burada bize/bizi anlamında nesne zamiridir. Yol ve sıfatı aynı hâlde.",
    "sura": "Fâtiha",
    "verse": 6,
    "words": [
      {
        "ar": "اِهْدِنَا",
        "role": "fiil",
        "note": "هَدَى fiilinden ikinci tekil eril emir اِهْدِ; نَا birinci çoğul nesne zamiri. Dilbilgisel emir biçimi burada dua/istek işlevindedir.",
        "parts": "اِهْدِ + نَا"
      },
      {
        "ar": "الصِّرَاطَ",
        "role": "isim",
        "note": "الْ belirlilik takısı; isim fetha ile mansuptur. Dua fiiline bağlanan yol ismidir.",
        "parts": "الْ + صِرَاطَ"
      },
      {
        "ar": "الْمُسْتَقِيمَ",
        "role": "sıfat",
        "note": "X. kalıp اِسْتَقَامَ fiilinin ism-i fâili. Yol ismiyle belirlilik, tekillik ve hâl bakımından uyumludur.",
        "parts": "الْ + مُسْتَقِيمَ"
      }
    ],
    "questions": [
      {
        "prompt": "اِهْدِنَا sonundaki نَا neyi belirtir?",
        "options": [
          "Onların eşyasını",
          "Bizi/bize: birinci çoğul nesneyi",
          "İkinci tekil özneyi"
        ],
        "correct": 1,
        "explanation": "نَا nesne olarak ‘bizi/bize’ karşılığı taşır."
      },
      {
        "prompt": "اِهْدِ dilbilgisi biçimi hangisidir?",
        "options": [
          "Geçmiş zaman üçüncü çoğul",
          "İsim tamlaması",
          "Emir kipi (burada dua/istek)"
        ],
        "correct": 2,
        "explanation": "İkinci tekil emir biçimi dua/istekte kullanılmıştır."
      },
      {
        "prompt": "الْمُسْتَقِيمَ neyi niteler?",
        "options": [
          "الصِّرَاطَ yol kelimesini",
          "Gün kelimesini",
          "Allah'ın adını"
        ],
        "correct": 0,
        "explanation": "Sıfat, yol ismiyle hâl ve belirlilikte uyumludur."
      }
    ]
  },
  {
    "title": "Yolun açıklanması · ilgi cümlesi, geçmiş fiil, olumsuzluk",
    "ar": "صِرَاطَ الَّذِينَ أَنْعَمْتَ عَلَيْهِمْ غَيْرِ الْمَغْضُوبِ عَلَيْهِمْ وَلَا الضَّالِّينَ",
    "focus": "Bu ayet önceki yol ifadesini açıklar. الَّذِينَ ilgi zamiri, أَنْعَمْتَ ikinci tekil geçmiş fiil; عَلَيْهِمْ edat ve zamir birleşimidir.",
    "sura": "Fâtiha",
    "verse": 7,
    "words": [
      {
        "ar": "صِرَاطَ",
        "role": "isim",
        "note": "6. ayetteki yol ifadesini açıklayan mansup isim. Ardındaki ilgi zamiri ile tamlama ilişkisi kurar.",
        "parts": ""
      },
      {
        "ar": "الَّذِينَ",
        "role": "zamir",
        "note": "Eril çoğul ilgi zamiri; ardından gelen fiil cümlesi kimseleri tanımlar. Burada tamlama içinde bağlantı kurar.",
        "parts": ""
      },
      {
        "ar": "أَنْعَمْتَ",
        "role": "fiil",
        "note": "IV. kalıp أَنْعَمَ fiilinin ikinci tekil eril mâzisi. تَ bitişik özne zamiridir; muhatap Allah'tır.",
        "parts": "أَنْعَمْ + تَ"
      },
      {
        "ar": "عَلَيْهِمْ",
        "role": "edat",
        "note": "عَلَى edatı üçüncü çoğul eril zamirle birleşir. Bitişik biçimde yâ görünür; nimet verme bağlamında Türkçede ‘onlara’.",
        "parts": "عَلَيْ + هِمْ"
      },
      {
        "ar": "غَيْرِ",
        "role": "isim",
        "note": "Olumsuz ayrım kuran mecrur isim. Arkasındaki isimle tamlama oluşturur; ayrıntılı i‘rab burada zorlanmaz.",
        "parts": ""
      },
      {
        "ar": "الْمَغْضُوبِ",
        "role": "isim",
        "note": "غَضِبَ kök ailesinden edilgen ortaç (ism-i mef‘ûl). Kelimenin kendisi eril tekil; عَلَيْهِمْ çoğul referansı taşır. Fail burada açık isim olarak belirtilmez.",
        "parts": "الْ + مَغْضُوبِ"
      },
      {
        "ar": "عَلَيْهِمْ",
        "role": "edat",
        "note": "Aynı edat + zamir birleşimi bu kez gazaba uğrama ifadesini tamamlar; önceki nimet bağlamından farklı ilişki.",
        "parts": "عَلَيْ + هِمْ"
      },
      {
        "ar": "وَلَا",
        "role": "bağlaç",
        "note": "وَ bağlacı ve لَا olumsuzluk unsuru. Burada yasaklayıcı emir değil, dışarıda bırakmayı sürdüren olumsuz bağlantıdır.",
        "parts": "وَ + لَا"
      },
      {
        "ar": "الضَّالِّينَ",
        "role": "isim",
        "note": "ضَلَّ fiilinden ضَالّ ism-i fâilinin eril çoğulu; burada mecrur çoğul ـِينَ eki. Edilgen değil, yapanı/özelliği bildiren ortaç.",
        "parts": "الْ + ضَالِّينَ"
      }
    ],
    "questions": [
      {
        "prompt": "أَنْعَمْتَ sonundaki تَ kimin fiili yaptığını belirtir?",
        "options": [
          "Sen (2. tekil şahıs)",
          "Onlar",
          "Biz"
        ],
        "correct": 0,
        "explanation": "Mâzi fiilde تَ ikinci tekil eril özne ekidir."
      },
      {
        "prompt": "عَلَيْهِمْ ifadesinin zamiri hangi kişidir?",
        "options": [
          "Ben",
          "Sen",
          "Onlar (3. çoğul eril)"
        ],
        "correct": 2,
        "explanation": "هِمْ burada edata bitişen üçüncü çoğul zamirdir."
      },
      {
        "prompt": "الَّذِينَ bu ayette hangi işlevdedir?",
        "options": [
          "Harf-i cer",
          "İlgi zamiri",
          "Geçmiş zaman fiili"
        ],
        "correct": 1,
        "explanation": "Arkasından gelen fiil cümlesi kimseleri tanımlar."
      },
      {
        "prompt": "الْمَغْضُوبِ ile الضَّالِّينَ arasındaki biçim farkı?",
        "options": [
          "İlki edilgen ortaç; ikincisi çoğul ism-i fâil",
          "İkisi de emir",
          "İkisi aynı çoğul isim"
        ],
        "correct": 0,
        "explanation": "İlk kelime edilgen, ikinci eril çoğul etkin ortaçtır."
      }
    ]
  },
  {
    "title": "Emir ve birliği bildiren isim cümlesi",
    "ar": "قُلْ هُوَ اللَّهُ أَحَدٌ",
    "focus": "قُلْ emir fiilidir; هُوَ bağımsız üçüncü tekil zamir; اللَّهُ ve أَحَدٌ merfu isimlerdir.",
    "sura": "İhlâs",
    "verse": 1,
    "words": [
      {
        "ar": "قُلْ",
        "role": "fiil",
        "note": "قَالَ fiilinin ikinci tekil eril emir biçimi. Emir kipi, burada muhataba söylemesini bildirir.",
        "parts": ""
      },
      {
        "ar": "هُوَ",
        "role": "zamir",
        "note": "Üçüncü tekil eril bağımsız zamir. Burada ardından gelen Allah’ın birliğini bildiren isim cümlesine giriş yapar.",
        "parts": ""
      },
      {
        "ar": "اللَّهُ",
        "role": "isim",
        "note": "Özel isim; merfudur (sonunda damme/ötre). Ayrıntılı cümle çözümünde birden fazla i‘rab açıklaması bulunabilir.",
        "parts": ""
      },
      {
        "ar": "أَحَدٌ",
        "role": "isim",
        "note": "Belirsiz, merfu isim; sonu dammeteyn. Bu ayette Allah’ın birliğini bildirir. Sayı anlamı, bağlama göre farklılaşabilir.",
        "parts": ""
      }
    ],
    "questions": [
      {
        "prompt": "قُلْ hangi dilbilgisi biçimidir?",
        "options": [
          "Emir kipi",
          "İsim tamlaması",
          "Geçmiş zaman"
        ],
        "correct": 0,
        "explanation": "İkinci tekil eril emir biçimidir."
      },
      {
        "prompt": "هُوَ hangi kişiyi gösterir?",
        "options": [
          "Birinci çoğul",
          "İkinci tekil",
          "Üçüncü tekil eril"
        ],
        "correct": 2,
        "explanation": "Bağımsız üçüncü tekil eril zamirdir."
      },
      {
        "prompt": "أَحَدٌ sonundaki iki ötre hangi durumu gösterir?",
        "options": [
          "Mansup",
          "Merfu, tenvinli",
          "Mecrur"
        ],
        "correct": 1,
        "explanation": "Dammeteyn, bu isimde merfu ve belirsiz biçimi gösterir."
      }
    ]
  },
  {
    "title": "Belirli isimler ve isim cümlesi",
    "ar": "اللَّهُ الصَّمَدُ",
    "focus": "İki merfu isimle kurulan isim cümlesinde الصَّمَدُ belirli haberdir.",
    "sura": "İhlâs",
    "verse": 2,
    "words": [
      {
        "ar": "اللَّهُ",
        "role": "isim",
        "note": "Merfu özel isim. Bu isim cümlesinin mübtedasıdır.",
        "parts": ""
      },
      {
        "ar": "الصَّمَدُ",
        "role": "isim",
        "note": "Belirli merfu isim; cümlede haber görevindedir. Bu karşılık bir öğrenme açıklamasıdır, kapsamlı teolojik tanım değildir.",
        "parts": "الْ + صَمَدُ"
      }
    ],
    "questions": [
      {
        "prompt": "اللَّهُ bu isim cümlesinde hangi görevde?",
        "options": [
          "Edat",
          "Mübteda (cümle başındaki isim)",
          "Emir"
        ],
        "correct": 1,
        "explanation": "Cümlede hakkında bilgi verilen isimdir."
      },
      {
        "prompt": "الصَّمَدُ başındaki الْ ne yapar?",
        "options": [
          "İsmi belirli yapar",
          "Olumsuzluk katar",
          "Geçmiş zaman yapar"
        ],
        "correct": 0,
        "explanation": "İsmin belirlilik takısıdır."
      },
      {
        "prompt": "الصَّمَدُ bu ayette hangi hâldedir?",
        "options": [
          "Mecrur",
          "Mansup",
          "Merfu"
        ],
        "correct": 2,
        "explanation": "Sonunda ötre bulunan merfu haberdir."
      }
    ]
  },
  {
    "title": "Olumsuzluk ve etken–edilgen",
    "ar": "لَمْ يَلِدْ وَلَمْ يُولَدْ",
    "focus": "لَمْ muzâri fiili cezm eder ve geçmişe dönük olumsuzluk bildirir; etken ve edilgen biçimleri karşılaştır.",
    "sura": "İhlâs",
    "verse": 3,
    "words": [
      {
        "ar": "لَمْ",
        "role": "edat",
        "note": "Arkasından muzâri gelir; fiil cezm olur. Türkçede geçmiş olumsuzlukla karşılanabilir.",
        "parts": ""
      },
      {
        "ar": "يَلِدْ",
        "role": "fiil",
        "note": "وَلَدَ fiilinin üçüncü tekil eril etken muzâri biçimi. لَمْ nedeniyle sonu sükûnludur. Olumsuzluk fiilin kendisinden değil edattan gelir.",
        "parts": ""
      },
      {
        "ar": "وَلَمْ",
        "role": "bağlaç",
        "note": "وَ bağlacı ve لَمْ olumsuzluk edatı. Sonraki muzâriyi cezmeder.",
        "parts": "وَ + لَمْ"
      },
      {
        "ar": "يُولَدْ",
        "role": "fiil",
        "note": "Aynı kök ailesinin üçüncü tekil eril edilgen muzâri biçimi. لَمْ ile cezm; sonu sükûn. Etken fiilden farklı olarak doğurma eyleminin kendisine yöneldiği kişiyi gösterir.",
        "parts": ""
      }
    ],
    "questions": [
      {
        "prompt": "لَمْ sonrasındaki muzâri hangi kip/hâle girer?",
        "options": [
          "Merfu",
          "Cezm",
          "Nasb"
        ],
        "correct": 1,
        "explanation": "Cezm olur; bu ayetteki iki fiilin sonu sükûnludur."
      },
      {
        "prompt": "يَلِدْ ile يُولَدْ arasındaki biçim farkı?",
        "options": [
          "İlki geçmiş, ikincisi emir",
          "İkisi de edilgen",
          "İlki etken, ikincisi edilgen"
        ],
        "correct": 2,
        "explanation": "Aynı kökten etken ve edilgen muzâri biçimleridir."
      },
      {
        "prompt": "وَلَمْ başındaki وَ ne yapar?",
        "options": [
          "Bağlaç olarak iki olumsuzluğu bağlar",
          "Özne zamiridir",
          "Belirlilik takısıdır"
        ],
        "correct": 0,
        "explanation": "İki ifadeyi bağlar."
      }
    ]
  },
  {
    "title": "Olumsuz varlık, edat ve zamir",
    "ar": "وَلَمْ يَكُنْ لَهُ كُفُوًا أَحَدٌ",
    "focus": "يَكُنْ, كَانَ fiilinin cezmli muzârisidir. كُفُوًا mansuptur; yaygın çözümlemede öne gelen haber, başka i‘rab açıklamaları da vardır. أَحَدٌ merfu isimdir.",
    "sura": "İhlâs",
    "verse": 4,
    "words": [
      {
        "ar": "وَلَمْ",
        "role": "bağlaç",
        "note": "وَ bağlacı ile لَمْ olumsuzluk/cezm edatının birleşimi.",
        "parts": "وَ + لَمْ"
      },
      {
        "ar": "يَكُنْ",
        "role": "fiil",
        "note": "كَانَ fiilinin üçüncü tekil eril muzâri biçimi يَكُونُ; لَمْ ardından cezmli يَكُنْ olur. Bu cümlede yokluk bildirir.",
        "parts": ""
      },
      {
        "ar": "لَهُ",
        "role": "edat",
        "note": "لِ harf-i ceri ve üçüncü tekil eril bitişik zamir birleşir; lâm bu birleşimde fethalıdır.",
        "parts": "لَ + هُ"
      },
      {
        "ar": "كُفُوًا",
        "role": "isim",
        "note": "Mansup, tenvinli isim. Yaygın çözümlemede كَانَ yapısının öne gelen haberidir; başka i‘rab açıklamaları da vardır.",
        "parts": ""
      },
      {
        "ar": "أَحَدٌ",
        "role": "isim",
        "note": "Merfu belirsiz isim; كَانَ yapısında isim geriye gelmiştir. Bu olumsuz bağlamdaki Türkçe karşılığı ilk ayetteki birlik bildiren kullanımdan farklıdır.",
        "parts": ""
      }
    ],
    "questions": [
      {
        "prompt": "يَكُنْ cezmli biçimi hangi fiildendir?",
        "options": [
          "قَالَ",
          "كَانَ",
          "وَلَدَ"
        ],
        "correct": 1,
        "explanation": "كَانَ fiilinin muzârisinde لَمْ ile cezm olur."
      },
      {
        "prompt": "لَهُ sonundaki هُ hangi kişiyi gösterir?",
        "options": [
          "Biz",
          "Sen",
          "O (üçüncü tekil eril)"
        ],
        "correct": 2,
        "explanation": "Bitişik üçüncü tekil zamirdir."
      },
      {
        "prompt": "كُفُوًا bu cümlede hangi hâldedir?",
        "options": [
          "Mansup",
          "Merfu",
          "Mecrur"
        ],
        "correct": 0,
        "explanation": "Fethateyn ile mansuptur. Yaygın çözümlemede öne gelen haber; başka i‘rab açıklamaları mansup hâlini değiştirmez."
      }
    ]
  },
  {
    "title": "Vurgu ve iki bitişik zamir",
    "ar": "إِنَّا أَعْطَيْنَاكَ الْكَوْثَرَ",
    "focus": "أَعْطَيْنَاكَ sözcüğünde fiili yapanı ve fiilin yöneldiği kişiyi gösteren iki zamir birlikte bulunur.",
    "sura": "Kevser",
    "verse": 1,
    "words": [
      {
        "ar": "إِنَّا",
        "role": "edat",
        "note": "إِنَّ vurgu edatı ile birinci çoğul نَا birleşir. Burada نَا edatın ismi görevindedir (mahallen mansup, zamirin biçimi değişmez); fiilin nesnesi değildir. Gramerdeki biz biçiminden teolojik çıkarım yapılmaz.",
        "parts": "إِنَّ + نَا"
      },
      {
        "ar": "أَعْطَيْنَاكَ",
        "role": "fiil",
        "note": "أَعْطَى fiilinin IV. kalıp geçmiş zaman biçimi. نَا özne (biz); كَ ikinci tekil eril nesne (sana).",
        "parts": "أَعْطَيْ + نَا + كَ"
      },
      {
        "ar": "الْكَوْثَرَ",
        "role": "isim",
        "note": "Belirli, mansup isim. Verilen şeyi gösteren ikinci nesnedir. Kevser hakkında ayrıntılı tefsir bu dersin dışında kalır.",
        "parts": "الْ + كَوْثَرَ"
      }
    ],
    "questions": [
      {
        "prompt": "إِنَّا içindeki إِنَّ temel olarak ne katar?",
        "options": [
          "Olumsuzluk",
          "Emir",
          "Vurgu"
        ],
        "correct": 2,
        "explanation": "Cümleyi pekiştirir."
      },
      {
        "prompt": "أَعْطَيْنَاكَ içindeki نَا burada hangi görevde?",
        "options": [
          "Özne, biz",
          "Nesne, bizi",
          "İyelik, bizim"
        ],
        "correct": 0,
        "explanation": "Fiili yapan birinci çoğul öznedir."
      },
      {
        "prompt": "أَعْطَيْنَاكَ sonundaki كَ kime işaret eder?",
        "options": [
          "Onlar",
          "Sen (eril ikinci tekil)",
          "Ben"
        ],
        "correct": 1,
        "explanation": "İkinci tekil nesne zamiridir."
      }
    ]
  },
  {
    "title": "İki emir ve iyelik eki",
    "ar": "فَصَلِّ لِرَبِّكَ وَانْحَرْ",
    "focus": "فَصَلِّ ve وَانْحَرْ ikinci tekil eril emir; لِرَبِّكَ edat, isim ve iyelik zamirinden oluşur.",
    "sura": "Kevser",
    "verse": 2,
    "words": [
      {
        "ar": "فَصَلِّ",
        "role": "fiil",
        "note": "فَ bağlantı unsuru; صَلِّ, صَلَّى fiilinin II. kalıp ikinci tekil eril emir biçimi. Son harf düşmesi zayıf fiile özgüdür.",
        "parts": "فَ + صَلِّ"
      },
      {
        "ar": "لِرَبِّكَ",
        "role": "edat",
        "note": "لِ harf-i ceri, رَبِّ mecrur isim ve كَ ikinci tekil eril iyelik zamiri. Bu kez كَ bir isme bağlanmıştır.",
        "parts": "لِ + رَبِّ + كَ"
      },
      {
        "ar": "وَانْحَرْ",
        "role": "fiil",
        "note": "وَ bağlacı; نَحَرَ fiilinden ikinci tekil eril emir. Başlangıçtaki elif, bağlantılı yazımda hemzetü’l-vasldır.",
        "parts": "وَ + اِنْحَرْ"
      }
    ],
    "questions": [
      {
        "prompt": "فَصَلِّ ve وَانْحَرْ içindeki fiiller hangi biçimde?",
        "options": [
          "Emir",
          "Geçmiş zaman",
          "Edilgen muzâri"
        ],
        "correct": 0,
        "explanation": "İkisi de ikinci tekil eril emir biçimidir."
      },
      {
        "prompt": "لِرَبِّكَ sonundaki كَ burada ne bildirir?",
        "options": [
          "Nesne olarak seni",
          "İyelik olarak senin",
          "Çoğul özne"
        ],
        "correct": 1,
        "explanation": "İsme bitişir ve iyelik bildirir."
      },
      {
        "prompt": "لِرَبِّكَ içindeki لِ ne tür bir unsurdur?",
        "options": [
          "Geçmiş zaman eki",
          "Bağımsız zamir",
          "Harf-i cer"
        ],
        "correct": 2,
        "explanation": "Ardından gelen ismi mecrur yapar."
      }
    ]
  },
  {
    "title": "Vurgu, ism-i fâil ve isim cümlesi",
    "ar": "إِنَّ شَانِئَكَ هُوَ الْأَبْتَرُ",
    "focus": "إِنَّ vurgu kurar; شَانِئَكَ mansup ism-i fâil ve iyelik zamiridir. هُوَ bağımsız zamir, الْأَبْتَرُ merfu isimdir.",
    "sura": "Kevser",
    "verse": 3,
    "words": [
      {
        "ar": "إِنَّ",
        "role": "edat",
        "note": "Vurgu/pekiştirme edatı. Ardındaki ismi mansup yapar; tek başına yemin fiili değildir.",
        "parts": ""
      },
      {
        "ar": "شَانِئَكَ",
        "role": "isim",
        "note": "شَنِئَ fiilinden ism-i fâil. إِنَّ ismi olarak mansup; كَ isme bitişik ikinci tekil eril zamirdir.",
        "parts": "شَانِئَ + كَ"
      },
      {
        "ar": "هُوَ",
        "role": "zamir",
        "note": "Üçüncü tekil eril bağımsız zamir. Bu cümlede vurguyu destekler; ayrıntılı i‘rab seçenekleri bu dersin dışındadır.",
        "parts": ""
      },
      {
        "ar": "الْأَبْتَرُ",
        "role": "isim",
        "note": "Belirli merfu isim. Sözlük anlamı kesilmekle bağlantılıdır; ayetin kapsamlı tefsiri tek bir Türkçe karşılığa indirgenmez.",
        "parts": "الْ + أَبْتَرُ"
      }
    ],
    "questions": [
      {
        "prompt": "إِنَّ sonrası شَانِئَكَ hangi hâldedir?",
        "options": [
          "Mecrur",
          "Merfu",
          "Mansup"
        ],
        "correct": 2,
        "explanation": "Vurgu edatının ismi olarak mansuptur."
      },
      {
        "prompt": "شَانِئَكَ sonundaki كَ hangi kişiye işaret eder?",
        "options": [
          "Sen (ikinci tekil eril)",
          "O (üçüncü tekil)",
          "Biz"
        ],
        "correct": 0,
        "explanation": "İsme bitişen ikinci tekil zamirdir."
      },
      {
        "prompt": "الْأَبْتَرُ başındaki الْ hangi görevdedir?",
        "options": [
          "Olumsuzluk",
          "Belirlilik",
          "Emir"
        ],
        "correct": 1,
        "explanation": "İsmi belirli yapar."
      }
    ]
  }
];
