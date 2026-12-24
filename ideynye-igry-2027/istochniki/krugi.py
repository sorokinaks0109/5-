# -*- coding: utf-8 -*-
"""Эмблема и круглый портрет Эврики из образца."""
from PIL import Image,ImageDraw
import os
H=os.path.dirname(os.path.abspath(__file__));e=Image.open(H+'/obrazec/evrika.jpg').convert('RGB')
def circ(cx,cy,r,o,sz):
    c=e.crop((cx-r,cy-r,cx+r,cy+r)).resize((sz*2,sz*2),Image.LANCZOS);m=Image.new('L',c.size,0);ImageDraw.Draw(m).ellipse((2,2,sz*2-3,sz*2-3),fill=255);c.putalpha(m);c.resize((sz,sz),Image.LANCZOS).save(H+'/img/'+o)
circ(430,618,392,'emblema.png',900);circ(429,627,276,'evrika.png',560)
