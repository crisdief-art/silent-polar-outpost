"""Monta videos/NN: repete o laco (loop-1.mp4, loop-2.mp4..., sem recodificar) ate a musica acabar. pre='tiktok-' monta a versao em pe."""
import glob, json, math, os, subprocess, sys

def dur(p): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], check=True, capture_output=True, text=True).stdout)

def montar(nn, saida="video.mp4", pre=""):
    v = json.load(open(f"videos/{nn}/video.json")); m = f"videos/{nn}/musica{'-tiktok' if pre else ''}.opus"
    if not os.path.exists(m): raise SystemExit(f"Falta {m}: rode python3 producao/som_tiktok.py {nn}")
    total = dur(m)
    p = sorted(glob.glob(f"videos/{nn}/{pre}loop-*.mp4")); n = math.ceil(total/sum(map(dur, p)))
    open("lista.txt", "w").write("".join(f"file '{x}'\n" for x in p)*n)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "lista.txt", "-i", m, "-map", "0:v", "-map", "1:a", "-t", f"{total:.3f}",
        "-c:v", "copy", "-af", f"afade=in:d=3,afade=out:st={total-12:.3f}:d=12", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", saida], check=True)
    f = dur(saida)
    if abs(f-total) > 2: raise SystemExit(f"Duracao errada: {f:.1f} s, esperado {total:.1f} s")
    return v, len(v["faixas"])

if __name__ == "__main__": print(montar(sys.argv[1])[1], "musicas |", dur("video.mp4"), "s")
