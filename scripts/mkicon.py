# -*- coding: utf-8 -*-
"""本书图标：纸底朱双圈＋墨本字「統」＋朱印「潤澤」，按 432 基准绘 5 档 + 透明前景。"""
from PIL import Image, ImageDraw, ImageFont
import os
PAPER=(247,244,238,255); INK=(36,33,30,255); ZHU=(163,72,54,255)
F='/usr/share/fonts/truetype/ukai/ukai.ttc'
SIZES={'mipmap-mdpi':48,'mipmap-hdpi':72,'mipmap-xhdpi':96,'mipmap-xxhdpi':144,'mipmap-xxxhdpi':192}
def draw_icon(S, ch='統', fg_only=False):
    img=Image.new('RGBA',(S,S),(0,0,0,0) if fg_only else PAPER)
    d=ImageDraw.Draw(img); W=S*0.035
    if not fg_only:
        d.ellipse([W,W,S-W,S-W],outline=ZHU,width=max(1,int(S*0.018)))
        d.ellipse([W*2.1,W*2.1,S-W*2.1,S-W*2.1],outline=ZHU,width=max(1,int(S*0.012)))
    f=ImageFont.truetype(F,int(S*0.62)); bb=d.textbbox((0,0),ch,font=f)
    d.text(((S-(bb[2]-bb[0])//1)/2-bb[0], (S-(bb[3]-bb[1])/1)/2-bb[1]),ch,font=f,fill=INK)
    if not fg_only:
        sf=ImageFont.truetype(F,int(S*0.11)); d.rounded_rectangle([S*0.70,S*0.72,S*0.94,S*0.94],radius=int(S*0.02),fill=ZHU)
        d.text((S*0.72,S*0.73),'潤\n澤',font=sf,fill=PAPER)
    return img
for k,S in SIZES.items():
    out=os.path.join('dist/apk-yhj/app/src/main/res',k); os.makedirs(out,exist_ok=True)
    draw_icon(S).save(os.path.join(out,'ic_launcher.png'))
    draw_icon(S,fg_only=True).save(os.path.join(out,'ic_launcher_foreground.png'))
print('icons ok')
