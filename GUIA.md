# Guia do Silent Polar Outpost

Canal: @silentpolaroutpost (YouTube e TikTok). Tudo que e publicado e em ingles.

## Regras do dono (King Bale, 30/12/2026)
- Dois temas: estradas (The Road) e postos isolados (The Outpost), cada um com a sua playlist. Videos de 45 minutos no YouTube (deitado) e no TikTok (em pe).
- Estilo: azul-petroleo saturado, montanha escura, camera lenta. Chao e estrada visiveis: ele pediu para clarear o chao.
- So filmagem com licenca livre (Pexels). Nunca usar videos ou fotos do perfil do Instagram que serviu de referencia de cor.
- Musica no ElevenMusic. Nunca Suno.
- Nunca escrever nos textos que foi feito com IA, nem afirmar o contrario.
- Diferente do Ambient Alone: aqui e calmo, sem historia na tela.
- SOM DO TIKTOK (regra dele, 30/12/2026): no TikTok o som do video 01 estourou em dois celulares, embora o arquivo enviado estivesse limpo (a mesma musica fora do TikTok nao estoura). No TikTok usar SEMPRE musica-tiktok.opus (producao/som_tiktok.py: sem grave abaixo de 120 Hz, volume baixo e parelho, pico ate -9 dB). fechar.sh ja faz e montar.py para se faltar. No YouTube o som normal esta perfeito: nao mexer.
- ATENCAO: em 30/12/2026, 21:52, o dono disse que a v2 no TikTok (ja com esse som) ficou com o mesmo problema. Causa ainda NAO achada; o arquivo enviado esta limpo e no mesmo formato do overthinking-drive-01. Antes de agendar video no TikTok, conferir se ha nota nova aqui; se nao houver, publicar so no YouTube e perguntar a ele sobre o TikTok.
- Ritmo (aprovado por ele em 30/12/2026): 2 videos por semana as 20:00 de Brasilia, no YouTube e no TikTok, sozinho. SEGUNDA = The Outpost, QUINTA = The Road. Ele recebe capa e previa na vespera e pode cancelar ate as 20h do dia.
- Video 02 (The Outpost): segunda, 04/01/2027. Video 03 (The Road): quinta, 07/01/2027.

## Como fazer
- cenas/01: video 01, The Road North (12 cenas do Pexels, cor, camera lenta 2x, 9 faixas do ElevenMusic). NO AR desde 30/12/2026 no YouTube (RCvzIXLGpZU) e no TikTok (Zernio silent-polar-outpost-01-v2, som consertado; o silent-polar-outpost-01 estourava e o dono mandou excluir). Publicado como teste a pedido do dono. Nao publicar de novo.
- canal.txt: conferir ou configurar (banner e bio).
- videos/NN: loop-1.mp4 e loop-2.mp4 (deitado), tiktok-loop-1 e -2 (em pe), musica.opus (45 min, define a duracao), capa.jpg, video.json (com "playlist": The Road ou The Outpost). montar.py repete o laco ate a musica acabar.
- publicar.txt: `NN AAAA-MM-DDTHH:MM`, push, ler ENVIADO e ESTREIA no log e gravar o "id". tiktok.txt: `NN` (para refazer: `NN v2`, o Zernio recusa arquivo e texto repetidos), push, esperar PRONTO e agendar no Zernio (accountId 6b3589f578f11c857468b721, externalId silent-polar-outpost-NN, mesmas platformOptions do post overthinking-drive-02).
- Conferir sempre: placa de carro legivel, saltos na emenda, chao claro.

## Producao, passo a passo
1. Pasta de trabalho fora do repositorio, com clips/ (ID.mp4) e cenas.py (modelo: cenas/01/cenas.py). 10 a 12 cenas que somem uns 4 minutos ja em camera lenta (passo 2 = dobra os quadros; clipe de 60 qps usa passo 1).
2. Olhar quadros do inicio, meio e fim de CADA clipe. Recusar: corte no meio do trecho, placa de carro legivel, gente em destaque, marca, texto, cidade, imagem tremida.
3. Cor: testar dois quadros de cada cena (deitado e em pe) com producao/cor.py, comparando com a capa do video 01. Ceu azul-petroleo, montanha escura, chao visivel. expo/gam = ceu e montanha; hz = altura do horizonte; chao/gg = chao. Neve: chao perto de .65 e gg 1.25. Nunca inventar luz que nao existe.
4. producao/render.py nos dois formatos, juntos, em segundo plano (13 a 20 min). Depois, folha de 20 quadros de h.mp4 e v.mp4.
5. Musica: 9 faixas de 5 min no ElevenMusic (create_songs, 1 variacao, instrumental, duration_ms 300000, 1 credito cada). Ambient nordico muito lento: pads quentes, guitarra com arco, cello, piano abafado, drones; sem bateria, sinos, plucks nem voz; tons diferentes. The Outpost: mais quente, de abrigo. The Road: mais aberta. Baixar com get_download_links (vence em 15 min). Medir o volume a cada 10 s e cortar trechos quase mudos. Tratar cada wav:
   highpass=f=28,lowpass=f=9500,acompressor=threshold=0.12:ratio=2.2:attack=200:release=1500,dynaudnorm=f=1000:g=31:m=6:p=0.6,loudnorm=I=-18:TP=-2:LRA=9
   salvar como mus/pN.wav (48 kHz, pcm_s16le), ajustar a lista em producao/musicas.py e rodar: sai ciclo.wav com 45:00 (completar com a 1a faixa como reprise).
6. producao/capa.py: titulo curto em ingles, maiusculas, no quadro mais bonito. producao/fechar.sh: comprime e poe em videos/NN. video.json no modelo do 01.
7. python3 montar.py NN, conferir 2700 s e a emenda, apagar video.mp4.
8. publicar.txt com data, tiktok.txt, Zernio. Cada video ocupa uns 340 MB: depois de 14 dias no ar, pode tirar os mp4 e o opus dele da pasta (nunca apagar do YouTube nem do TikTok).

## Filmagens
Usadas no 01: 34088514, 36374734, 28901311, 34476883, 27612713, 29584392, 29112153, 29203999, 37704606, 29204052, 34476881. Reaproveitar so depois de 4 videos.
Para The Outpost (conferir antes), em https://videos.pexels.com/video-files/....mp4: farol na Islandia 29499273/12698352_1920_1080_60fps, 33149819/14127795_1920_1080_30fps, 33149818/14127783_1920_1080_30fps, 10371541/10371541-hd_1920_1080_30fps; cabana na neve 36123359/15318938_1920_1080_30fps, 34941908/14801312_1920_1080_60fps, 28963349/12529755_1920_1080_24fps, 11272968/11272968-hd_1920_1080_50fps.
Achar mais: vidiq_find_broll (1 credito por busca, no maximo 5 por video).
