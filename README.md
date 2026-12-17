# From Photons to Pixels

**The physics and engineering of digital image sensors**  
Fourth edition · v4.2.1 · December 2026

Follow light from a photon absorbed in silicon to the final photograph. The book works through charge transfer, readout noise, stacked CMOS, multiple conversion gain, LOFIC, global shutters, autofocus, lens diffraction, sampling, computational photography, event cameras and photon counting.

## Read the book

**[Download the PDF](https://github.com/tmramalho/photons-to-pixels/releases/download/v4.2.1/From-Photons-to-Pixels.pdf)** · **[Download the EPUB 3](https://github.com/tmramalho/photons-to-pixels/releases/download/v4.2.1/From-Photons-to-Pixels.epub)** · [Release v4.2.1](https://github.com/tmramalho/photons-to-pixels/releases/tag/v4.2.1)

## Fourth edition

[Chapter 9A](chapters/text9A.tex) closes Part II with a camera test. At f/2.8 and 1/1000, will ISO 6400 give a cleaner jersey than ISO 800 pushed three stops? Compare the shadows and the scoreboard before picking a setting. [Lab 12](labs/12-iso.ipynb) lets you vary the noise and the clipping point.

[Chapter 13](chapters/text13.tex) starts with a bracket at an empty piano, then brings the pianist back. Follow a moving finger across the keys to see what changes when two gains come from different frames, neighboring rows or one packet of electrons. Chapter 14 picks up the missing contrast in the cafe sign.

* Pause the curtains, try a common reset on a uniform wall, and build a leaning stripe one row at a time. Download [Shutter-Lab.html](https://github.com/tmramalho/photons-to-pixels/releases/download/v4.2.1/Shutter-Lab.html) and open it in a browser to play the scan in slow motion, or run [Lab 05](labs/05-shutter.ipynb) to work through the equations. The slow-motion demonstration by [The Slow Mo Guys](https://www.youtube.com/watch?v=8nyQWmflve4) inspired the experiments in Chapter 5.

* [CCD and CMOS](chapters/text5.tex) compares curtain travel, electronic first curtain, rolling and global exposure before the Nikon speed comparison. Track the window pixel through the column circuit to the [RAW file](chapters/text8.tex).
* [Two gains](chapters/text13.tex) and [overflow storage](chapters/text14.tex) follow one six-millisecond exposure. Why does the edge of a letter disappear later than the first pixel fills?
* A stitch on the runner's vest carries the [design exercise](chapters/text16.tex) through image formation, aperture, diffraction, contrast and sampling to [false color](chapters/text21.tex). The last chapter tests the timing of the highlights at the finish.
* Labs 04, 05 and 06 reproduce the sign, the shutter comparison and the weave. Past versions remain in the [release history](https://github.com/tmramalho/photons-to-pixels/releases).

## From capture to the finished picture

* [The concert](chapters/intro3.tex) follows exposure compensation, Auto ISO, the effect of focal length on motion blur and the loss of shadow detail when protecting highlights.
* [HDR photography](chapters/text15.tex) compares the same room captured with a simulated ordinary pixel, single-exposure overflow storage and a four-stop bracket. It follows the data through highlight recovery, tone mapping, printing and HDR display.
* [Computational photography](chapters/text23.tex) covers halos, local contrast, deghosting and comparisons between a phone image and its SDR export.
* [Lab 11](labs/11-hdr-room.ipynb) reproduces the hotel photographs and lets you change the camera model. Download the [executed labs](https://github.com/tmramalho/photons-to-pixels/releases/download/v4.2.1/Camera-Sensor-Labs.zip) to run it offline with the photograph.

## Sensor architectures in Part III

Start with [Why one pixel struggles to do everything](chapters/intro3.tex), an introductory chapter before Chapter 10. The concert example connects shadow noise, clipping, scan time and the cost of putting four times as many pixels in the same area. The introduction has its own contents entry.

| What would you like to understand? | Where to read |
| --- | --- |
| Conventional, partially stacked or fully stacked? What shifts inside a two-layer pixel? | [Chapter 11](chapters/text11.tex) compares Nikon Z6, Z6III and Z8 scan times and Sony Xperia 1 V pixel design. |
| What does a global shutter change in a real camera? | [Chapter 12](chapters/text12.tex) uses the Sony Alpha 9 III for sports, flash and burst timing. |
| What does dual base ISO buy? | [Chapter 9A](chapters/text9A.tex) compares the Lumix S1H bases, conversion gain, Cine EI and RAW metadata. |
| Is a triple-gain pixel always read three times? | [Chapter 13](chapters/text13.tex) compares a two-read research chip with Sony TCG-HDR. |
| How do 50 MP and 200 MP sensors handle highlights? | [Chapter 14](chapters/text14.tex) compares LYTIA L910 and 901 by capture mode, grouping and motion. |
| Why does a short highlight exposure change a moving edge? | [Chapter 15](chapters/text15.tex) follows the times kept in an HDR image and the effect of the edit. |

## Advanced HDR research

**[Read Chapter 30 on its own](https://github.com/tmramalho/photons-to-pixels/releases/download/v4.2.1/Advanced-HDR-Research.pdf)** · *Advanced HDR research* follows one exposure through a global shutter pixel with LOFIC. It then compares Canon's timed charge storage, Sony's triple conversion gain and overflow pixel, and Sony's chip-on-wafer readout. The 24 new illustrations lead into worked examples on handover noise, motion blur and conversion speed. In both full editions, select a linked technique in Chapter 30 to jump to the section that introduced it. The standalone chapter links to the full PDF, with raised numbers giving the printed pages for readers that open the book at the cover. The chapter cites Sakai and colleagues' 2017 technical report and three abstracts in the 2026 IEEE IEDM program.

[Executed notebooks](https://github.com/tmramalho/photons-to-pixels/releases/download/v4.2.1/Camera-Sensor-Labs.zip) · [Source with rendered figures](https://github.com/tmramalho/photons-to-pixels/releases/download/v4.2.1/Photons-to-Pixels-Source.zip) · [BibTeX](https://github.com/tmramalho/photons-to-pixels/releases/download/v4.2.1/Sensor-References.bib) · [SHA-256 checksums](https://github.com/tmramalho/photons-to-pixels/releases/download/v4.2.1/SHA256SUMS)

## Inside the book

The specification guide before the references links 72 familiar terms and questions to their chapters. The edition includes 208 explanatory diagrams and photographic plates alongside the original 51 technical figures. Each of the 31 numbered chapters opens with terms you can look up in a camera manual, review or detector data sheet. Illustrated examples lead into the full technical treatment. Each chapter includes a documented implementation and a way to interpret its specifications. Chapter 5 traces one six-pixel exposure through a CCD and an active-pixel CMOS sensor. Chapters 11 and 12 compare scanning faster with saving a common instant. Chapters 13–15 trace highlights through gain switching, overflow storage and HDR rendering. Chapters 17–21 work from image formation to a contrast calculation for a particular fabric and pixel pitch.

The reflowable EPUB 3 uses MathML and has its own edition identifier. The [previous release](https://github.com/tmramalho/photons-to-pixels/releases/tag/v4.2.0), [shutter revision](https://github.com/tmramalho/photons-to-pixels/releases/tag/v4.1.0), [earlier edition with Chapter 30 links](https://github.com/tmramalho/photons-to-pixels/releases/tag/v3.1.1), [first release of Chapter 30](https://github.com/tmramalho/photons-to-pixels/releases/tag/v3.1.0), [original third edition](https://github.com/tmramalho/photons-to-pixels/releases/tag/v3.0.0), [second edition](https://github.com/tmramalho/photons-to-pixels/releases/tag/v2.0.0) and [first edition](https://github.com/tmramalho/photons-to-pixels/releases/tag/v1.0.0) remain available for readers with notes in earlier copies.

The repository contains the [LaTeX manuscript](Photons.tex), [introductory drawings](sketches.py), [technical figures](figures.py), [twelve Jupyter notebooks](labs/), [EPUB builder](build_epub.py) and [BibTeX bibliography](Sensor-References.bib). To keep the history small, the generated books, rendered diagrams, archives and notebook outputs are excluded.

## Where to start

| Question | Chapters | Experiment |
| --- | --- | --- |
| How does silicon count visible photons? | 1–4 | [Exposure budget](labs/01-photons.ipynb) |
| Where does read noise come from? | 5–9 | [Readout](labs/02-readout.ipynb) and [photon transfer](labs/03-photon-transfer.ipynb) |
| Should I raise ISO or brighten the RAW later? | 9A | [ISO and HDR](labs/12-iso.ipynb) |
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

### Photograph and reproducibility

The radiance input is Greg Zaal’s CC0 panorama for Poly Haven, [interior.exr and license.txt from Blender 4.2.0](https://github.com/blender/blender/tree/v4.2.0/release/datafiles/studiolights/world). The source and lab release archives include the original EXR file. A fresh source checkout retrieves this 198 KiB asset from Blender's tagged repository during the first build and verifies its SHA-256 digest in [hdr_room.py](labs/hdr_room.py). To build offline use the source archive or copy that exact file into the labs directory before building. The exposure settings and electron counts illustrate a model sensor. No sensor identification or exposure metadata is inferred from the panorama.

## Editing

Edit the linked term guide in specifications.tex, the master file `Photons.tex`, the introduction in `chapters/intro3.tex`, the 31 numbered chapter files including Chapter 9A, `chapters/text1.tex` to `chapters/text30.tex`, or the eight appendix files `chapters/extras1.tex` to `chapters/extras8.tex`. For a quick print preview run `python figures.py && python sketches.py` once, then `pdflatex Photons.tex`. Give each section a stable identifier. For example, the heading `\topic{what-ends-the-exposure}{What ends the exposure?}` and the link `\revisit{5}{what-ends-the-exposure}{shutter timing}` share the same key. Keep it when moving or renaming a section within its chapter. If moving across chapters, update the chapter in each reference. The EPUB builder supports the chapter macros used in this edition. When adding new macros, extend its renderer and update the validation counts as needed.

## References

The printed edition uses references.tex to keep the order of reference numbers and clickable titles stable without a bibliography processor. Sensor-References.bib is the portable BibTeX database with matching citation keys and links. Some records use the lead author and “others” or the publishing organization. Edit both if you change the source list. The database includes additional related reading. The book distinguishes product disclosures and hypothetical examples from experimental measurements.

## Numerical labs

The [lab guide](labs/README.md) explains the setup and optional rawpy import for Nikon NEF calibration pairs. The simulation examples run without external data. The optional camera-file path has not been tested with real exposures.
