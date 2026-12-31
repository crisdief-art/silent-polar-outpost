"""python3 capa.py clips/ID.mp4 SEGUNDO "TITULO CURTO" saida.jpg [expo gam hz chao [aurora]]  Capa 1280x720: quadro limpo na cor do canal, titulo grande e 'music for rest'."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import cv2,numpy as np
from cor import grade
from PIL import Image,ImageDraw,ImageFont,ImageFilter
v,t,txt,out=sys.argv[1:5];e,g,h,ch=map(float,(sys.argv[5:9]+['1.08','1.7','.49','1.2'][len(sys.argv)-5:]))
F='/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
c=cv2.VideoCapture(v);c.set(0,float(t)*1000);f=cv2.resize(c.read()[1],(1280,720),interpolation=cv2.INTER_AREA)
f=np.clip(grade(f,expo=e,gam=g,top=.95,hz=h,chao=ch,gg=.85,verde=.5,sky=.1,aurora=float(sys.argv[9]) if len(sys.argv)>9 else 0),0,255).astype(np.uint8)
im=Image.fromarray(f[...,::-1]).convert('RGBA');lay=Image.new('RGBA',im.size);d=ImageDraw.Draw(lay)
for s,y,z,w,sp in ((txt,250,96,700,10),('music for rest',372,44,500,6)):
    while True:
        ft=ImageFont.truetype(F,z);ft.set_variation_by_axes([w]);L=sum(ft.getlength(a)+sp for a in s)-sp
        if L<1120: break
        z-=4
    x=(1280-L)/2
    for a in s:d.text((x,y),a,font=ft,fill=(246,252,255,255));x+=ft.getlength(a)+sp
b=Image.new('RGBA',im.size,(0,18,28,255));b.putalpha(lay.split()[3].filter(ImageFilter.GaussianBlur(16)).point(lambda q:min(255,int(q*1.5))))
Image.alpha_composite(Image.alpha_composite(im,b),lay).convert('RGB').save(out,quality=93)
