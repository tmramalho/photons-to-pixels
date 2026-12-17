"""Build both editions and the downloadable lab and source archives."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import sys, os, subprocess, io, contextlib, base64, shutil, hashlib
import fitz, nbformat, epubcheck
import matplotlib
matplotlib.use("Agg")
from matplotlib import pyplot as plt

root = Path(__file__).resolve().parent
os.chdir(root)
dist = Path("dist")
dist.mkdir(exist_ok=True)
base = "From-Photons-to-Pixels"

def run(*args):
    subprocess.run(args, check=True)

def execute(path):
    """Run the documented numerical examples offline using the Agg backend."""
    n = nbformat.read(path, 4)
    scope = {"__name__": "__main__"}
    idx = 0
    plt.close("all")
    for cell in n.cells:
        if cell.cell_type != "code":
            continue
        idx += 1
        cell.execution_count = idx
        cell.outputs = []
        buf = io.StringIO()
        def flush():
            if buf.tell():
                cell.outputs.append(nbformat.v4.new_output("stream", name="stdout", text=buf.getvalue()))
                buf.seek(0)
                buf.truncate()
        def show():
            flush()
            output = io.BytesIO()
            plt.savefig(output, format="png", dpi=105, bbox_inches="tight")
            data = {"image/png":base64.b64encode(output.getvalue()).decode(), "text/plain":"Matplotlib figure"}
            cell.outputs.append(nbformat.v4.new_output("display_data", data=data))
            plt.close()
        plt.show = show
        with contextlib.redirect_stdout(buf):
            exec(cell.source.replace("%matplotlib inline", ""), scope)
        flush()
    nbformat.validate(n)
    return nbformat.writes(n)

run(sys.executable, "figures.py")
run(sys.executable, "sketches.py")
for _ in range(3):
    run("pdflatex", "-interaction=nonstopmode", "-halt-on-error", "Photons.tex")
if "undefined references" in Path("Photons.log").read_text(errors="replace"):
    raise RuntimeError("Unresolved LaTeX reference")
with fitz.open("Photons.pdf") as pdf:
    urls = {l["uri"] for page in pdf for l in page.get_links() if "uri" in l}
    assert len(urls)>=110 and len(pdf)>=350
    # Check each heading against text on its bookmark destination page.
    import re, unicodedata
    def normalized(s):
        return re.sub('[^a-z0-9]', '', unicodedata.normalize("NFKC",s).lower())
    page_text = [normalized(page.get_text()) for page in pdf]
    topics = [(title,n) for level,title,n in pdf.get_toc() if level==3]
    assert len(topics)==sum(p.read_text().count(r'\topic{') for p in Path("chapters").glob("*.tex"))
    for title,n in topics:
        assert n>0 and normalized(title) in page_text[n-1], (title,n)
    # The same named headings serve the book, the EPUB and the excerpt.
    # Check actual PDF link targets, including headings that share a page.
    from itertools import groupby
    manuscript = Path('chapters/text30.tex').read_text()
    backrefs = [(int(ch),sec) for ch,sec in
                re.findall(r'\\revisit\{(\d+)\}\{([a-z0-9-]+)\}',manuscript)]
    assert backrefs and all(0 < ch < 30 for ch,sec in backrefs)
    intro_title = Path('chapters/intro3.tex').read_text().splitlines()[0].split('{',1)[1][:-1]
    # Resolve keys by heading, including destinations sharing a page.
    keys = {}
    for ch in range(1,31):
        raw = Path(f'chapters/text{ch}.tex').read_text()
        pairs = re.findall(r'^\\topic\{([a-z0-9-]+)\}\{(.+)\}$',raw,re.M)
        assert len(pairs) == raw.count(r'\topic{')
        assert len({slug for slug,_ in pairs}) == len(pairs)
        keys[ch] = iter(pairs)
    chapter = 0
    in_intro = False
    starts, targets, page_labels = {}, {}, {}
    for level,title,page,dest in pdf.get_toc(simple=False):
        if level==2:
            in_intro = title == intro_title
            if in_intro:
                starts['intro3'] = page-1
                continue
            chapter += 1
            starts[chapter] = page-1
        if level==3 and not in_intro and chapter in keys:
            sec,heading = next(keys[chapter])
            assert normalized(heading) == normalized(title), (chapter,heading,title)
            key = (chapter,sec)
            targets[key] = (page-1,round(dest['to'].y,1))
            page_labels[key] = pdf[page-1].get_label()
    assert all(next(it, None) is None for it in keys.values())
    def runs(items):
        # A link that wraps onto two lines has more than one annotation.
        return [k for k,_ in groupby(items)]
    actual = [(a['page'],round(a['to'].y,1))
              for p in range(starts[30],starts[31]) for a in pdf[p].get_links()
              if 0 <= a.get('page',-1) < starts[30]]
    assert runs(actual) == runs(targets[key] for key in backrefs), "Incorrect PDF section link"
    assert starts[9] < starts['intro3'] < starts[10]
    # Verify the links in the new chapter and in the revised numbered chapters.
    for key in ('intro3',*range(1,30)):
        path = 'intro3' if key == 'intro3' else 'text'+str(key)
        earlier = re.findall(r'\\revisit\{(\d+)\}\{([a-z0-9-]+)\}',Path('chapters/'+path+'.tex').read_text())
        stop = starts['intro3' if key==9 else 10 if key=='intro3' else key+1]
        links = [(a['page'],round(a['to'].y,1))
                 for p in range(starts[key],stop) for a in pdf[p].get_links()
                 if 0 <= a.get('page',-1) < starts[31]]
        assert runs(links) == runs(targets[int(ch),sec] for ch,sec in earlier), key
    print(len(backrefs), "links to",len(set(backrefs)),"sections in",
          len(set(ch for ch,sec in backrefs)),"earlier chapters")
    print(len(pdf), "pages,", len(urls), "reference URLs")
shutil.copyfile("Photons.pdf",base+".pdf")
run(sys.executable, "build_epub.py")
run("java", "-jar", str(Path(epubcheck.__file__).with_name("epubcheck.jar")),base+".epub")
with ZipFile(base+".epub") as z:
    data = b''.join(z.read(k) for k in z.namelist() if k.endswith(".xhtml"))
    tex = ''.join(p.read_text() for p in Path('chapters').glob('*.tex'))
    assert data.count(b"<figure>") == tex.count(r'\plot{') == 51
    assert data.count(b'<figure class="walk">') == tex.count(r'\sketch{') == 192
    names=re.findall(rb'<figure[^>]*><img src="([^"]+)"',data)
    assert len(names)==len(set(names))==tex.count(r'\plot{')+tex.count(r'\sketch{')
    assert all('EPUB/'+n.decode() in z.namelist() for n in names)
    assert data.count(b'<p class="entry">')==68
    assert data.count(b'<p class="names">') == 31
    assert data.count(b"<math ") == tex.count('$')//2 + tex.count(r'\begin{equation}') >= 950
    assert data.count(b'<h2 id="s') == tex.count(r'\topic{') >= 200
    links = re.findall(rb'class="revisit" href="chapter(\d+)\.xhtml#s([a-z0-9-]+)"',
                       z.read("EPUB/chapter30.xhtml"))
    assert [(int(ch),sec.decode()) for ch,sec in links] == backrefs
    for ch,sec in set(backrefs):
        body = z.read(f"EPUB/chapter{ch}.xhtml")
        assert body.count(f'<h2 id="s{sec}">'.encode()) == 1, (ch,sec)
    assert z.read('EPUB/contents.xhtml').count(b'href="intro3.xhtml"') == 1
    for ch,sec in re.findall(rb'class="revisit" href="chapter(\d+)\.xhtml#s([a-z0-9-]+)"',data):
        assert f'<h2 id="s{sec.decode()}">'.encode() in z.read(f"EPUB/chapter{int(ch)}.xhtml")
assets = [base+".pdf",base+".epub","Sensor-References.bib"]
for name in assets:
    shutil.copyfile(name,dist/name)
def chapter_excerpt():
    """Typeset the chapter with its own working citations and bibliography."""
    from tempfile import TemporaryDirectory
    title = 'Advanced-HDR-Research'
    chapter = Path("chapters/text30.tex").read_text()
    keys = {key for citation in re.findall(r'\\cite\{([^}]+)\}',chapter)
            for key in citation.split(',')}
    refs = [s for s in Path("references.tex").read_text().splitlines()
            if s.startswith(r"\bibitem") and s.split('}',1)[0][9:] in keys]
    assert len(refs) == len(keys) == 4
    preamble = Path("Photons.tex").read_text().split(r'\begin{document}')[0]
    # The extract travels alone. Link to the matching release by physical PDF
    # page and show its printed page number for viewers that ignore fragments.
    url = "https://github.com/tmramalho/photons-to-pixels/releases/download/v4.1.0/"+base+".pdf"
    for ch,sec in sorted(set(backrefs)):
        idx = f"{ch}-{sec}"
        printed = page_labels[ch,sec]
        physical = targets[ch,sec][0]+1
        assert printed.isdigit()
        preamble += rf"""
\expandafter\def\csname back{idx}\endcsname#1{{\href{{{url}\#page={physical}}}{{#1\,\textsuperscript{{\sffamily {printed}}}}}}}
"""
    preamble += r"""
\renewcommand{\revisit}[3]{\csname back#1-#2\endcsname{#3}}
\let\booknames\names
\renewcommand{\names}[1]{\booknames{#1}\noindent{\small\itshape
A global shutter ends all rows together, even if the camera reads them later. A second gain can measure charge that survived. LOFIC stores excess charge during exposure. Can both stores preserve the same instant? Teal links open the book. Raised numbers give its pages in v4.1.0.\par}\medskip}
"""
    content = preamble + r"""
\hypersetup{pdftitle={Advanced HDR research (From Photons to Pixels, Chapter 30)}}
\begin{document}
\mainmatter\color{ink}
\setcounter{chapter}{29}
\input{chapters/text30}
\clearpage\phantomsection\addcontentsline{toc}{chapter}{References}
\begin{thebibliography}{99}\small\raggedright
""" + "\n".join(refs) + r"""
\end{thebibliography}
\end{document}
"""
    name = title + ".pdf"
    with TemporaryDirectory(dir=root) as temp:
        folder=Path(temp)
        src = folder/(title+".tex")
        src.write_text(content)
        for _ in range(2):
            run('pdflatex','-interaction=nonstopmode','-halt-on-error',
                '-output-directory='+str(folder.relative_to(root)),str(src.relative_to(root)))
        assert 'undefined references' not in (folder/(title+'.log')).read_text(errors='replace')
        with fitz.open(folder/name) as pdf:
            external = [a['uri'] for p in pdf for a in p.get_links() if 'uri' in a]
            expected = [url+'#page='+str(targets[k][0]+1) for k in backrefs]
            assert runs(u for u in external if u.startswith(url)) == runs(expected)
            assert len(set(external)-set(expected)) == len(refs)
            assert 'Advanced HDR research' in pdf[0].get_text()
            print(len(pdf), "pages in chapter extract")
        shutil.copyfile(folder/name,dist/name)
    return name

assets.append(chapter_excerpt())


shutil.copyfile("labs/Shutter-Lab.html",dist/"Shutter-Lab.html")
assets.append("Shutter-Lab.html")

labs = sorted(Path("labs").glob("*.ipynb"))
assert len(labs)==11
with ZipFile(dist/"Camera-Sensor-Labs.zip","w",ZIP_DEFLATED) as z:
    for p in labs:
        print("Checking",p)
        z.writestr(str(p),execute(p))
    for name in ["labs/README.md","labs/requirements.txt","labs/hdr_room.py","labs/interior.exr","labs/Shutter-Lab.html"]:
        z.write(name)
with ZipFile(dist/"Photons-to-Pixels-Source.zip","w",ZIP_DEFLATED) as z:
    for name in ["README.md","Photons.tex","specifications.tex","references.tex","Sensor-References.bib","figures.py","sketches.py","build_epub.py","build.py","requirements.txt",".gitignore"]:
        z.write(name)
    # Only ship figures used by this edition, even after a rebuild in an old checkout.
    used = {'cover', *('part'+str(n) for n in range(1,7))}
    used.update(re.findall(r'\\plot\{([^}]+)\}',tex))
    used.update('intro-'+k for k in re.findall(r'\\sketch\{([^}]+)\}',tex))
    for name in sorted(used):
        z.write('fig/'+name+'.pdf')
    for pattern in ["chapters/*.tex","labs/*.ipynb","labs/*.md","labs/*.txt","labs/hdr_room.py","labs/interior.exr","labs/Shutter-Lab.html"]:
        for p in sorted(Path().glob(pattern)):
            z.write(p)
assets += ["Camera-Sensor-Labs.zip","Photons-to-Pixels-Source.zip"]
(dist/"SHA256SUMS").write_text("".join(hashlib.sha256((dist/x).read_bytes()).hexdigest()+"  "+x+"\n" for x in assets))
