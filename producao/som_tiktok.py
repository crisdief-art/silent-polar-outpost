"""Uso: python3 producao/som_tiktok.py NN. Faz videos/NN/musica-tiktok.opus a partir de musica.opus: sem grave fundo e com volume baixo e parelho (regra do dono, 30/12/2026)."""
import subprocess, sys, tempfile, os
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt
S=48000; ALVO=-23.0; d=f"videos/{sys.argv[1]}"; t=tempfile.mkdtemp(); a,b=f"{t}/a.wav",f"{t}/b.wav"
ff=lambda *x: subprocess.run(["ffmpeg","-v","error","-y",*x],check=True)
ff("-i",f"{d}/musica.opus","-ar",str(S),"-ac","2","-af","highpass=f=120:p=2,highpass=f=120:p=2,highshelf=f=2500:g=-3","-c:a","pcm_f32le",a)
x=wavfile.read(a,mmap=True)[1]; B=S*5; n=len(x)//B
r=np.array([10*np.log10((np.asarray(x[i*B:(i+1)*B])**2).mean()*2+1e-9) for i in range(n)])
g=np.clip(ALVO-r,-9,6); k=np.hanning(15)[1:-1]; k/=k.sum(); g=np.convolve(np.pad(g,6,mode="edge"),k,"valid")
c=(np.arange(n)+.5)*B; o=np.lib.format.open_memmap(f"{t}/o.npy","w+",np.float32,x.shape)
for i in range(0,len(x),B):
    j=min(i+B,len(x)); o[i:j]=x[i:j]*(10**(np.interp(np.arange(i,j),c,g)/20)).astype(np.float32)[:,None]
wavfile.write(b,S,o)
ff("-i",b,"-af","alimiter=limit=0.35:attack=20:release=300:level=false","-c:a","libopus","-b:a","192k",f"{d}/musica-tiktok.opus")
subprocess.run(["rm","-rf",t]); print("ok", os.path.getsize(f"{d}/musica-tiktok.opus"))
