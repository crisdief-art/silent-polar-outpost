"""Banner do canal: quadro do clipe Pexels 34088514. Uso: python banner.py CLIPE SAIDA. O nome fica no meio da faixa visivel (y 513 a 926)."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import cv2
from grade import grade
from PIL import Image,ImageDraw,ImageFont,ImageFilter
c=cv2.VideoCapture(sys.argv[1]);c.set(0,19500);f=c.read()[1]
f=cv2.resize(grade(f,top=.72,expo=1.12,sky=.2,hz=.5),None,fx=1.35,fy=1.35,interpolation=cv2.INTER_CUBIC)[0:1440,456:3016]
im=Image.fromarray(f[...,::-1]).convert('RGBA');F='/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
def font(s,w):
    x=ImageFont.truetype(F,s);x.set_variation_by_axes([w]);return x
def line(d,t,y,ft,sp,fill):
    x=1280-(sum(ft.getlength(ch)+sp for ch in t)-sp)/2
    for ch in t:d.text((x,y),ch,font=ft,fill=fill);x+=ft.getlength(ch)+sp
lay=Image.new('RGBA',im.size);d=ImageDraw.Draw(lay)
line(d,'SILENT POLAR OUTPOST',580,font(76,500),20,(245,252,255,255));line(d,'quiet roads  ·  distant shelters  ·  music for rest',684,font(33,500),3,(235,248,252,255))
b=Image.new('RGBA',im.size,(0,20,30,255));b.putalpha(lay.split()[3].filter(ImageFilter.GaussianBlur(14)))
Image.alpha_composite(Image.alpha_composite(im,b),lay).convert('RGB').save(sys.argv[2],quality=93)
