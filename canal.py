"""Configura o canal Silent Polar Outpost. canal.txt diz o que fazer:
'conferir'   = so olha: canal, telefone, permissoes, banner e bio. Nao altera nada.
'configurar' = poe o banner (banner.jpg), a bio (bio-youtube.txt) e as palavras-chave.
TRAVA: para tudo se a chave abrir outro canal."""
import json, os, urllib.error, urllib.parse, urllib.request
CANAL = "silentpolaroutpost"
PRECISA = {"youtube", "youtube.upload", "youtube.force-ssl", "yt-analytics.readonly"}
CHAVES = '"sleep music" "ambient music" "iceland" "calm music" "relaxing music" "night road" "focus music"'

def limpo(x): return (x or "").lower().replace(" ", "").lstrip("@")

def certo(c): return CANAL in (limpo(c["snippet"]["title"]), limpo(c["snippet"].get("customUrl")))

def novo_branding(atual, bio, banner_url):
    """Mantem o que ja existe no canal e troca so bio, palavras-chave e banner."""
    canal = dict(atual.get("channel", {})); canal.update(description=bio, keywords=CHAVES)
    return {"channel": canal, "image": {"bannerExternalUrl": banner_url}}

def main():
    e = {k: os.environ.get(k, "").strip() for k in ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN")}
    falta = [k for k, v in e.items() if not v]
    if falta: print("Chaves que ainda faltam:", ", ".join(falta), "| Nada a fazer."); return
    d = urllib.parse.urlencode({"client_id": e["YT_CLIENT_ID"], "client_secret": e["YT_CLIENT_SECRET"], "refresh_token": e["YT_REFRESH_TOKEN"], "grant_type": "refresh_token"}).encode()
    try: r = json.load(urllib.request.urlopen("https://oauth2.googleapis.com/token", d))
    except urllib.error.HTTPError as x: raise SystemExit(f"O Google recusou as chaves: {json.load(x).get('error')}")
    faltam = PRECISA - {s.rsplit("/", 1)[-1] for s in r.get("scope", "").split()}
    print("Permissoes:", "todas" if not faltam else "FALTA " + ", ".join(sorted(faltam)))
    from google.oauth2.credentials import Credentials
    from googleapiclient.discovery import build
    from googleapiclient.http import MediaFileUpload
    yt = build("youtube", "v3", credentials=Credentials(r["access_token"]))
    c = yt.channels().list(part="snippet,brandingSettings,status", mine=True).execute().get("items", [])
    if not c or not certo(c[0]): raise SystemExit(f"A chave abre '{c[0]['snippet']['title'] if c else 'nenhum canal'}', nao o canal certo. Nada foi alterado.")
    c = c[0]; print("Canal OK:", c["snippet"]["title"], c["snippet"].get("customUrl"), "| videos longos:", c["status"].get("longUploadsStatus"))
    bio = open("bio-youtube.txt", encoding="utf-8").read().strip()
    if open("canal.txt").read().split()[0] == "configurar":
        url = yt.channelBanners().insert(media_body=MediaFileUpload("banner.jpg", mimetype="image/jpeg")).execute()["url"]
        yt.channels().update(part="brandingSettings", body={"id": c["id"], "brandingSettings": novo_branding(c["brandingSettings"], bio, url)}).execute()
        c = yt.channels().list(part="brandingSettings", mine=True).execute()["items"][0]
    b = c["brandingSettings"]
    print("Banner:", "sim" if b.get("image", {}).get("bannerExternalUrl") else "nao", "| bio igual ao arquivo:", b["channel"].get("description", "").split() == bio.split())

if __name__ == "__main__": main()
