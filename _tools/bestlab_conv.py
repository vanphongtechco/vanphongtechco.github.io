import json,re,html,sys
d=json.load(open('bestlab.json'))
SKIP={7,15,18,20,21,22,26,27,19}
KEEP={'BIOBASE','DRAWELL','BESTLAB','PCR','DNA','RNA','ELISA','UV','VIS','CO2','UV/VIS','DSC','PRP','PRF','CGF','IVD','HEPA','ULPA','ESR','COD','BOD','QC','R&D','LED','LCD','PP','II','III','A2','RT-PCR','CACLP','PC','USB','GC','FT-IR','IR','UV-VIS','A2BIOBASE','B2'}
def sent(t):
    letters=[c for c in t if c.isalpha()]
    if not letters or sum(c.isupper() for c in letters)/len(letters)<0.7: return t
    out=[]; cap=True
    for w in re.split(r'(\s+)',t):
        core=re.sub(r'^[^\w]+|[^\w]+$','',w)
        if not w.strip(): out.append(w); continue
        if core.upper() in KEEP or re.search(r'\d',core) or ('-' in core and len(core)>3): nw=w
        else: nw=w.lower()
        if cap and nw[:1].isalpha(): nw=nw[0].upper()+nw[1:]
        cap = bool(re.search(r'[—–:!?.]$',w.strip())) or w.strip() in ('—','–','-','|')
        out.append(nw)
    s=''.join(out); return s.replace('A2BIOBASE','A2 – BIOBASE')
JUNK=re.compile(r'^(#|https?://|www\.|website|fanpage|youtube|liên hệ|ms\.? ngọc trâm|0986|biobase\s*[“"]|biobase\.com\.vn|nhắn |liên hệ tư vấn)',re.I)
SEP=re.compile(r'^[━─=\-_*]{4,}$')
BUL=re.compile(r'^(✓|✅|✔|•|-|\+|\*|►|▪|●|❖|➤|👉)\s*')
NUM=re.compile(r'^(\d️⃣|\d+[.)])\s*')
e=lambda s: html.escape(s,quote=False)
def body(a,title):
    lines=[]
    for p in a['ps']:
        for l in p.split('\n'):
            l=l.strip()
            if l: lines.append(l)
    if lines and re.sub(r'\W','',lines[0].lower())==re.sub(r'\W','',title.lower()): lines=lines[1:]
    lines=[l for l in lines if not JUNK.search(l) and not SEP.match(l)]
    lines=[re.sub(r'^[━─]+\s*','',l) for l in lines]
    h=[]; ul=[]
    def flush():
        if ul: h.append('<ul>'+''.join(f'<li>{x}</li>' for x in ul)+'</ul>'); ul.clear()
    for l in lines:
        if BUL.match(l): ul.append(e(BUL.sub('',l))); continue
        flush()
        letters=[c for c in l if c.isalpha()]
        caps= letters and sum(c.isupper() for c in letters)/len(letters)>0.8 and len(l)<120
        if caps or NUM.match(l) and len(l)<110 or (l.endswith(':') and len(l)<80):
            h.append(f'<p><b>{e(sent(l) if caps else l)}</b></p>')
        else: h.append(f'<p>{e(l)}</p>')
    flush()
    # dedupe consecutive
    return ''.join(h)
out=[]
for i,a in enumerate(d):
    if i in SKIP: continue
    t=sent(a['t']).strip(' !') + ('!' if a['t'].strip().endswith('!') else '')
    dt=re.search(r'\d\d/\d\d/\d{4}',a['dt']).group(0)
    imgs=a['imgs'] or [a['og']]
    imgs=[x if x.startswith('http') else 'https://bestlab.com.vn'+x for x in imgs]
    ex=a['ex'] or re.sub('<[^>]+>','',body(a,t))[:300]
    tag='Drawell' if 'drawell' in (a['t']+a['ex']).lower() else 'BIOBASE'
    out.append(dict(only='vi',src='https://bestlab.com.vn/'+a['u'],img=imgs[0],more_img=imgs[1:],date={'vi':dt},tag={'vi':tag},title={'vi':t},intro={'vi':[e(ex)]},html={'vi':body(a,t)},outro={'vi':'Liên hệ tư vấn – nhận catalogue – yêu cầu báo giá: Ms Ngọc Trâm, 0986 818 013.'},cta={'vi':'Liên hệ tư vấn'}))
json.dump(out,open('/home/claude/vanphongtechco.github.io/_tools/news_bestlab.json','w'),ensure_ascii=False,indent=0)
print(len(out))
for o in out[:40:4]: print(o['date']['vi'],o['title']['vi'])
import collections; print(collections.Counter(len(o['html']['vi'])<200 for o in out))
