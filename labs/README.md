# From Photons to Pixels • Numerical labs

Open any notebook in JupyterLab. Each starts with its own imports and random seed. Source notebooks have cleared outputs. The release ZIP includes the plots from the default run. Run cells in sequence from the top. Simulations and examples are illustrative unless a paper is named. Parameter changes can intentionally invalidate a default numerical assertion.

Install the core packages in a fresh Python 3.12 environment with `python -m pip install -r requirements.txt`. Launch with `jupyter lab`. The notebooks use the inline Matplotlib backend.

| Notebook | What to measure |
| --- | --- |
| 01 | Spectral photon budget and Poisson thinning |
| 02 | Four-transistor readout, reset correlation and ADC thresholds |
| 03 | Gain and read noise from flat pairs, with an optional local Nikon NEF reader |
| 04 | Charge conservation, correlated measurements and triple-gain SNR |
| 05 | Scan skew, motion blur, pulse phase and bandwidth |
| 06 | Diffraction, sampling and lens blur, including all 42 grid and aperture pairs |
| 07 | Edge MTF and a check of noise spectrum normalization |
| 08 | Exposure allocation, motion rejection and subpixel phase |
| 09 | Event integration with and without a brightness anchor |
| 10 | Counting errors, dead time and first-arrival bias |

Lab 03 runs without external images. Its optional local path requires `python -m pip install rawpy` and your own matched lossless Bayer captures. Use the filenames specified in the notebook. That optional path was not tested with a physical camera. Do not compare a processed JPEG with the simulated RAW statistics.

The code cells were checked in separate Python namespaces with inline plots captured off-screen. The tests cover the default numerical paths. The plots in Lab 06 use a fixed patch in the image plane. Matching a field of view across formats requires the coordinate change in Appendix G.

