"""Build the reflowable EPUB 3 edition from the same LaTeX and figure assets."""
from pathlib import Path
import re, subprocess, zipfile, html, io, xml.etree.ElementTree as ET
import fitz
from PIL import Image
R=Path(__file__).resolve().parent
base="From-Photons-to-Pixels"
out=R/(base+".epub")
book=(R/"Photons.tex").read_text()
items={}
spine=[]
parts=[]
dest={}
math_src=[]
def put(name,content,typ,props=""):
    items[name]=(content,typ,props)
def page(name,title,body,prop=""):
    code=f'''<?xml version="1.0" encoding="utf-8"?>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="en" xml:lang="en"><head><title>{html.escape(title)}</title><link rel="stylesheet" type="text/css" href="style.css"/></head><body>{body}</body></html>'''
    put(name+'.xhtml',code,'application/xhtml+xml',prop)
    spine.append(name)
def graphic(key,source=None):
    name='images/'+key+'.png'
    with fitz.open(source or R/'fig'/(key+'.pdf')) as d:
        p=d[0]
        scale=1600/p.rect.width
        m=p.get_pixmap(matrix=fitz.Matrix(scale,scale),alpha=False)
        im=Image.frombytes('RGB',(m.width,m.height),m.samples)
        b=io.BytesIO()
        if key.startswith('intro-room-') and key!='intro-room-curve':
            im.save(b,'PNG',optimize=True)
        else:
            im.quantize(256,dither=Image.Dither.NONE).save(b,'PNG',optimize=True)
        put(name,b.getvalue(),'image/png','cover-image' if key=='cover' else '')
    return name
def args(s):
    a=[];depth=0
    for i,c in enumerate(s):
        if c=='{':
            if depth==0:start=i+1
            depth+=1
        if c=='}':
            depth-=1
            if depth==0:a.append(s[start:i])
    assert depth==0,s
    return a
def math(s,block=False):
    s=re.sub(r'\\rm\s+([A-Za-z]+)',r'\\mathrm{\1}',s)
    math_src.append((s.replace(r'\bf 1',r'\mathbf{1}'),block))
    return f'@@M{len(math_src)}@@'
def inline(s):
    s=re.sub(r'\$([^$]+)\$',lambda m:math(m[1]),s)
    s=html.escape(s,quote=False).replace(r'\%','%').replace('--','–')
    s=re.sub(r'\\revisit\{(\d+A?)\}\{([a-z0-9-]+)\}\{([^{}]+)\}',
             lambda m:f'<a class="revisit" href="chapter{m[1]}.xhtml#s{m[2]}">{m[3]}</a>',s)
    s=re.sub(r'\\cite\{([^}]+)\}',lambda m:'['+', '.join(f'<a href="references.xhtml#ref-{k}">{dest[k]}</a>' for k in m[1].split(','))+']',s)
    s=re.sub(r'\\emph\{([^}]+)\}',r'<em>\1</em>',s)
    s=s.replace('~','&#160;')
    if '\\' in s: raise ValueError(s)
    return s
bib='<h1>References</h1><ol class="refs">'
for line in (R/'references.tex').read_text().splitlines():
    if not line.startswith(r'\bibitem'): continue
    key,author,url,title,venue=re.fullmatch(r'\\bibitem\{(.*?)\} (.*?) \\href\{(.+?)\}\{(.*?)\}\. \\emph\{(.*?)\}\.',line).groups()
    dest[key]=len(dest)+1
    bib+=f'<li id="ref-{key}">{inline(author)} <a href="{html.escape(url)}">{inline(title)}</a>. <em>{inline(venue)}</em>.</li>'
def render(s,num):
    result=''
    eq=fig=0
    for ln in s.splitlines():
        l=ln.strip()
        if not l:continue
        if l.startswith(r'\topic'):
            topic,title=args(l)
            result+=f'<h2 id="s{topic}">'+inline(title)+'</h2>'
        elif l.startswith(r'\study'):
            a,b=args(l)
            result+=f'<h3>{inline(a)}</h3><p>{inline(b)}</p>'
        elif l.startswith(r'\problem'):
            a,b=args(l)
            result+=f'<aside><h3>Check your reasoning</h3><p>{inline(a)}</p><p><em>Solution.</em> {inline(b)}</p></aside>'
        elif l.startswith(r'\names'):
            result+='<p class="names">'+inline(args(l)[0])+'</p>'
        elif l.startswith(r'\sketch'):
            key,caption=args(l)
            key='intro-'+key
            result+=f'<figure class="walk"><img src="{graphic(key)}" alt="{html.escape(caption)}"/><figcaption>{inline(caption)}</figcaption></figure>'
        elif l.startswith(r'\plot'):
            key,caption=args(l)
            fig+=1
            label='Figure '+num+'.'+str(fig)
            alt=html.escape(caption.split('.')[0].split('~')[0].split('$')[0].strip())
            result+=f'<figure><img src="{graphic(key)}" alt="{label}. {alt}"/><figcaption><strong>{label}.</strong> {inline(caption)}</figcaption></figure>'
        elif l.startswith(r'\begin{equation}'):
            eq+=1
            result+='<div class="equation">'+math(l[16:-14],True)+f'<span>({num}.{eq})</span></div>'
        elif l.startswith(r'\begin{center}'):
            s=l.split(r'\toprule')[1].split(r'\\\bottomrule')[0].strip().replace(r'\midrule','')
            rows=s.split(r'\\')
            result+='<div class="table"><table>'
            for i,row in enumerate(rows):
                tag='th' if i==0 else 'td'
                result+='<tr>'+''.join(f'<{tag}>{inline(col.strip())}</{tag}>' for col in row.split('&'))+'</tr>'
            result+='</table></div>'
        else:result+='<p>'+inline(l)+'</p>'
    return result

cover=graphic('cover',R/(base+'.pdf'))
page('cover','Cover',f'<div class="cover"><img src="{cover}" alt="From Photons to Pixels. The physics and engineering of digital image sensors. Fourth edition, v4.2.1."/></div>')
page('intro','How to read this book','<p class="tag">Fourth edition, v4.2.1 · December 2026</p><h1>From Photons to Pixels</h1><p class="subtitle">The physics and engineering of digital image sensors</p><h2>How to read this book</h2>'+render(book.split(r'\markboth{How to read this book}{}')[1].split(r'\begingroup')[0],'0'))
def link(name,title):return f'<li><a href="{name}.xhtml">{html.escape(title)}</a></li>'
nav='<nav epub:type="toc" id="toc"><h1>Contents</h1><ol>'+link('intro','How to read this book')
def chapter(n,appendix=False):
    label=chr(n+64) if appendix else str(n)
    prefix='Appendix' if appendix else 'Chapter'
    code=('appendix' if appendix else 'chapter')+label
    x=(R/'chapters'/(('extras' if appendix else 'text')+str(n)+'.tex')).read_text().splitlines()
    return chapter_page(x,code,prefix+' '+label,label)
def chapter_page(x,code,tag,label):
    title=args(x[0])[0]
    body=f'<p class="tag">{tag}</p><h1>{inline(title)}</h1>'+render('\n'.join(x[1:]),label)
    page(code,title,body)
    headings=[args(l) for l in x if l.startswith(r'\topic')]
    anchor=link(code,label+'  '+title)
    if not headings:return anchor
    sections=''.join(f'<li><a href="{code}.xhtml#s{i}">{inline(h)}</a></li>' for i,h in headings)
    return anchor[:-5]+'<ol hidden="hidden">'+sections+'</ol></li>'
for line in book.splitlines():
    if line.startswith(r'\division{'):
        roman,title,desc,i=args(line)
        name='part'+i
        page(name,title,f'<p class="tag">Part {roman}</p><h1>{inline(title)}</h1><p class="subtitle">{inline(desc)}</p><img src="{graphic(name)}" alt=""/>')
        nav+=link(name,roman+'  '+title)[:-5]+'<ol>'
    if line.startswith(r'\input{chapters/intro3}'):
        x=(R/'chapters'/'intro3.tex').read_text().splitlines()
        nav+=chapter_page(x,'intro3','Part III · Introduction','Introduction')
    if line.startswith(r'\chapters{'):
        lo,hi=map(int,args(line))
        nav+=''.join(chapter(i) for i in range(lo,hi))
        if hi == 10:
            nav+=chapter('9A')
        nav+='</ol></li>'
nav+='<li><span>Technical appendices</span><ol>'+''.join(chapter(i,True) for i in range(1,9))+'</ol></li>'
guide='<h1>Camera specifications by name</h1><p>Choose a term from a menu, review or data sheet to find the chapter where you can follow it into the camera.</p>'
for line in (R/'specifications.tex').read_text().splitlines():
    if not line.strip():continue
    term,n,question=args(line)
    guide+=f'<p class="entry"><a href="chapter{n}.xhtml"><strong>{inline(term)}</strong> · {n}</a><br/>{inline(question)}</p>'
page('guide','Camera specifications by name',guide)
nav+=link('guide','Camera specifications by name')
page('references','References',bib+'</ol>')
page('contents','Contents',nav+link('references','References')+'</ol></nav>','nav')
spine.insert(2,spine.pop())
# Convert in a single pass. Native MathML retains the source as an annotation.
macros='\n'.join(l for l in book.splitlines() if l.startswith(r'\newcommand') and re.search(r'\{\\(e|unit|um|el|dd|uv|sinc)\}',l))
s=macros+'\n\n'+'\n\n'.join((r'\['+x+r'\]') if b else '$'+x+'$' for x,b in math_src)
conv=subprocess.run(['pandoc','--from=latex','--to=html5','--mathml','--wrap=none'],input=s,text=True,capture_output=True,check=True)
if conv.stderr:print(conv.stderr)
maths=re.findall(r'<math\b.*?</math>',re.sub(r' displaystyle="(?:true|false)"','',conv.stdout),re.S)
assert len(maths)==len(math_src),(len(maths),len(math_src))
for file,(data,mime,prop) in list(items.items()):
    if not file.endswith('xhtml'):continue
    if '@@M' in data:
        data=re.sub(r'@@M(\d+)@@',lambda m:maths[int(m[1])-1],data)
        put(file,data,mime,'mathml')
    ET.fromstring(data)
put('style.css','''
body{margin:4% 4%;font-family:serif;line-height:1.48}
h1,h2,h3,.tag,figcaption,table,nav,.subtitle{font-family:sans-serif}
h1,h2,h3{line-height:1.18;text-align:left;break-after:avoid;page-break-after:avoid;hyphens:none}
h1{font-size:1.75em;margin:.35em 0 1.2em}
h2{font-size:1.24em;margin:1.6em 0 .55em;color:#08797e}
h3,.tag,.names{font-weight:bold;color:#ae492c;font-size:1.04em;margin:1.3em 0 .25em}
.names{font-family:sans-serif;margin:-.85em 0 1.5em;line-height:1.35}.walk{margin:1.1em 0}.tag{font-size:.82em;letter-spacing:.09em;text-transform:uppercase;margin-top:2em}
p{margin:.72em 0;orphans:2;widows:2}
.subtitle{font-size:1.21em;line-height:1.38;margin-bottom:2em}
a{color:#007477;text-decoration:underline}
.entry{break-inside:avoid}.entry a{font-family:sans-serif}figure,aside{margin:1.6em 0;break-inside:avoid}
aside{border-top:2px solid #08797e;padding:.1em .6em;font-size:.95em}
img{display:block;width:100%;height:auto;max-width:100%;margin:0 auto}
.cover img{max-height:94vh;object-fit:contain}
figcaption{font-size:.88em;text-align:left;line-height:1.4;margin:.65em 0}
figcaption strong{color:#08797e}
.table,.equation{overflow-x:auto;margin:1em 0;break-inside:avoid}
table{border-collapse:collapse;width:100%;font-size:.82em}
th,td{border-bottom:1px solid #90adae;text-align:left;padding:.45em .28em}
th{color:#007477}
math{font-size:1em} math[display="block"]{margin:.45em auto} aside p{margin:.5em 0}
.equation{padding:.35em 0;text-align:center}
.equation span{display:block;font-size:.82em;text-align:right}
nav ol{list-style:none;padding-left:0}
nav ol ol{padding-left:1em;font-weight:normal}
nav li{margin:.65em 0}
nav>ol>li{margin:1em 0;font-weight:bold}
.refs{padding-left:1.8em}.refs li{margin:1em 0}
@media (prefers-color-scheme:dark){a,h2,th,figcaption strong{color:#59cfc5}h3,.tag,.names{color:#ffad83}}
@media (max-width:480px){table{font-size:.73em}.equation math{font-size:.86em}}
''','text/css')
ids={name:'item'+str(j) for j,name in enumerate(items)}
manifest=''.join(f'<item href="{name}" id="{ids[name]}" media-type="{t}"'+(f' properties="{p}"' if p else '')+'/>' for name,(_,t,p) in items.items())
order=''.join('<itemref idref="'+ids[name+'.xhtml']+'"/>' for name in spine)
opf=f'''<?xml version="1.0" encoding="UTF-8"?>
<package xmlns="http://www.idpf.org/2007/opf" unique-identifier="uid" version="3.0" xml:lang="en">
<metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
<dc:identifier id="uid">urn:uuid:7c8913b7-7149-4e25-aec8-3a1cc99af2b1</dc:identifier>
<dc:title>From Photons to Pixels (Fourth Edition, v4.2.1)</dc:title><dc:language>en</dc:language>
<dc:description>The physics and engineering of digital image sensors. Fourth edition, v4.2.1.</dc:description>
<dc:date>2026-12-17</dc:date><meta property="dcterms:modified">2026-12-17T00:00:00Z</meta>
</metadata><manifest>{manifest}</manifest><spine>{order}</spine></package>'''
with zipfile.ZipFile(out,'w',compression=zipfile.ZIP_DEFLATED) as z:
    z.writestr('mimetype','application/epub+zip',compress_type=zipfile.ZIP_STORED)
    z.writestr('META-INF/container.xml','''<?xml version="1.0"?><container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles><rootfile full-path="EPUB/package.opf" media-type="application/oebps-package+xml"/></rootfiles></container>''')
    z.writestr('EPUB/package.opf',opf)
    for name,(data,_,_) in items.items():z.writestr('EPUB/'+name,data)
print(out,len(spine),'spine items,',len(maths),'expressions')
