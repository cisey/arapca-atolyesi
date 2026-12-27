import argparse, collections, hashlib, html, json, os, re, subprocess, unicodedata
from pathlib import Path
from playwright.sync_api import sync_playwright
from pypdf import PdfReader
P=argparse.ArgumentParser()
P.add_argument('--repo',default=str(Path(__file__).resolve().parents[1]))
P.add_argument('--ref',default='HEAD')
P.add_argument('--out',required=True)
args=P.parse_args(); out=Path(args.out);out.mkdir(parents=True,exist_ok=True)
def git(file):
 return subprocess.check_output(['git','-C',args.repo,'show',args.ref+':'+file]).decode('utf-8')
def data(file):
 s=git(file); return json.loads(s[s.index('=')+1:s.rfind(';')])
D=data('course-data.js'); lessons=data('lessons.js')
js=git('course.js')
review=set(re.search(r'const vocabReviewOnly=new Set\("([^"]+)"',js).group(1).split())
def trlower(s):
 return s.replace('I','ı').replace('İ','i').lower()
def key(s): return trlower(unicodedata.normalize('NFC',re.sub(r'\s+',' ',s.strip())))
r_counts=collections.Counter(trlower(c['tr'].strip()) for c in D['vocab'])
ar_mean=collections.defaultdict(set)
for c in D['vocab']: ar_mean[key(c['ar'])].add(key(c['tr']))
assert sum((r_counts[trlower(c['tr'].strip())]==1)+(len(ar_mean[key(c['ar'])])==1) for c in D['vocab'] if c['id'] not in review)==591
E=html.escape
arabic=re.compile(r'[\u0600-\u06ff\u0750-\u077f\u08a0-\u08ff]+(?:[ \t]+[\u0600-\u06ff\u0750-\u077f\u08a0-\u08ff]+)*')
def mix(s):
 s=str(s or '');o=[];end=0
 for m in arabic.finditer(s):o.extend([E(s[end:m.start()]),'<bdi lang="ar" dir="rtl">'+E(m[0])+'</bdi>']);end=m.end()
 return ''.join(o)+E(s[end:])
def ar(s,cl='ar'):
 return f'<div class="{cl}" lang="ar" dir="rtl">{E(s or "—")}</div>'
def para(label,s,cl=''):
 return f'<p class="{cl}"><b>{E(label)}</b> {mix(s)}</p>' if s else ''
def header(title,sub):
 return f'<header><div class="brand">ARAPÇA ATÖLYESİ · ÇALIŞMA NOTLARI</div><h1>{mix(title)}</h1><div class="sub">{mix(sub)}</div></header>'
source='İlim Talibi · Kur’an-ı Kerim’de En Sık Geçen 500 Kelime · Kullanım izni: 27 Aralık 2026. Emeği geçen ekibe teşekkür ederiz.'
source_url='https://www.ilimtalibi.com/?Id=76296&Syf=5'
site='https://cisey.github.io/arapca-atolyesi/'
def sheet(title,sub,body,i,n,kind,footer=source):
 return f'<section class="sheet {kind}"><div class="content">{header(title,sub)}{body}</div><footer>{mix(footer)} <a href="{source_url if kind not in ("verse",) else site}">Kaynak / proje</a><br><span>Öğrenme amaçlı · Uzman dil/telaffuz doğrulaması tamamlanmadı.</span><strong>{i:02d} / {n:02d}</strong></footer></section>'
CSS='''
@page{size:A4;margin:0}*{box-sizing:border-box}
html,body{margin:0;background:white;color:#142a23;font-family:"Segoe UI",Arial,sans-serif;font-size:10.4pt;line-height:1.24}
.sheet{width:210mm;height:297mm;padding:10mm 11mm 9mm;display:flex;flex-direction:column;page-break-after:always;overflow:hidden;background:white}
.sheet:last-child{page-break-after:auto}
.content{flex:1;min-height:0}
header{border-bottom:2px solid #27725b;padding-bottom:2mm;margin-bottom:3mm} .brand{font-size:8.4pt;font-weight:700;letter-spacing:.6px;color:#27725b} h1{font-size:18pt;margin:1mm 0 1mm;line-height:1.1} .sub{font-size:9.1pt;color:#445b50}
footer{flex-shrink:0;border-top:1px solid #b5c5bc;margin-top:2mm;padding-top:2mm;font-size:7.7pt;line-height:1.25;color:#395248;position:relative;padding-right:17mm}
footer strong{position:absolute;bottom:0;right:0} a{color:#155c47} p{margin:1mm 0} bdi[lang=ar],.ar{font-family:"Arial","Tahoma",sans-serif;font-size:1.2em;line-height:1.4}
.ar{font-size:17pt;font-weight:500;text-align:right;line-height:1.5}
.label{color:#235e4b;font-weight:700} .warning{color:#7e3c13;background:#fff3e5;border-radius:4px;padding:.8mm 1.3mm}
.vgrid{display:grid;grid-template-columns:1fr 1fr;gap:2mm;align-items:stretch}
.card{border:1px solid #cbd8d0;border-radius:3mm;padding:2mm 2.5mm;break-inside:avoid}
.vocab:nth-child(17) .vgrid{grid-template-columns:repeat(3,1fr);gap:1.5mm}.vocab:nth-child(17) .card{padding:1.5mm}.vocab:nth-child(17) .card-head{display:block}.vocab:nth-child(17) .ar{text-align:center}.vocab .card p{font-size:9.1pt;line-height:1.19;margin:.65mm 0}.vocab .ar{font-size:19pt;line-height:1.45}
.card-head{display:flex;align-items:center;justify-content:space-between;gap:2mm}.card-id{font-size:7.6pt;color:#4d6458;white-space:nowrap}.review{border-color:#b58151;background:#fffaf3}
.legend{font-size:8.6pt;margin:0 0 2mm;color:#445b50}
table{border-collapse:collapse;width:100%;table-layout:fixed}th{background:#e8f1eb;font-size:8.2pt;text-align:left;padding:1mm}td{border-bottom:1px solid #cbd8d0;padding:.9mm 1mm;vertical-align:top}
.verb-table .ar{font-size:15.7pt;text-align:center;line-height:1.6}
.verb-table .meaning{font-size:8.7pt}.verb-table .flag{color:#7e3c13;background:#fff1de}.verb-table .flag small{display:block;text-align:center;font-size:7.3pt;font-weight:bold}
.verb-table .note{font-size:8.5pt;background:#f4f7f3;line-height:1.14}.verb-table tr{break-inside:avoid}
.verb-table .freq{font-size:7.5pt;color:#4d6458}.verb-table th:nth-child(1){width:17%}
.edat .card{padding:2mm}.edat .card p{font-size:9.5pt;margin:.7mm 0}.edat .ar{font-size:17pt;text-align:right}
.callout{background:#edf5ee;border-left:3px solid #27725b;padding:2mm 3mm;margin-bottom:2mm}
.grammar .callout,.verse .callout{font-size:10pt}.grammar td,.grammar th{padding:.3mm 1mm;font-size:8.5pt}
.grammar td bdi{font-size:12pt;line-height:1.35}.examples{display:grid;grid-template-columns:1fr 1fr;gap:1.5mm;margin:1.5mm 0}
.examples .card{padding:1.3mm 2mm}.examples p{font-size:8.7pt;margin:.5mm 0}.examples .ar{font-size:15pt}
h2{font-size:12pt;color:#27725b;margin:2mm 0 1mm}.quiz{font-size:9.3pt;line-height:1.22;margin:.8mm 0;border-bottom:1px solid #dce4dc;padding:.6mm 0}
.options{display:flex;flex-wrap:wrap;gap:1mm 4mm;margin:.6mm 0}.answers{font-size:8.8pt;background:#f4f7f3;padding:1.5mm;margin-top:1.5mm}
.ayah{font-size:24pt;line-height:1.6;text-align:center;background:#edf5ee;border:1px solid #cbd8d0;border-radius:3mm;padding:2mm;margin-bottom:2mm}
.verse:nth-child(7) .words{grid-template-columns:repeat(3,1fr);gap:1.2mm}.verse:nth-child(7) .words .card{padding:1.2mm}.verse:nth-child(7) .words .ar{font-size:15pt}.verse .words{display:grid;grid-template-columns:1fr 1fr;gap:1.7mm}.verse .words .card{padding:1.8mm 2.2mm}.verse .words p{font-size:9pt;line-height:1.21;margin:.6mm 0}.verse .words .ar{font-size:16pt}
'''
pages={}
def doc(name,p):pages[name]=p
# vocabulary - teaching side explicit, review items stay clearly marked
pv=[]
for i,g in enumerate(D['vocabGroups'],1):
 rows=[c for c in D['vocab'] if c['group']==g['id']]; cards=[]
 for c in rows:
  status='İki yönde test dışı · anlam/bağlam incelemesi' if c['id'] in review else ' / '.join(v for v in ('Türkçe → Arapça test dışı' if r_counts[trlower(c['tr'].strip())]>1 else '', 'Arapça → Türkçe test dışı' if len(ar_mean[key(c['ar'])])>1 else '') if v)
  gloss=c.get('sourceGloss') or 'Kaynakta Türkçe karşılık yok.'
  learn=c.get('learningCounterpart') or (c['tr'] if c['tr']!=gloss else '')
  b=f'<div class="card-head"><span class="card-id">{E(c["id"])} · s. {c["page"]-5}</span>{ar(c["ar"])}</div>'
  # Source-only values labelled, not foregrounded as sole learning translation
  b+=para('Öğrenme:',learn,'label')+para('Kaynak:',gloss)
  if c.get('sourceAr') and c['sourceAr']!=c['ar']: b+=para('Kaynak yazımı:',c['sourceAr'])
  b+=para('Dikkat:',status,'warning')+para('Bağlam/yazım:',c.get('learningNote'))
  if c['id'] not in review and not c.get('addedName'):b+=para('Çağrışım:',c.get('mnemonic'))
  if not c.get('addedName'):b+=para('Not:',c.get('note'))
  cards.append(f'<article data-id="{E(c["id"])}" class="card{" review" if status else ""}">{b}</article>')
 pv.append(sheet(g['topic'],g['category']+' · '+str(len(rows))+' kart', '<div class="legend">Kaynak karşılığı ile öğrenme notu ayrı gösterilir. Çağrışım doğrudan çeviri değildir. İşaretli kartları ilgili yönde ezber/test için kullanma.</div><div class="vgrid">'+''.join(cards)+'</div>',i,28,'vocab'))
doc('kelime-kartlari',pv)
labels={'past':'Mâzi','present':'Muzâri','imperative':'Emir','agent':'İsm-i fâil','masdar':'Mastar'}
pp=[];eligible_count=0
for i,p in enumerate(sorted({c['page'] for c in D['verbs']}),1):
 rows=[c for c in D['verbs'] if c['page']==p]; body=[]
 for c in rows:
  reviewobj=c.get('review',{}); flags=set(reviewobj.get('fields',[])); flags.add(reviewobj.get('field'))
  active={k: not c.get('studyExcluded') and bool(v) and k not in flags for k,v in c['forms'].items()}
  eligible_count+=sum(active[k] for k in labels if k!='past')
  title=f'<td class="meaning"><b>{mix(c["gloss"])}</b><div class="freq">{E(c["id"])} · {c["category"]} · {c["freq"]} tekrar</div></td>'
  cols=''.join(f'<td class="{"" if active[k] else "flag"}">{ar(c["forms"].get(k))}{"" if active[k] else "<small>TEST DIŞI</small>"}</td>' for k in labels)
  body.append(f'<tr data-id="{c["id"]}">{title}{cols}</tr>')
  note=['Tam aile test/ezber dışı.' if c.get('studyExcluded') else 'Yalnız mâzi ve anlam çalışılır.' if c.get('studyRestricted') else '',reviewobj.get('note'),c.get('learningNote')]
  if not c.get('studyExcluded') and c.get('mnemonic'):note.append('Çağrışım: '+c['mnemonic'])
  nt=' · '.join(x for x in note if x)
  if nt:body.append(f'<tr><td colspan="6" class="note">{mix(nt)}</td></tr>')
 pp.append(sheet('Fiil aileleri · Kaynak s. '+str(p-6),f'{len(rows)} aile · Frekanslar kaynağa göredir', '<div class="legend">Sarı (TEST DIŞI) biçimler yalnız kaynak gösterimidir; ezberleme. Birden çok fiil aynı Türkçe anlama gelebilir.</div><table class="verb-table"><thead><tr><th>Kaynak anlamı</th>'+''.join('<th>'+v+'</th>' for v in labels.values())+'</tr></thead><tbody>'+''.join(body)+'</tbody></table>',i,19,'verbs'))
assert eligible_count==779,eligible_count
doc('fiil-aileleri',pp)
# split groups without breaking same-root block
ed_groups=list(D['edatGroups'])
ed_batches=[ed_groups[:4],ed_groups[4:8],ed_groups[8:]]
pe=[]
for i,batch in enumerate(ed_batches,1):
 cards=[]
 for c in D['edat']:
  if c['group'] not in batch:continue
  x=f'<div class="card-head"><span class="card-id">{E(c["id"])}</span>{ar(c["sourceArabic"])}</div>'+para('Öğrenme:',c['learnGloss'],'label')+para('Kaynak:',c['sourceGloss'])+para('Bağlam:',c.get('note'))
  if not c['meaningQuiz']:x+=para('Dikkat:','Anlam testi dışı.','warning')
  if c.get('example'):x+=ar(c['example'])+para('Özgün örnek:',c.get('exampleGloss'))
  cards.append(f'<article data-id="{E(c["id"])}" class="card">{x}</article>')
 pe.append(sheet('Fiil + edat · Kaynak s. 34',f'{len(cards)} satır · Bağlama göre anlam','<div class="legend">Edat/nesne değiştikçe anlam değişebilir; eş anlamlı fiiller bulunabilir. Örnekler özgün eğitim cümleleridir.</div><div class="vgrid">'+''.join(cards)+'</div>',i,len(ed_batches),'edat'))
doc('fiil-edat',pe)
def quiz(qs):
 blocks=[];ans=[]
 for i,q in enumerate(qs,1):
  if isinstance(q,list):prompt,options,correct,explain=q
  else:prompt,options,correct,explain=(q[k] for k in ('prompt','options','correct','explanation'))
  blocks.append(f'<div class="quiz"><b>{i}.</b> {mix(prompt)}<div class="options">'+''.join('<span>'+chr(65+j)+') '+mix(v)+'</span>' for j,v in enumerate(options))+'</div></div>')
  ans.append(f'<b>{i}-{chr(65+correct)}</b> {mix(explain)}')
 return '<h2>Kendini kontrol et</h2>'+''.join(blocks)+'<div class="answers"><b>Cevap anahtarı</b><br>'+'<br>'.join(ans)+'</div>'
pg=[]
for i,c in enumerate(D['grammar'],1):
 body='<div class="callout">'+para('Temel fikir:',c['rule'])+para('Dikkat:',c['caveat'])+'</div>'
 if c.get('table'):body+='<table>'+''.join('<tr>'+''.join('<td>'+mix(v)+'</td>' for v in row)+'</tr>' for row in c['table'])+'</table>'
 ex=[]
 for x in c['examples']:
  ex.append('<div class="card">'+ar(x['ar'])+para('Anlam:',x['tr'])+para('Parçalar:',' / '.join(t[0]+' ('+t[1]+')' for t in x['parts']))+para('Neden:',x['why'])+'</div>')
 body+='<h2>Özgün örnekler · Ayet değildir</h2><div class="examples">'+''.join(ex)+'</div>'+quiz(c['questions'])
 pg.append(sheet(c['title'],f'Dilbilgisi {i:02d} · Özgün öğrenme açıklamaları',body,i,8,'grammar'))
doc('temel-dilbilgisi',pg)
for name,ls in [('fatiha',lessons[:7]),('ihlas-kevser',lessons[7:])]:
 pl=[]
 for i,c in enumerate(ls,1):
  b=ar(c['ar'],'ayah ar')+'<div class="callout">'+para('Gramer odağı:',c['focus'])+'</div>'
  words=[]
  for w in c['words']:
   words.append('<div class="card">'+ar(w['ar'])+para('Görev:',w['role'],'label')+para('Açıklama:',w['note'])+para('Parçalar:',w.get('parts'))+'</div>')
  b+='<div class="words">'+''.join(words)+'</div>'+quiz(c['questions'])
  pl.append(sheet(c['sura']+' '+str(c['verse'])+' · '+c['title'],'Standart öğretim yazımı · Mushaf işaretleri farklı olabilir · Meal/tefsir değildir',b,i,len(ls),'verse','Metin karşılaştırması: Diyanet Kur’an Platformu · Gramer: University of Leeds Quranic Arabic Corpus. İlim Talibi öğrenme yolundan ilhamla; ayet alıştırmaları bağımsız hazırlanmıştır.'))
 doc(name,pl)
with sync_playwright() as p:
 chrome=os.environ.get('CHROME_PATH')
 if not chrome and os.name=='nt':
  candidate=Path(r'C:\Program Files\Google\Chrome\Application\chrome.exe');chrome=str(candidate) if candidate.exists() else None
 browser=p.chromium.launch(executable_path=chrome,headless=True,args=['--host-resolver-rules=MAP * ~NOTFOUND'])
 for name,sheets in pages.items():
  content='<!doctype html><html lang="tr"><meta charset="utf-8"><title>Arapça Atölyesi · '+name+'</title><style>'+CSS+'</style><body>'+''.join(sheets)+'</body></html>'
  (out/(name+'.html')).write_text(content,encoding='utf-8')
  page=browser.new_page(viewport={'width':794,'height':1123},service_workers='block');page.route('**/*',lambda r:r.abort())
  page.set_content(content);page.emulate_media(media='print')
  # If needed, scale the body only, leaving full-width footer and heading intact.
  # No hidden overflow is accepted. Individual page scaling limited to about 88%.
  sizes=page.evaluate("""() => Array.from(document.querySelectorAll('.sheet'),s=>{const c=s.querySelector('.content'),f=s.querySelector('footer');const available=f.getBoundingClientRect().top-c.getBoundingClientRect().top-4;let scale=1;const height=()=>c.lastElementChild.getBoundingClientRect().bottom-c.getBoundingClientRect().top;while(height()>available+1&&scale>=.88){scale-=.015;c.style.zoom=String(scale)}return {scale:+scale.toFixed(3),actual:height(),avail:available,overflow:height()>available+2}})""")
  print(name,sizes,flush=True)
  if any(x['overflow'] or x['scale']<.875 for x in sizes):raise RuntimeError(name+' overflow')
  # capture the exact print HTML incl. scale values for independent QA
  (out/(name+'.html')).write_text(page.content(),encoding='utf-8')
  path=out/(name+'.pdf');page.pdf(path=path,format='A4',prefer_css_page_size=True,print_background=True,display_header_footer=False)
  reader=PdfReader(path); assert len(reader.pages)==len(sheets),(name,len(reader.pages),len(sheets))
  print(name,len(reader.pages),path.stat().st_size,flush=True);page.close()
 browser.close()

titles={'kelime-kartlari':'Kelime kartları','temel-dilbilgisi':'Temel dilbilgisi','fiil-aileleri':'Fiil aileleri','fiil-edat':'Fiil + edat','fatiha':'Fâtiha','ihlas-kevser':'İhlâs ve Kevser'}
source={f:subprocess.check_output(['git','-C',args.repo,'rev-parse',args.ref+':'+f]).decode().strip() for f in ('course-data.js','course.js','lessons.js')}
manifest=[]
for name,title in titles.items():
    path=out/(name+'.pdf');b=path.read_bytes()
    manifest.append({'file':path.name,'title':title,'pages':len(PdfReader(path).pages),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
(out/'manifest.json').write_text(json.dumps({'sourceBlobSha':source,'documents':manifest},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')