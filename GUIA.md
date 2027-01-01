# Guia do Silent Polar Outpost

Canal: @silentpolaroutpost (YouTube e TikTok). Tudo que e publicado e em ingles.

## Regras do dono (King Bale, 30/12/2026)
- Tres temas: estradas (The Road), postos isolados (The Outpost) e aurora boreal (Northern Lights, pedido dele em 31/12/2026), cada um com a sua playlist. Videos de 45 minutos no YouTube (deitado) e no TikTok (em pe).
- Estilo: azul-petroleo saturado, montanha escura, camera lenta. Chao e estrada visiveis: ele pediu para clarear o chao.
- NUNCA ESCURECER O CHAO (reforcado por ele em 31/12/2026, vale para os tres temas e para a capa). Conferir em todas as cenas, nos dois formatos: neve, estrada e agua com brilho medio (cinza, abaixo de hz) de 40 ou mais; se ficar abaixo, subir chao (1.7 a 1.9) e baixar gg (.68 a .72) e olhar se nao apareceu faixa no horizonte. Cena em que o chao e so silhueta preta: no maximo 1 ou 2 por video, nunca na abertura nem na capa.
- So filmagem com licenca livre (Pexels). Nunca usar videos ou fotos do perfil do Instagram que serviu de referencia de cor.
- Musica no ElevenMusic. Nunca Suno.
- Nunca escrever nos textos que foi feito com IA, nem afirmar o contrario.
- Diferente do Ambient Alone: aqui e calmo, sem historia na tela.
- SOM DO TIKTOK: em 30/12/2026 o video 01 estourou no TikTok em dois celulares (o arquivo enviado e limpo, YouTube perfeito). Tirar o grave NAO resolveu. No teste curto dele no TikTok: musica original limpa, original em mono limpa, vento por baixo "horrivel" (nunca usar). montar.py agora grava a versao em pe inteira de novo, com a musica original em mono.
- DECISAO DO DONO (30/12/2026, 23:05): a v3 longa no TikTok ainda tem um pouco do problema, mas "melhorou muito" e fica como esta. Os proximos videos saem de 45 min no YouTube E no TikTok, com o montar.py atual (versao em pe gravada inteira, musica original em mono). Nao trocar por video curto (ele recusou), nao tirar grave, nao por vento. A gravacao no robo leva uns 20 min.
- Ritmo (2 por semana desde 30/12/2026; em 31/12/2026 ele pediu a aurora como TERCEIRO video): 3 videos por semana as 20:00 de Brasilia, no YouTube e no TikTok, sozinho. SEGUNDA = The Outpost, QUINTA = The Road, SABADO = Northern Lights. Ele recebe capa e previa na vespera e pode cancelar ate as 20h do dia.
- Video 02 (Northern Lights, "Northern Lights Over a Quiet Harbor"): sabado, 02/01/2027, produzido em 01/01/2027 (cenas/02) e AGENDADO nos dois lugares (YouTube rXocvj1YPF0; Zernio silent-polar-outpost-02). Video 03 (The Outpost): segunda, 04/01/2027. Video 04 (The Road): quinta, 07/01/2027.

## Como fazer
- cenas/01: video 01, The Road North (12 cenas do Pexels, cor, camera lenta 2x, 9 faixas do ElevenMusic). NO AR desde 30/12/2026 no YouTube (RCvzIXLGpZU) e no TikTok (Zernio silent-polar-outpost-01-v3, e a que fica; as versoes 01 e v2 o dono ja excluiu). Publicado como teste a pedido do dono. Nao publicar de novo.
- canal.txt: conferir ou configurar (banner e bio).
- videos/NN: loop-1.mp4 e loop-2.mp4 (deitado), tiktok-loop-1 e -2 (em pe), musica.opus (45 min, define a duracao), capa.jpg, video.json (com "playlist": The Road, The Outpost ou Northern Lights). montar.py repete o laco ate a musica acabar.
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

## Northern Lights (aurora boreal)
- LUGAR (decisao final do dono, 31/12/2026): locais normais PODEM aparecer nos videos de aurora (porto, vila, casas, barcos), porque so com lugares desertos faltariam imagens. Ele chegou a pedir so lugares isolados no mesmo dia e voltou atras. Continua valendo: sem gente em destaque, marca ou placa legivel. The Outpost e The Road seguem como sempre, em lugares isolados.
- Usadas no 02 (sabado 02/01/2027): 5700949 (abertura), 11860943 (capa e 2 cenas), 31401354, 28492331 (2 cenas), 5700806, 28889010, 35092214 e, como noite de neve sem aurora, 36600567 e 36600570 (Carl-Emil Jorgensen). Parametros prontos em cenas/02/cenas.py. Para o proximo, abertura e capa novas; ainda nao usados: 5701103 e 5600929 (mesmos lugares do 5700949 e do 5700806).
- Aprendido no 02: conferir piscadas quadro a quadro ANTES do render. 28492331: pulo no quadro 354 (usar 2.3 a 11 s e 12 a 14.7 s) e borda preta (crop=1904:1071:8:4). 35092214: farol de carro nos quadros 162, 202 e 203 (tirar com select antes do minterpolate). real=.45 com aurora=2 evita manchas azuis no 28492331. Segundo recorte bom do 11860943: crop=1440:810:480:270, hz=.775. Interpolar leva uns 2 min por clipe; render dos dois formatos, 19 min; fechar.sh, 8 min (rodar em segundo plano).
- Buscas de 01/01/2027 (2): "northern lights dancing over snowy forest winter night" e "aurora polaris Tromso fjord sky": nenhuma aurora nova. Serve de dia, para outros temas: 31040087/13266588_1920_1080_30fps (fiorde e montanha nevada, Efrem Efre).
- So aurora de verdade, filmada. Nunca pintar, gerar ou reforcar aurora em ceu que nao tem. Aurora sobre neve, cabana, montanha, lago ou estrada; ceu puro so em poucas cenas.
- Cor: o grade() normal apaga o verde. Usar aurora=.9 nos parametros da cena (producao/cor.py) e aurora como ultimo numero do capa.py. O verde e o violeta ficam reais e o resto segue azul-petroleo. hz = horizonte de verdade (quase sempre .75 a .9): se ficar mais alto, aparece uma faixa clara no ceu. Chao visivel, como sempre.
- Porto ou vila com luz forte: juntar real=.35 a .7, senao as luzes viram manchas azuis. Aurora palida: aurora=1.9.
- Modelo pronto: cenas/aurora/cenas.py. O dono viu a previa em 31/12/2026 e aprovou velocidade e cores ("ficou otimo"); o chao do modelo ja foi clareado depois disso.
- Movimento: quase todos os clipes sao timelapse. Desacelerar SEMPRE: antes do render, ffmpeg -vf "minterpolate=fps=50:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1" (dobro dos quadros; 60 para clipe de 15 qps), e passo 2 no render. Recusar estrelas em rastro, corte e tremor.
- Quantidade: pelo menos 6 clipes diferentes com aurora; completar as 10 a 12 cenas com noite de inverno real (neve, cabana acesa, montanha). Aurora livre e rara no Pexels: do segundo video em diante pode reaproveitar clipes ja usados, com outro trecho, outro recorte e outra ordem, desde que a cena de abertura e a capa sejam novas em relacao aos 3 ultimos videos de aurora e entre pelo menos 1 clipe novo sempre que houver. Se nem assim chegar a 6 diferentes, nao publicar nesse sabado e avisar o dono. Buscas ja feitas: aurora borealis over lonely cabin wilderness; northern lights forest trees night sky timelapse; polar lights frozen lake mountains Lofoten; aurora borealis; northern lights Iceland; aurora borealis snowy mountains; green aurora sky lake Norway timelapse; northern lights over cabin or road at night. Variar as palavras.
- Textos: nao dizer que e Islandia se a pagina do clipe nao disser. Titulo com "Northern Lights" ou "Aurora". Musica: mais aberta e luminosa, pads longos, sem vento por baixo.
- Mais um porto bom: 5700949/5700949-hd_1920_1080_25fps (Nico Becker; mesma vila do 5701103: usar so um dos dois por video). O 28889010 fica com chao visivel com hz .84, expo 1.6, chao 2.2, gg .6. O 11860943 rende uma segunda cena com crop=1500:844:0:0. O 35092214 funciona de 5.5 s ate o fim com crop=1248:702:660:378 e deflicker.
- Mais clipes bons (31/12/2026, em video-files): 11860943/11860943-hd_1920_1080_25fps (montanha nevada, Cristian Manieri, Lofoten); 5700806/5700806-hd_1920_1080_25fps ou 5600929/5600929-hd_1920_1080_25fps (mesmo porto: usar so um por video, Nico Becker); 5701103/5701103-hd_1620_1080_25fps (vila e reflexo, Nico Becker; comecar em 0.2 s e cortar para 16:9 com crop=1620:911:0:169); 28889010/12505178_1920_1080_60fps (verde e vermelha, Frank Cone; so ate 4.5 s, depois tem corte). Usar com cuidado: 35092214/14866547_1920_1080_25fps (Islandia, Ken Cheung; pisca, aurora so no fim).
- O clipe 31401354 repete o mesmo trecho a cada 5,5 s: usar de 0.4 a 5 s. O 28492331 tem corte em 11.5 s.
- Clipes ja vistos e bons: 31401354/13397609_1920_1080_15fps (cabanas na neve, aurora verde forte, Utkarsh Malviya); 28492331/12397892_1920_1080_24fps (verde e violeta, T Honkamies; o comeco azul nao combina). Recusados: 39143391 (aurora quase invisivel), 11210575 (sem aurora, estrelas em rastro).

## Filmagens
Usadas no 01: 34088514, 36374734, 28901311, 34476883, 27612713, 29584392, 29112153, 29203999, 37704606, 29204052, 34476881. Reaproveitar so depois de 4 videos.
Para The Outpost (conferir antes), em https://videos.pexels.com/video-files/....mp4: farol na Islandia 29499273/12698352_1920_1080_60fps, 33149819/14127795_1920_1080_30fps, 33149818/14127783_1920_1080_30fps, 10371541/10371541-hd_1920_1080_30fps; cabana na neve 36123359/15318938_1920_1080_30fps, 34941908/14801312_1920_1080_60fps, 28963349/12529755_1920_1080_24fps, 11272968/11272968-hd_1920_1080_50fps.
Achar mais: vidiq_find_broll (1 credito por busca, no maximo 5 por video).
