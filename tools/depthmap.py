#!/usr/bin/env python3
"""Depth maps for 2.5D parallax shots: Depth Anything V2 Small (Apache-2.0) via transformers, CPU.
Usage: python3 tools/depthmap.py IN_DIR OUT_DIR  -> OUT_DIR/<name>.png (16-bit-ish 8-bit grey, near = white), smoothed edges.
"""
import os, sys, numpy as np
from PIL import Image, ImageFilter
from transformers import pipeline
src, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
pipe = pipeline('depth-estimation', model='depth-anything/Depth-Anything-V2-Small-hf', device='cpu')
for f in sorted(os.listdir(src)):
    if not f.lower().endswith(('.jpg', '.jpeg', '.png')): continue
    name = os.path.splitext(f)[0]; dst = os.path.join(out, name + '.png')
    if os.path.exists(dst): continue
    im = Image.open(os.path.join(src, f)).convert('RGB')
    d = np.asarray(pipe(im)['predicted_depth'].squeeze(), np.float32)
    d = (d - np.percentile(d, 1)) / max(1e-6, np.percentile(d, 99) - np.percentile(d, 1)); d = np.clip(d, 0, 1)
    g = Image.fromarray((d * 255).astype(np.uint8)).resize(im.size, Image.BICUBIC).filter(ImageFilter.GaussianBlur(max(2, im.size[0] // 400)))
    g.save(dst); print(name, im.size, flush=True)
