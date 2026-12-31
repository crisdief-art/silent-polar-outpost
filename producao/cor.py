import cv2,numpy as np
xs=np.array([0,.10,.22,.38,.55,.75,1.0])
R=np.array([0,3,8,9,3,4,20]);G=np.array([2,13,36,64,98,128,150]);B=np.array([2,17,47,86,134,170,192])
_T=np.stack([np.interp(np.linspace(0,1,4096),xs,c) for c in (B,G,R)],1).astype(np.float32)
_rng=np.random.default_rng(1);_N=[_rng.normal(0,.7,(2000,2000,1)).astype(np.float32) for _ in range(4)]
_rng=np.random.default_rng(1);_N=[_rng.normal(0,.7,(1920,1920)).astype(np.float32) for _ in range(4)]
_l=np.linspace(0,1,4096,dtype=np.float32);_c={}
def grade(f,expo=1.,gam=1.,top=.75,sky=.3,hz=.5,chao=1.06,gg=.84,verde=1.25,k=0,aurora=0,real=0,**_):
    h,w=f.shape[:2];key=(h,w,round(hz,3),expo,gam,top,sky,chao,gg)
    if key not in _c:
        if len(_c)>2:_c.clear()
        y=np.linspace(0,1,h,dtype=np.float32)[:,None];x=np.linspace(-1,1,w,dtype=np.float32)[None]
        m=np.interp(y,[0,.32,.5,1],[top,1,1,.92]).astype(np.float32)*(1-.2*x*x)
        m=m*(1-sky*np.clip(.5+.5*x,0,1)*np.interp(y,[0,max(hz-.05,.02),hz+.05],[1,1,0]).astype(np.float32))
        t=np.interp(y,[0,max(hz-.01,.001),min(hz+.06,1),1.001],[0,0,1,1]).astype(np.float32)
        _c[key]=(m*(1-t),(m**gg)*t*chao,cv2.resize(np.clip(m,0,1)*t*verde,(w//2,h//2)),np.clip(_l**gam*expo,0,1),_l**gg)
    a,b,g,U,V=_c[key]
    L=(cv2.transform(f,np.float32([[.114,.587,.299]])) if False else cv2.cvtColor(f.astype(np.float32),cv2.COLOR_BGR2GRAY))
    i=np.minimum(L*(4095/255),4095).astype(np.int32)
    o=np.minimum(U.take(i)*a+V.take(i)*b,1)
    o=_T.take((o*4095).astype(np.int32),axis=0)
    s=cv2.resize(f,(w//2,h//2),interpolation=cv2.INTER_AREA).astype(np.float32)/255;B,G,R=cv2.split(s)
    wm=np.clip((np.minimum(G,R*1.05)-B-.02)*6,0,1)*np.clip((G*1.12-R)*12,0,1)
    if wm.mean()>.002:
        ch=(s-s.mean(2,keepdims=True))*255*(wm*g)[...,None];o=o+cv2.resize(ch,(w,h))
    if aurora:   # mantem o verde/violeta real da aurora no ceu (acima de hz); 0 = desligado, acima de 1 = aurora palida
        t=np.interp(np.linspace(0,1,h//2,dtype=np.float32),[0,max(hz-.02,.001),min(hz+.06,1),1.001],[1,1,.25,.25]).astype(np.float32)[:,None]
        mx=s.max(2);m=np.clip((mx-s.min(2))/(mx+.05)*2.2-.35,0,1)*np.clip((mx-.06)*7,0,1)*t*aurora
        m=np.minimum(cv2.resize(cv2.GaussianBlur(m,(0,0),6),(w,h)),.95)[...,None]
        o=o*(1-m)+np.minimum(f.astype(np.float32)*expo,245)*m
    if real: o=o*(1-real)+np.minimum(f.astype(np.float32)*expo,245)*real   # porto ou vila com luz forte: cor original em parte
    return o+_N[k%4][:h,:w,None]
