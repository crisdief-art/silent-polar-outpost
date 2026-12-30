# Guia do Silent Polar Outpost

Canal: @silentpolaroutpost (YouTube e TikTok). Tudo que e publicado e em ingles.

## Regras do dono (King Bale, 30/12/2026)
- Dois temas: estradas (The Road) e postos isolados (The Outpost), cada um com a sua playlist. Videos de 45 minutos no YouTube (deitado) e no TikTok (em pe).
- Estilo: azul-petroleo saturado, montanha escura, camera lenta. Chao e estrada visiveis: ele pediu para clarear o chao.
- So filmagem com licenca livre (Pexels). Nunca usar videos ou fotos do perfil do Instagram que serviu de referencia de cor.
- Musica no ElevenMusic. Nunca Suno.
- Nunca escrever nos textos que foi feito com IA, nem afirmar o contrario.
- Diferente do Ambient Alone: aqui e calmo, sem historia na tela.
- Ele ve e aprova o video antes de publicar.

## Como fazer
- cenas/01: video 01 (12 cenas do Pexels, cor, camera lenta 2x, 9 faixas do ElevenMusic, 45 min). Rodar com AMOSTRA=1 faz so um exemplo de 39 s. Exemplo aprovado por ele em 30/12/2026; video inteiro montado e previa enviada. NAO publicar antes do ok dele com a data.
- canal.txt: conferir ou configurar (banner e bio).
- videos/NN: loop-1.mp4 e loop-2.mp4 (deitado), tiktok-loop-1 e -2 (em pe), musica.opus (45 min, define a duracao), capa.jpg, video.json (com "playlist": The Road ou The Outpost). montar.py repete o laco ate a musica acabar.
- publicar.txt: `NN AAAA-MM-DDTHH:MM`, push, ler ENVIADO e ESTREIA no log e gravar o "id". tiktok.txt: `NN`, push, esperar PRONTO e agendar no Zernio (accountId 6b3589f578f11c857468b721, externalId silent-polar-outpost-NN, mesmas platformOptions do post overthinking-drive-02).
- Conferir sempre: placa de carro legivel, saltos na emenda, chao claro.
