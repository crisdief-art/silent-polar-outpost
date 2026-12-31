import numpy as np,scipy.io.wavfile as w
S=48000
# (nome, arquivo pN.wav, inicio, fim): cortar silencios do comeco e do fim
O=[('Blue Hour Breaths',1,1,290),('Nordic Glow',2,4,284),('Snowborne Hush',3,78,238),('Frozen Lake Dusk',4,2,292),('Tide of Quiet Resound',5,3,293),("Dusk's Last Road",6,2,290),('Pale Blue Ascent',7,3,288),('Warm Loop Haze',8,3,293),('Warm Hearth Solace',9,2,288),('Blue Hour Breaths (reprise)',1,1,296)]
n=int(5.9*S);t=np.linspace(0,np.pi/2,n)[:,None].astype(np.float32);tot=sum(int((b-a)*S) for _,_,a,b in O)-n*(len(O)-1)
o=np.lib.format.open_memmap('/tmp/o.npy','w+',np.int16,(tot,2));p=0;fim=None
for k,(nome,i,a,b) in enumerate(O):
    x=w.read(f'mus/p{i}.wav',mmap=True)[1][int(a*S):int(b*S)];q=max(p,0)
    s=int((p+(n/2 if k else 0))/S);print(f'{s//60:02d}:{s%60:02d} {nome}')
    o[p:p+len(x)]=x
    if fim is not None: o[p:p+n]=np.clip(fim*np.cos(t)+x[:n]*np.sin(t),-31000,31000)
    fim=np.array(x[-n:],np.float32);p+=len(x)-n
w.write('ciclo.wav',S,o);b=S*10
r=np.array([20*np.log10(np.sqrt(((o[j:j+b].astype(np.float32).mean(1)/32768)**2).mean())+1e-6) for j in range(0,tot-b,b)])
print('dur',tot/S,'min',r.min().round(1),'med',np.median(r).round(1),'max',r.max().round(1),'salto',np.abs(np.diff(r))[1:-3].max().round(1),'em',np.abs(np.diff(r))[1:-3].argmax()*10)
