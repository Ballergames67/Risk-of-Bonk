import sys
from PIL import Image, ImageFilter, ImageEnhance
from concurrent.futures import ThreadPoolExecutor
G={'b1b':(1.04,1.04,1),'b2b':(1.1,1.1,1.14),'b3c':(1.16,1.18,.95),'b4b':(1.08,1.06,1.1),'b5b':(1.08,1.06,1.16)}
def eins(n):
    k,s,h=G[n];b=Image.open(f'g_{n}_0000.png').convert('RGB');m=Image.open(f'g_{n}_m.png').convert('L').filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.8))
    for E,f in((ImageEnhance.Brightness,h),(ImageEnhance.Contrast,k),(ImageEnhance.Color,s)):b=E(b).enhance(f)
    b=b.resize((1080,1350),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.1,55,2));m=m.resize((1080,1350),Image.LANCZOS);b.save(f'h_{n}.png');c=b.copy();c.putalpha(m);c.save(f'c_{n}.png')
with ThreadPoolExecutor(4) as p:list(p.map(eins,G))
