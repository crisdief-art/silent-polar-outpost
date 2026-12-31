"""tiktok.txt: 'NN' (ou 'NN v2', para refazer com outro nome) monta a versao em pe e guarda em Releases > tiktok. Nao publica nada: quem publica e o Zernio."""
import os, subprocess
from montar import dur, montar
nn, *ver = open("tiktok.txt").read().split(); arq = f"silent-polar-outpost-{'-'.join([nn, *ver[:1]])}.mp4"
montar(nn, arq, "tiktok-")
gh = lambda *a, c=True: subprocess.run(["gh", *a], check=c)
if gh("release", "view", "tiktok", c=False).returncode: gh("release", "create", "tiktok", "--title", "Versoes para o TikTok", "--notes", "Arquivos do robo")
gh("release", "upload", "tiktok", arq, "--clobber")
print("PRONTO:", round(dur(arq)/60, 2), "min,", os.path.getsize(arq), "bytes", f"https://github.com/{os.environ['GITHUB_REPOSITORY']}/releases/download/tiktok/{arq}")
