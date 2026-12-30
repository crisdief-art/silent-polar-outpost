import cv2,numpy as np
# tone ramp sampled from the look: near-black -> deep petrol -> saturated cyan-blue
xs=np.array([0,.10,.22,.38,.55,.75,1.0])
R=np.array([0,3,8,9,3,4,20]);G=np.array([2,13,36,64,98,128,150]);B=np.array([2,17,47,86,134,170,192])
def grade(f,top=.60,expo=1.0,sky=0.0,hz=.5):
    f=f.astype(np.float32)/255; h,w=f.shape[:2]
    L=f@np.array([.114,.587,.299],np.float32)
    y=np.linspace(0,1,h,dtype=np.float32)[:,None]; x=np.linspace(-1,1,w,dtype=np.float32)[None]
    m=np.interp(y,[0,.32,.5,1],[top,1,1,.92]).astype(np.float32)*(1-.22*x*x)
    # diagonal storm falloff: the right side of the sky goes darker
    m=m*(1-sky*np.clip(.5+.5*x,0,1)*np.interp(y,[0,.5,.6],[1,1,0]).astype(np.float32))
    L=np.clip(L*expo*m,0,1)
    lift=np.interp(y,[0,hz,min(hz+.06,1),1],[0,0,1,1]).astype(np.float32)
    L=L*(1-lift)+lift*np.clip(1.06*np.power(L,.84),0,1)
    o=np.dstack([np.interp(L,xs,c) for c in (B,G,R)]).astype(np.float32)
    # keep a touch of moss green / yellow markers
    chroma=(f-f.mean(2,keepdims=True))*255
    warm=np.clip((np.minimum(f[...,1],f[...,2])-f[...,0])*6,0,1)[...,None]
    o+=chroma*warm*1.25*np.clip(m[...,None],0,1)
    g=np.interp(y,[0,hz,min(hz+.12,1),1],[1,1,1,1]).astype(np.float32)[...,None]
    o*=g
    o+=np.random.normal(0,1.6,(h,w,1)).astype(np.float32)
    return np.clip(o,0,255).astype(np.uint8)
