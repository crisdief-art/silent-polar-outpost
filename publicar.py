"""publicar.txt diz o que fazer:
'NN AAAA-MM-DDTHH:MM' = monta videos/NN, envia e agenda a estreia (hora de Brasilia)
'NN privado'    = monta videos/NN e envia como PRIVADO (so o dono ve)
'NN publico ID' = torna publico um video deste canal ja enviado
'NN publico-quando-pronto ID' = espera o YouTube terminar de processar (ate 5 h) e torna publico
'ver ID'        = mostra a situacao do video
TRAVA: para tudo se a chave abrir outro canal."""
import os, time
from canal import certo

def entrar():
    from google.oauth2.credentials import Credentials
    from googleapiclient.discovery import build
    e = {k: os.environ[k].strip() for k in ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN")}
    yt = build("youtube", "v3", credentials=Credentials(None, refresh_token=e["YT_REFRESH_TOKEN"], client_id=e["YT_CLIENT_ID"], client_secret=e["YT_CLIENT_SECRET"], token_uri="https://oauth2.googleapis.com/token"))
    c = yt.channels().list(part="snippet,status", mine=True).execute().get("items", [])
    if not c or not certo(c[0]): raise SystemExit("A chave nao abre o Silent Polar Outpost. Nada foi feito.")
    return yt, c[0]

def ver(yt, canal, vid):
    i = yt.videos().list(part="snippet,status,contentDetails,processingDetails", id=vid).execute().get("items", [])
    if not i or i[0]["snippet"]["channelId"] != canal["id"]: raise SystemExit("Video nao encontrado neste canal.")
    v = i[0]; print("VIDEO", vid, "|", v["status"]["privacyStatus"], v["status"]["uploadStatus"], "|", v["contentDetails"].get("duration"), "|", v.get("processingDetails", {}).get("processingStatus"), "|", v["snippet"]["title"]); return v

PLAYLISTS = {"The Road": "Slow journeys along empty northern roads, with calm ambient music for sleep, focus and quiet nights.",
 "The Outpost": "Small shelters far away in the cold, with calm ambient music for sleep, focus and quiet nights.",
 "Northern Lights": "Slow aurora over quiet winter landscapes, with calm ambient music for sleep, focus and quiet nights."}

def playlist(yt, vid, nome="The Road"):
    p = next((x["id"] for x in yt.playlists().list(part="snippet", mine=True, maxResults=50).execute().get("items", []) if x["snippet"]["title"] == nome), None)
    if not p:
        p = yt.playlists().insert(part="snippet,status", body={"snippet": {"title": nome, "description": PLAYLISTS[nome], "defaultLanguage": "en"}, "status": {"privacyStatus": "public"}}).execute()["id"]; time.sleep(5)
    if not yt.playlistItems().list(part="id", playlistId=p, videoId=vid).execute().get("items"):
        yt.playlistItems().insert(part="snippet", body={"snippet": {"playlistId": p, "resourceId": {"kind": "youtube#video", "videoId": vid}}}).execute(num_retries=3)
    print("Playlist ok:", nome)

def nome_playlist(nn): return __import__("json").load(open(f"videos/{nn}/video.json"))["playlist"]

def main():
    o = open("publicar.txt").read().split(); yt, canal = entrar()
    if o[0] == "ver": ver(yt, canal, o[1]); return
    nn, modo = o[:2]
    if modo == "publico-quando-pronto":
        for _ in range(100):
            p = ver(yt, canal, o[2]).get("processingDetails", {}).get("processingStatus")
            if p in ("failed", "terminated"): raise SystemExit("O YouTube nao conseguiu processar o video. Nada foi publicado.")
            if p == "succeeded": break
            time.sleep(180)
            if _ % 12 == 11: yt, canal = entrar()   # renova a conexao
        else: raise SystemExit("Ainda processando depois de 5 horas. Nada foi publicado.")
        modo = "publico"
    if modo == "publico":
        v = ver(yt, canal, o[2]); s = {k: v["status"][k] for k in ("license", "embeddable", "publicStatsViewable", "containsSyntheticMedia") if k in v["status"]}
        s.update(privacyStatus="public", selfDeclaredMadeForKids=False)
        yt.videos().update(part="status", body={"id": o[2], "status": s}).execute(); ver(yt, canal, o[2])
        try: playlist(yt, o[2], nome_playlist(nn))
        except Exception as x: print("Playlist:", x)
        return
    import datetime as dt, json
    estreia = None
    if modo != "privado":
        try: estreia = dt.datetime.fromisoformat(modo).replace(tzinfo=dt.timezone(dt.timedelta(hours=-3)))
        except ValueError: raise SystemExit("Ordem desconhecida. Nada foi feito.")
        if estreia < dt.datetime.now(dt.timezone.utc)+dt.timedelta(minutes=90): raise SystemExit("Horario de estreia ja passou ou esta perto demais. Nada foi feito.")
    if json.load(open(f"videos/{nn}/video.json")).get("id"): raise SystemExit("Este video ja foi enviado (tem id). Nada foi feito.")
    if canal["status"].get("longUploadsStatus") != "allowed": raise SystemExit("Canal sem permissao para videos longos.")
    from googleapiclient.http import MediaFileUpload as M
    from montar import montar
    v, n = montar(nn); print("Montado:", n, "musicas,", round(os.path.getsize("video.mp4")/1e9, 2), "GB", flush=True)
    q = yt.videos().insert(part="snippet,status", body={"snippet": {"title": v["titulo"], "description": __import__("inscricao").com_link(v["descricao"]), "tags": v["tags"], "categoryId": "10", "defaultLanguage": "en"},
        "status": {"privacyStatus": "private", "selfDeclaredMadeForKids": False, "containsSyntheticMedia": True, **({"publishAt": estreia.isoformat()} if estreia else {})}}, media_body=M("video.mp4", mimetype="video/mp4", chunksize=64 << 20, resumable=True))
    r = None
    while r is None: _, r = q.next_chunk(num_retries=8)
    print("ENVIADO:", r["id"], flush=True)
    for t in range(5):
        try: yt.thumbnails().set(videoId=r["id"], media_body=M(f"videos/{nn}/capa.jpg", mimetype="image/jpeg")).execute(); print("Capa ok"); break
        except Exception as x: print("Capa:", x); time.sleep(20*(t+1))
    v2 = ver(yt, canal, r["id"]); print("ESTREIA:", v2["status"].get("publishAt", "sem agendamento"))
    if estreia:
        try: playlist(yt, r["id"], nome_playlist(nn))
        except Exception as x: print("Playlist:", x)

if __name__ == "__main__": main()
