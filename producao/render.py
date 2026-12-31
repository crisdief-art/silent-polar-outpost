"""Uso, dentro de uma pasta de trabalho com cenas.py e clips/ID.mp4: python3 producao/render.py 1920 1080 h.mp4  e  1080 1920 v.mp4 (cada um uns 13 min; rodar os dois juntos em segundo plano)."""
import sys,subprocess,cv2,numpy as np
sys.path[:0]=[__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'.']
from cor import grade
from cenas import C
W,H,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];K=45;cv2.setNumThreads(1)
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST)
YY,XX=np.mgrid[0:H,0:W].astype(np.float32);sw,sh=W//4,H//4
def cena(i,s,d,cx,p,passo):
    c=cv2.VideoCapture(f'clips/{i}.mp4');fps=c.get(5);c.set(1,round(s*fps));n=int(d*fps);a=ga=None;k=0
    for j in range(n):
        ok,f=c.read()
        if not ok:break
        u=j/n;h,w=f.shape[:2];q=dict(p);z=q['hz'];q['hz']=z[0]+(z[1]-z[0])*u if isinstance(z,tuple) else z
        cw=h*W/H;x=min(max((cx[0]+(cx[1]-cx[0])*u)*w-cw/2,0),w-cw)
        f=cv2.warpAffine(f,np.float32([[W/cw,0,-x*W/cw],[0,H/h,0]]),(W,H),flags=cv2.INTER_AREA if W>H else cv2.INTER_CUBIC)
        g=cv2.cvtColor(cv2.resize(f,(sw,sh),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY) if passo==2 else None
        f=np.clip(grade(f,k=k,**q),0,255).astype(np.uint8);k+=1
        if passo==2 and a is not None:
            F=[cv2.resize(t,(W,H))*2 for t in (dis.calc(ga,g,None),dis.calc(g,ga,None))]
            m=[cv2.remap(im,XX-t[...,0],YY-t[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE) for im,t in zip((a,f),F)]
            yield cv2.addWeighted(m[0],.5,m[1],.5,0)
        a,ga=f,g
        yield f
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','superfast','-crf','16','-vf','scale=out_color_matrix=bt709:out_range=tv','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',out],stdin=subprocess.PIPE)
tot=0;tail=[];ini=[]
def sai(f):
    global tot;ff.stdin.write(f.tobytes());tot+=1
for n,cc in enumerate(C):
    for t,f in enumerate(cena(*cc)):
        if t<K:
            if n==0: ini.append(f);continue
            b=(t+1)/(K+1);sai(cv2.addWeighted(tail[t],1-b,f,b,0))
            if t==K-1: tail=[]
        else:
            if t==K: tail=[]
            tail.append(f)
            if len(tail)>K: sai(tail.pop(0))
    print(n,cc[0],round(tot/30,1),flush=True)
for t in range(K): b=(t+1)/(K+1);sai(cv2.addWeighted(tail[t],1-b,ini[t],b,0))
ff.stdin.close();ff.wait();print('FIM',tot/30,flush=True)
