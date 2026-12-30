# id, inicio, duracao (s do original), x do recorte em pe (inicio, fim), parametros (hz pode ser par inicio/fim), passo (2 = dobra quadros)
C=[
 ('34088514',17.6,3.6,(.5,.5),dict(expo=1.1,top=.75,sky=.25,hz=.5,chao=1.15),1),
 ('36374734',0,13.4,(.6,.6),dict(expo=1.0,gam=1.7,top=.8,hz=.5,chao=1.1),2),
 ('28901311',0,5.95,(.47,.53),dict(expo=1.35,top=.8,hz=.12,chao=1.2,gg=.82),2),
 ('34476883',0,14.1,(.52,.52),dict(expo=1.05,gam=1.5,hz=.52,chao=1.2,gg=.85),2),
 ('27612713',0,7.5,(.55,.55),dict(expo=1.5,gam=1.35,top=.95,hz=.52,chao=1.15),2),
 ('29584392',0,8.2,(.5,.52),dict(expo=.95,gam=1.8,hz=.49,chao=1.1,gg=.85,verde=.55),2),
 ('29112153',0,11.9,(.45,.42),dict(expo=1.0,gam=1.5,hz=(.55,.33),chao=1.05,gg=.92),2),
 ('29203999',9,20,(.45,.45),dict(expo=.85,gam=1.4,hz=.5,chao=.8,gg=1.0,verde=.9),2),
 ('37704606',0,14,(.45,.5),dict(expo=.95,gam=1.4,hz=.42,chao=.62,gg=1.25),2),
 ('29204052',0,20,(.62,.6),dict(expo=.95,gam=1.9,hz=.53,chao=1.35,gg=.8),2),
 ('34476881',0,14,(.55,.6),dict(expo=.9,gam=1.5,hz=.52,chao=1.25),2),
 ('29584392',36,9.0,(.62,.62),dict(expo=.95,gam=2.0,hz=.55,chao=1.25,gg=.8),2),
]

import os
if os.environ.get('AMOSTRA'):
    D={c[0]:c for c in C}
    # id, segundos do original
    C=[(*D[i][:2],d,*D[i][3:]) for i,d in (('34088514',3.6),('36374734',3.6),('34476883',3.6),('27612713',4.2),('29203999',4.2),('29204052',4.2),('29584392',3.8))]
