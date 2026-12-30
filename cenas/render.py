import sys;sys.path.insert(0,'/home/claude/work')
from grade import grade
import cv2,numpy as np,subprocess
C='/home/claude/clips/'
def crop(f,cx,W,H):
    h,w=f.shape[:2];cw=min(w,int(h*W/H));x=int(min(max(w*cx-cw/2,0),w-cw));return cv2.resize(f[:,x:x+cw],(W,H),interpolation=cv2.INTER_AREA if W>H else cv2.INTER_CUBIC)
def A(W,H):
    c=cv2.VideoCapture(C+'34088514.mp4');c.set(cv2.CAP_PROP_POS_MSEC,17600)
    while True:
        ok,f=c.read()
        if not ok:return
        yield grade(crop(f,.5,W,H),top=.72,expo=1.12,sky=.35,hz=.5)
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST)
def Bc(W,H):
    c=cv2.VideoCapture(C+'28901311.mp4');n=int(c.get(7));i=0;p=pg=None
    while True:
        ok,f=c.read()
        if not ok:return
        f=crop(f,.47+.06*i/n,W,H);i+=1
        g=cv2.cvtColor(cv2.resize(f,(W//2,H//2)),6)
        if p is not None:
            up=lambda a:cv2.resize(a,(W,H))*2
            fw=up(dis.calc(pg,g,None));bw=up(dis.calc(g,pg,None))
            yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
            m1=cv2.remap(p,xx-.5*fw[...,0],yy-.5*fw[...,1],1,borderMode=1);m2=cv2.remap(f,xx-.5*bw[...,0],yy-.5*bw[...,1],1,borderMode=1)
            yield grade(cv2.addWeighted(m1,.5,m2,.5,0),top=.8,expo=1.4,sky=.35,hz=.12)
        yield grade(f,top=.8,expo=1.4,sky=.35,hz=.12)
        p,pg=f,g
def run(W,H,out):
    ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    k=30;tail=[];n=0
    for f in A(W,H):
        tail.append(f)
        if len(tail)>k: ff.stdin.write(tail.pop(0).tobytes());n+=1
    for i,f in enumerate(Bc(W,H)):
        if i<k: f=cv2.addWeighted(tail[i],1-(i+1)/k,f,(i+1)/k,0)
        ff.stdin.write(f.tobytes());n+=1
    ff.stdin.close();ff.wait();print(out,n/30)
W,H,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];run(W,H,o)
