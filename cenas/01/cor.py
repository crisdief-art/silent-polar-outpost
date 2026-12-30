import cv2,numpy as np
xs=np.array([0,.10,.22,.38,.55,.75,1.0])
R=np.array([0,3,8,9,3,4,20]);G=np.array([2,13,36,64,98,128,150]);B=np.array([2,17,47,86,134,170,192])
_T=np.stack([np.interp(np.linspace(0,1,4096),xs,c) for c in (B,G,R)],1).astype(np.float32)
_rng=np.random.default_rng(1);_N=[_rng.normal(0,.7,(2000,2000,1)).astype(np.float32) for _ in range(4)]
def grade(f,expo=1.,gam=1.,top=.75,sky=.3,hz=.5,chao=1.06,gg=.84,verde=1.25,k=0,**_):
    """expo/gam: exposicao e contraste do ceu e da montanha; hz: altura do horizonte (0 a 1); chao/gg: ganho e curva do chao"""
    f=f.astype(np.float32)/255;h,w=f.shape[:2]
    L=f@np.array([.114,.587,.299],np.float32)
    y=np.linspace(0,1,h,dtype=np.float32)[:,None];x=np.linspace(-1,1,w,dtype=np.float32)[None]
    m=np.interp(y,[0,.32,.5,1],[top,1,1,.92]).astype(np.float32)*(1-.2*x*x)
    m=m*(1-sky*np.clip(.5+.5*x,0,1)*np.interp(y,[0,max(hz-.05,.02),hz+.05],[1,1,0]).astype(np.float32))
    up=np.clip(np.power(np.clip(L,0,1),gam)*expo,0,1)*m
    gr=np.clip(chao*np.power(np.clip(L*m,0,1),gg),0,1)
    t=np.interp(y,[0,max(hz-.01,.001),min(hz+.06,1),1.001],[0,0,1,1]).astype(np.float32)
    L=np.clip(up*(1-t)+gr*t,0,1)
    o=_T[(L*4095).astype(np.int32)]
    ch=(f-f.mean(2,keepdims=True))*255;wm=np.clip((np.minimum(f[...,1],f[...,2]*1.05)-f[...,0]-.02)*6,0,1)*np.clip((f[...,1]*1.12-f[...,2])*12,0,1)
    o=o+ch*wm[...,None]*verde*t[...,None]*np.clip(m[...,None],0,1)
    return np.clip(o+_N[k%4][:h,:w],0,255).astype(np.uint8)
