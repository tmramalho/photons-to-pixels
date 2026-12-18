# From Photons to Pixels

**The physics and engineering of digital image sensors**  
Fifth edition · v5.0.0 · December 2026

Why does the same shadow look clean in one RAW file and streaky in another? Why can a fast shutter leave a sharp but bent tennis racket? This book connects familiar photographs to the physics of light, the circuits in the sensor and the decisions the camera makes on the way to the final picture.

## Read the book

**[Download the PDF](https://github.com/tmramalho/photons-to-pixels/releases/download/v5.0.0/From-Photons-to-Pixels.pdf)** · **[Download the EPUB 3](https://github.com/tmramalho/photons-to-pixels/releases/download/v5.0.0/From-Photons-to-Pixels.epub)** · [Release v5.0.0](https://github.com/tmramalho/photons-to-pixels/releases/tag/v5.0.0)

## Reading the fifth edition

How does a photographer lose five stops of dynamic range in a bookshop? Why do 900 of the 1,000 electrons we were watching seem to disappear halfway through a measurement of a pianist’s jacket? How can covering half a lens put **more** light into a dark part of the picture?

The fifth edition rewrites all 33 chapters around the questions that arise as we follow a photograph through a camera. The equations, circuits and worked examples are part of the investigation. New drawings in [Chapter 5](chapters/text5.tex), [Chapter 16](chapters/text16.tex) and [Chapter 22](chapters/text22.tex) follow those three puzzles. If you have notes in [the fourth edition](https://github.com/tmramalho/photons-to-pixels/releases/tag/v4.5.0), the chapters and section links retain their places. Page numbers have changed.

A sunlit sign and a shelf in a dim bookshop set up [Chapter 5](chapters/text5.tex). Would a 14-bit file preserve the lettering on both? The chapter works through four exposures, follows the signal from photodiode to RAW code and explains how to interpret the [Photons to Photos charts](https://www.photonstophotos.net/Charts/PDR.htm).

[Chapter 6](chapters/text6.tex) starts with a racket that looks sharp but leans at 1/4000 second. The moving curtains determine when each row sees the racket. [Shutter-Lab.html](https://github.com/tmramalho/photons-to-pixels/releases/download/v5.0.0/Shutter-Lab.html) runs offline and [Lab 05](labs/05-shutter.ipynb) works through the equations. The slow-motion demonstration by [The Slow Mo Guys](https://www.youtube.com/watch?v=8nyQWmflve4) inspired these experiments.

After the curtains close, the camera has to measure the charge in every pixel. [Chapter 7](chapters/text7.tex) follows a lit window through a CCD and a CMOS sensor. [Chapter 8](chapters/text8.tex) shows how the 900 electrons from the window produce a voltage. [Chapter 9](chapters/text9.tex) explains how two voltage readings can cancel a source of noise.

[Chapter 10](chapters/text10.tex) compares ISO 6400 with ISO 800 pushed three stops. A photograph of a concert shows what happens to a bright sign outside the window and the dark stripes in the pianist’s jacket. [Chapter 11](chapters/text11.tex) shows how to measure the camera using your own RAW files.

[Chapter 12](chapters/text12.tex) closes Part II with a runner whose eye stays inside the AF box while the hair above her ear comes out sharp. The light from two sides of the lens produces two slightly different images. A shift of six tenths of a pixel tells the camera which way to focus. [Lab 13](labs/13-autofocus.ipynb) lets you change the light level, the tracking delay and the runner’s speed.

Part III opens with [the optical stack](chapters/text13.tex), including the fabrication of a multidirectional autofocus pixel. [Stacking silicon](chapters/text14.tex) leads into [Global shutter and flash](chapters/text15.tex). A short discussion of how old a focus measurement is when the shutter fires connects the two parts.

If you have notes in [v4.3.0](https://github.com/tmramalho/photons-to-pixels/releases/tag/v4.3.0), Chapters 1–11 keep their numbers. Chapter 12 became 13 and all the later numbers increased by one. The ISO chapter from [v4.2.1](https://github.com/tmramalho/photons-to-pixels/releases/tag/v4.2.1) is still Chapter 10.

## From capture to the finished picture

* [Multi-gain HDR](chapters/text16.tex) follows one packet through two and three conversion gains. [Lab 04](labs/04-multi-gain.ipynb) shows how the three signal voltages pair with the three references. [LOFIC](chapters/text17.tex) follows the electrons that would otherwise escape during exposure.
* [HDR photography](chapters/text18.tex) compares the same room captured with a simulated ordinary pixel, single-exposure overflow storage and a four-stop bracket. It follows the data through highlight recovery, tone mapping, printing and HDR display.
* [Computational photography](chapters/text26.tex) covers halos, local contrast, deghosting and comparisons between a phone image and its SDR export.
* [Lab 11](labs/11-hdr-room.ipynb) reproduces the hotel photographs and lets you change the camera model. Download the [executed labs](https://github.com/tmramalho/photons-to-pixels/releases/download/v5.0.0/Camera-Sensor-Labs.zip) to run it offline with the photograph.

## Choosing a sensor architecture

| What would you like to understand? | Where to read |
| --- | --- |
| Conventional, partially stacked or fully stacked? What shifts inside a two-layer pixel? | [Chapter 14](chapters/text14.tex) compares Nikon Z6, Z6III and Z8 scan times and Sony Xperia 1 V pixel design. |
| What does a global shutter change in a real camera? | [Chapter 15](chapters/text15.tex) uses the Sony Alpha 9 III for sports, flash and burst timing. |
| What does dual base ISO buy? | [Chapter 10](chapters/text10.tex) compares the Lumix S1H bases, conversion gain, Cine EI and RAW metadata. |
| Is a triple-gain pixel always read three times? | [Chapter 16](chapters/text16.tex) compares a two-read research chip with Sony TCG-HDR. |
| How do 50 MP and 200 MP sensors handle highlights? | [Chapter 17](chapters/text17.tex) compares LYTIA L910 and 901 by capture mode, grouping and motion. |
| Why does a short highlight exposure change a moving edge? | [Chapter 18](chapters/text18.tex) follows the times kept in an HDR image and the effect of the edit. |

## Advanced HDR research

**[Read Chapter 33 on its own](https://github.com/tmramalho/photons-to-pixels/releases/download/v5.0.0/Advanced-HDR-Research.pdf)** · *Advanced HDR research* follows one exposure through a global shutter pixel with LOFIC. It then compares Canon's timed charge storage, Sony's triple conversion gain and overflow pixel, and Sony's chip-on-wafer readout. The 24 illustrations lead into worked examples on handover noise, motion blur and conversion speed. Each linked technique in Chapter 33 leads back to the section that introduced it. The standalone chapter links to the full PDF, with raised numbers giving the printed pages for readers that open the book at the cover. The chapter cites Sakai and colleagues' 2017 technical report and three abstracts in the 2026 IEEE IEDM program.

[Executed notebooks](https://github.com/tmramalho/photons-to-pixels/releases/download/v5.0.0/Camera-Sensor-Labs.zip) · [Source with rendered figures](https://github.com/tmramalho/photons-to-pixels/releases/download/v5.0.0/Photons-to-Pixels-Source.zip) · [BibTeX](https://github.com/tmramalho/photons-to-pixels/releases/download/v5.0.0/Sensor-References.bib) · [SHA-256 checksums](https://github.com/tmramalho/photons-to-pixels/releases/download/v5.0.0/SHA256SUMS)

## Inside the book

The 33 chapters cover photon detection, camera readout, sensor architectures, optics, complete cameras and emerging detector designs. Each begins with familiar terms and an illustrated example. Eight appendices support the calculations and experiments. The guide before the references links 79 camera terms and questions to their chapters. There are 244 diagrams and photographic plates alongside 51 technical figures.

The reflowable EPUB 3 uses MathML and has its own edition identifier. The [ISO revision](https://github.com/tmramalho/photons-to-pixels/releases/tag/v4.2.0), [shutter revision](https://github.com/tmramalho/photons-to-pixels/releases/tag/v4.1.0), [earlier edition with Chapter 30 links](https://github.com/tmramalho/photons-to-pixels/releases/tag/v3.1.1), [first release of Chapter 30](https://github.com/tmramalho/photons-to-pixels/releases/tag/v3.1.0), [original third edition](https://github.com/tmramalho/photons-to-pixels/releases/tag/v3.0.0), [second edition](https://github.com/tmramalho/photons-to-pixels/releases/tag/v2.0.0) and [first edition](https://github.com/tmramalho/photons-to-pixels/releases/tag/v1.0.0) remain available for readers with notes in earlier copies.

The repository contains the [LaTeX manuscript](Photons.tex), [introductory drawings](sketches.py), [circuit diagrams](schematics.py), [autofocus illustrations](autofocus.py), [technical figures](figures.py), [thirteen Jupyter notebooks](labs/), [EPUB builder](build_epub.py) and [BibTeX bibliography](Sensor-References.bib). To keep the history small, the generated books, rendered diagrams, archives and notebook outputs are excluded.

## Where to start

| Question | Chapters | Experiment |
| --- | --- | --- |
| How does silicon count visible photons? | 1–4 | [Exposure budget](labs/01-photons.ipynb) |
| Where does read noise come from? | 5, 8–11 | [Readout](labs/02-readout.ipynb) and [photon transfer](labs/03-photon-transfer.ipynb) |
| Should I raise ISO or brighten the RAW later? | 10 | [ISO and HDR](labs/12-iso.ipynb) |
| Why did the eye come out soft? | 12 | [Autofocus](labs/13-autofocus.ipynb) |
| How can one exposure yield three gains? | 16–17 | [Overflow and multiple gain](labs/04-multi-gain.ipynb) and [HDR rendering](labs/11-hdr-room.ipynb) |
| Do more pixels still help beyond the Airy disc diameter? | 20–24 | [Diffraction](labs/06-diffraction.ipynb) and [edge MTF](labs/07-slanted-edge.ipynb) |
| What can a burst recover? | 25–28 | [Motion and merging](labs/08-burst.ipynb) |
| What if pixels report changes or individual arrivals? | 29–32 | [Events](labs/09-events.ipynb) and [counting](labs/10-counting.ipynb) |
| How does global shutter HDR keep the highlights? | 33 | [Advanced HDR research](chapters/text33.tex) |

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

The build renders the illustrations, runs pdfLaTeX three times, typesets Chapter 33 with a local bibliography, assembles the EPUB with MathML and linked citations, validates the books, executes the default lab examples and writes the release files to `dist/`. No camera files or credentials are needed. The EPUB builder uses the first page of the print PDF for the cover.

### Photograph and reproducibility

The radiance input is Greg Zaal’s CC0 panorama for Poly Haven, [interior.exr and license.txt from Blender 4.2.0](https://github.com/blender/blender/tree/v4.2.0/release/datafiles/studiolights/world). The source and lab release archives include the original EXR file. A fresh source checkout retrieves this 198 KiB asset from Blender's tagged repository during the first build and verifies its SHA-256 digest in [hdr_room.py](labs/hdr_room.py). To build offline use the source archive or copy that exact file into the labs directory before building. The exposure settings and electron counts illustrate a model sensor. No sensor identification or exposure metadata is inferred from the panorama.

## Editing

Edit the linked term guide in specifications.tex, the master file `Photons.tex`, the 33 numbered chapter files, `chapters/text1.tex` to `chapters/text33.tex`, or the eight appendix files `chapters/extras1.tex` to `chapters/extras8.tex`. For a quick print preview run `python figures.py && python autofocus.py` once, then `pdflatex Photons.tex`. Give each section a stable identifier. For example, the heading `\topic{what-ends-the-exposure}{What does the shutter have to do?}` and the link `\revisit{6}{what-ends-the-exposure}{shutter timing}` share the same key. Keep it when moving or renaming a section within its chapter. If moving across chapters, update the chapter in each reference. The EPUB builder supports the chapter macros used in this edition. When adding new macros, extend its renderer and update the validation counts as needed.

## References

The printed edition uses references.tex to keep the order of reference numbers and clickable titles stable without a bibliography processor. Sensor-References.bib is the portable BibTeX database with matching citation keys and links. Some records use the lead author and “others” or the publishing organization. Edit both if you change the source list. The database includes additional related reading. The book distinguishes product disclosures and hypothetical examples from experimental measurements.

## Numerical labs

The [lab guide](labs/README.md) explains the setup and optional rawpy import for Nikon NEF calibration pairs. The simulation examples run without external data. The optional camera-file path has not been tested with real exposures.
