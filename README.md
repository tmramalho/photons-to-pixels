# From Photons to Pixels

**The physics and engineering of digital image sensors**  
Third edition · v3.2.0 · December 2026

Follow light from a photon absorbed in silicon to the final photograph. The book works through charge transfer, readout noise, stacked CMOS, multiple conversion gain, LOFIC, global shutters, autofocus, lens diffraction, sampling, computational photography, event cameras and photon counting.

## Read the book

**[Download the PDF](https://github.com/tmramalho/photons-to-pixels/releases/download/v3.2.0/From-Photons-to-Pixels.pdf)** · **[Download the EPUB 3](https://github.com/tmramalho/photons-to-pixels/releases/download/v3.2.0/From-Photons-to-Pixels.epub)** · [Release v3.2.0](https://github.com/tmramalho/photons-to-pixels/releases/tag/v3.2.0)

## New in Part III

Start with [Why one pixel struggles to do everything](chapters/intro3.tex), an introductory chapter before Chapter 10. The concert example connects shadow noise, clipping, scan time and the cost of putting four times as many pixels in the same area. The introduction has its own contents entry. Existing chapter numbers stay the same.

| What would you like to understand? | Where to read |
| --- | --- |
| Conventional, partially stacked or fully stacked? What shifts inside a two-layer pixel? | [Chapter 11](chapters/text11.tex) compares Nikon Z6, Z6III and Z8 scan times and Sony Xperia 1 V pixel design. |
| Does one pixel supply one reading or two? | [Chapter 12](chapters/text12.tex) separates dual base ISO, two gain readings of a single exposure, interleaved rows and separate frames. |
| How do 50 MP and 200 MP sensors handle highlights? | [Chapter 13](chapters/text13.tex) compares LYTIA L910 and 901 by capture mode, grouping and motion. |
| What does a global shutter change in a real camera? | [Chapter 15](chapters/text15.tex) uses the Sony Alpha 9 III for sports, flash and burst timing. |

## Advanced HDR research

**[Read Chapter 30 on its own](https://github.com/tmramalho/photons-to-pixels/releases/download/v3.2.0/Advanced-HDR-Research.pdf)** · *Advanced HDR research* follows one exposure through a global shutter pixel with LOFIC. It then compares Canon's timed charge storage, Sony's triple conversion gain and overflow pixel, and Sony's chip-on-wafer readout. The 24 new illustrations lead into worked examples on handover noise, motion blur and conversion speed. In both full editions, select a linked technique in Chapter 30 to jump to the section that introduced it. The standalone chapter links to the full PDF, with raised numbers giving the printed pages for readers that open the book at the cover. The chapter cites Sakai and colleagues' 2017 technical report and three abstracts in the 2026 IEEE IEDM program.

[Executed notebooks](https://github.com/tmramalho/photons-to-pixels/releases/download/v3.2.0/Camera-Sensor-Labs.zip) · [Source with rendered figures](https://github.com/tmramalho/photons-to-pixels/releases/download/v3.2.0/Photons-to-Pixels-Source.zip) · [BibTeX](https://github.com/tmramalho/photons-to-pixels/releases/download/v3.2.0/Sensor-References.bib) · [SHA-256 checksums](https://github.com/tmramalho/photons-to-pixels/releases/download/v3.2.0/SHA256SUMS)

## Inside the book

The specification guide before the references links 54 familiar terms and questions to their chapters. The edition includes 153 explanatory drawings alongside the original 51 technical figures. Each of the 30 numbered chapters opens with terms you can look up in a camera manual, review or detector data sheet. Illustrated examples lead into the full technical treatment. Each chapter closes with a documented implementation and a way to interpret its specifications. Chapter 5 traces one six-pixel exposure through a CCD and an active-pixel CMOS sensor. Chapters 12–15 follow the same shadow and highlight through gain switching, overflow, HDR and shutter storage. Chapters 17–21 work from image formation to a contrast calculation for a particular fabric and pixel pitch.

The reflowable EPUB 3 uses MathML and has its own edition identifier. The [previous edition with Chapter 30 links](https://github.com/tmramalho/photons-to-pixels/releases/tag/v3.1.1), [first release of Chapter 30](https://github.com/tmramalho/photons-to-pixels/releases/tag/v3.1.0), [original third edition](https://github.com/tmramalho/photons-to-pixels/releases/tag/v3.0.0), [second edition](https://github.com/tmramalho/photons-to-pixels/releases/tag/v2.0.0) and [first edition](https://github.com/tmramalho/photons-to-pixels/releases/tag/v1.0.0) remain available for readers with notes in earlier copies.

The repository contains the [LaTeX manuscript](Photons.tex), [introductory drawings](sketches.py), [technical figures](figures.py), [ten Jupyter notebooks](labs/), [EPUB builder](build_epub.py) and [BibTeX bibliography](Sensor-References.bib). To keep the history small, the generated books, rendered diagrams, archives and notebook outputs are excluded.

## Where to start

| Question | Chapters | Experiment |
| --- | --- | --- |
| How does silicon count visible photons? | 1–4 | [Exposure budget](labs/01-photons.ipynb) |
| Where does read noise come from? | 5–9 | [Readout](labs/02-readout.ipynb) and [photon transfer](labs/03-photon-transfer.ipynb) |
| How can one exposure yield three gains? | 10–16 | [Overflow and multiple gain](labs/04-multi-gain.ipynb) and [shutter timing](labs/05-shutter.ipynb) |
| Do more pixels still help beyond the Airy disc diameter? | 17–21 | [Diffraction](labs/06-diffraction.ipynb) and [edge MTF](labs/07-slanted-edge.ipynb) |
| What can a burst recover? | 22–25 | [Motion and merging](labs/08-burst.ipynb) |
| What if pixels report changes or individual arrivals? | 26–29 | [Events](labs/09-events.ipynb) and [counting](labs/10-counting.ipynb) |
| How does global shutter HDR keep the highlights? | 30 | [Advanced HDR research](chapters/text30.tex) |

The worked examples label hypothetical designs and distinguish measured circuit results from product specifications. The text was developed with AI assistance and has not been independently peer reviewed.

## Build the books

Use Python 3.12, Pandoc 3.1 or newer, a Java runtime for EPUBCheck, and TeX Live with LaTeX Extra, Fonts Recommended and the AMS packages. On Ubuntu 24.04 install the system dependencies with the following command.

```sh
sudo apt-get install texlive-latex-extra texlive-fonts-recommended pandoc default-jre-headless
```

From the root of the repository, run the following commands.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python build.py
```

The build renders the illustrations, runs pdfLaTeX three times, typesets Chapter 30 with a local bibliography, assembles the EPUB with MathML and linked citations, validates the books, executes the default lab examples and writes the release files to `dist/`. No camera files or credentials are needed. The EPUB builder uses the first page of the print PDF for the cover.

## Editing

Edit the linked term guide in specifications.tex, the master file `Photons.tex`, the introduction in `chapters/intro3.tex`, the 30 numbered chapter files `chapters/text1.tex` to `chapters/text30.tex`, or the eight appendix files `chapters/extras1.tex` to `chapters/extras8.tex`. For a quick print preview run `python figures.py && python sketches.py` once, then `pdflatex Photons.tex`. Use the topic macro for section headings so that they appear in the PDF bookmarks and EPUB navigation. For a link to an earlier explanation, use `\revisit{13}{8}{the five-transistor LOFIC circuit}` with the chapter number and the one-based topic position in that chapter. Check the topic numbers when reordering sections. The EPUB builder supports the chapter macros used in this edition. When adding new macros, extend its renderer and update the validation counts as needed.

## References

The printed edition uses references.tex to keep the order of reference numbers and clickable titles stable without a bibliography processor. Sensor-References.bib is the portable BibTeX database with matching citation keys and links. Some records use the lead author and “others” or the publishing organization. Edit both if you change the source list. The database includes additional related reading. The book distinguishes product disclosures and hypothetical examples from experimental measurements.

## Numerical labs

The [lab guide](labs/README.md) explains the setup and optional rawpy import for Nikon NEF calibration pairs. The simulation examples run without external data. The optional camera-file path has not been tested with real exposures.
