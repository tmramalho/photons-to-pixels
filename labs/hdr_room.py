"""Reproducible camera model for the photographic plates in Chapter 15.
The radiance data are Greg Zaal's interior.exr, CC0 (Poly Haven via Blender).
Use relative linear signals. No exposure metadata or camera performance is inferred.
"""
from pathlib import Path
from hashlib import sha256
from urllib.request import urlopen
import numpy as np
import OpenEXR

URL = 'https://raw.githubusercontent.com/blender/blender/v4.2.0/release/datafiles/studiolights/world/interior.exr'
SHA256 = '4f6810b182ade346eac6964bf02405adf430c321b8853a644316af4e05d0fdb5'
SOURCE = Path(__file__).resolve().parent / 'interior.exr'

def scene():
    if not SOURCE.exists():
        with urlopen(URL, timeout=60) as response:
            data = response.read()
        if sha256(data).hexdigest() != SHA256:
            raise ValueError('Unexpected contents for interior.exr')
        SOURCE.write_bytes(data)
    if sha256(SOURCE.read_bytes()).hexdigest() != SHA256:
        raise ValueError('The radiance input must match the published edition.')
    with OpenEXR.File(str(SOURCE)) as f:
        rgb = f.channels()['RGB'].pixels[162:400,350:820].astype('float64')
    return np.maximum(rgb, 0)

def simulate(rgb, stops=4, seed=309, read=3., wide_noise=53.):
    """A camera with three independent channels at each sample, no color mosaic.
    The two long measurements share photons. The short bracket is independent.
    Switch to the combined low-gain signal before high-gain saturation.
    """
    rng=np.random.default_rng(seed)
    q=7000.
    total=130000.
    exposure_ratio=2.**stops
    packet=rng.poisson(q*rgb)
    high=np.minimum(packet,q)+rng.normal(0,read,rgb.shape)
    wide=np.minimum(packet,total)+rng.normal(0,wide_noise,rgb.shape)
    short=np.minimum(rng.poisson(q*rgb/exposure_ratio),q)+rng.normal(0,read,rgb.shape)
    use_high=high<6200
    extended=np.where(use_high,high,wide)
    bracket=np.where(use_high,high,short*exposure_ratio)
    return dict(long=high/q,short=short/q,extended=extended/q,bracket=bracket/q)

def tone(x):
    """A per-channel version of the simple photographic compression curve."""
    u=np.maximum(x,0)
    return u/(1+u)

def display(x):
    """sRGB transfer function after limiting to a conventional display range."""
    u=np.clip(x,0,1)
    return np.where(u<=.0031308,12.92*u,1.055*u**(1/2.4)-.055)
