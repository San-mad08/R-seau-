A=[('s01','50% 40%','PARTICIPATION CITOYENNE','Des jeunes présents, actifs et responsables dans la vie de notre commune.'),
('s02','70% 30%','ACCOMPAGNEMENT DES INITIATIVES DE DÉVELOPPEMENT','Aux côtés de celles et ceux qui font avancer Attécoubé.'),
('s03','50% 45%','CHANGEMENT DE PARADIGMES','Une jeunesse qui ose penser autrement et agir autrement.'),
('s04','50% 40%','SOUTIEN ET ACCOMPAGNEMENT','Être là, concrètement, pour chaque jeune et chaque famille.'),
('s05','40% 35%','ACTIVITÉS SOCIOCULTURELLES','Culture, fêtes de quartier et sport : vivre ensemble.'),
('s06','50% 40%','FORMATION ET INSERTION PROFESSIONNELLE','Se former aujourd’hui pour s’insérer demain.'),
('s07','50% 40%','ORIENTATION SCOLAIRE, ACADÉMIQUE ET PROFESSIONNELLE','Guider chaque jeune vers la voie qui lui ressemble.'),
('s08','50% 35%','PARTICIPATION AUX INITIATIVES EN FAVEUR DE LA JEUNESSE','Porter la voix d’Attécoubé partout où se décide l’avenir des jeunes.'),
('s09','50% 25%','PROPOSITION ET PLAIDOIRIE POUR DIVERS PROJETS','Proposer, défendre et convaincre pour nos projets.'),
('s10','50% 40%','ÉCOUTE ACTIVE DES JEUNES','Aller vers chacun, écouter et comprendre.'),
('s11','55% 15%','SOUTIEN AUX ACTIVITÉS DE JEUNESSE','Encourager les talents et récompenser l’effort.')]
X=0.5
sl=[];t=0
def add(d,html):
    global t; sl.append((t,t+d,html)); t+=d-X
top='<div class="top"><div class="lg"><img src="logo-ms.jpg"></div><div class="tr"><div class="tt">NOS ACTIONS<br><b>PRÉSIDENT DES JEUNES</b><br>ATTÉCOUBÉ</div><img class="uj" src="ujcat.jpg"></div></div>'
add(5.2,'''<div class="full kb" style="background-image:url(s00.jpg);background-position:42% 30%"></div><div class="shade"></div>'''+top+'''
<div class="intro"><div class="pill a" data-d=".3">INVESTITURE</div><div class="big a" data-d=".6" style="font-size:96px">NOTRE<br>ENGAGEMENT</div>
<div class="h2 a" data-d=".9">Président des jeunes<br>d’Attécoubé</div><div class="lead a" data-d="1.3">Depuis mon élection, voici ce que nous avons accompli ensemble pour notre jeunesse.</div></div>''')
for i,(im,pos,ti,de) in enumerate(A):
    segs=''.join(f'<i class="{"on" if j<=i else ""}"></i>' for j in range(len(A)))
    add(4.3,f'''<div class="full" style="background-image:url({im}b.jpg)"></div><div class="tint"></div>{top}
<div class="card a" data-d=".05"><div class="kb ph" style="background-image:url({im}.jpg);background-position:{pos}"></div></div>
<div class="txt"><div class="num a" data-d=".35">{i+1:02d}<small>/{len(A)}</small></div><div class="ti a" data-d=".55">{ti}</div><div class="de a" data-d=".85">{de}</div></div>
<div class="prog">{segs}</div>''')
add(7,'''<div class="full" style="background-image:url(s12b.jpg)"></div><div class="tint"></div>'''+top+'''
<div class="card a" data-d=".05" style="height:440px"><div class="kb ph" style="background-image:url(s12.jpg);background-position:50% 35%"></div></div>
<div class="txt" style="top:610px;display:block"><div class="big a" data-d=".35" style="font-size:100px">MERCI&nbsp;!</div>
<div class="li a" data-d=".8">aux <b>présidents des quartiers</b>,</div><div class="li a" data-d="1.2">aux <b>membres de mon bureau</b>,</div><div class="li a" data-d="1.6">aux <b>membres de mon cabinet</b>.</div>
<div class="de a" data-d="2.2">Merci pour votre confiance, votre présence et votre engagement à mes côtés.</div></div>''')
add(7,'''<div class="full kb" style="background-image:url(s13.jpg);background-position:46% 30%"></div><div class="shade"></div>'''+top+'''
<div class="intro"><div class="lead a" data-d=".3" style="font-size:40px">Notre engagement <b>a eu du sens.</b></div>
<div class="lead a" data-d="1.1" style="font-size:34px;margin-top:12px">Si nous continuons, il aura encore <b>plus d’impact.</b></div>
<div class="big a pop" data-d="2.2" style="margin-top:24px">COURAGE&nbsp;!</div><div class="h2 a" data-d="2.9">Ne baissons pas les bras.</div></div>''')
add(8,'''<div class="full kb" style="background-image:url(s14.jpg);background-position:50% 25%"></div><div class="shade"></div>'''+top+'''
<div class="intro"><div class="pill a" data-d=".2">MEILLEURS VŒUX</div><div class="big a pop" data-d=".5">BONNE ANNÉE <span style="color:#fff">2027</span></div>
<div class="h2 a" data-d="1.1" style="font-size:40px">à tous les jeunes d’Attécoubé&nbsp;!</div>
<div class="vals a" data-d="1.7"><span>INSPIRATION</span><span>CONSTANCE</span><span>PATIENCE</span><span>RIGUEUR</span></div>
<div class="sig a" data-d="2.5"><b>Mamadou SANOGO</b><br>Conseiller municipal · Président des jeunes d’Attécoubé</div></div>''')
T=t+X
body=''.join(f'<section data-s="{a:.2f}" data-e="{b:.2f}">{h}</section>' for a,b,h in sl)
html=open('tpl.html').read().replace('BODY',body).replace('__T__',f'{T:.2f}')
open('src/video.html','w').write(html); print('duree',T)
