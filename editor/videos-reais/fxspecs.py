"""Elementos dinâmicos de cada vídeo, ancorados nas palavras faladas (at('palavra', n))."""
C = 'chama/'
def I(t0, t1, k, **kw): d = dict(t0=t0, t1=t1, k=k); d.update(kw); return d

def d2(at, E):
    return [
        I(0.1, 2.7, 'ico', i='stop-sign', side='r', y=700, label='PARE!'),
        I(at('sério'), at('se'), 'ico', i='winking-face', side='l', y=700, label='SÉRIO'),
        I(at('botijão'), at('mas'), 'img', src='botijao-p13.png', h=380, side='r', y=640, label='TÁ CHEIO?'),
        I(at('mas'), at('baixe'), 'pill', txt='FAÇA SÓ UMA COISA', icon='index-pointing-up', y=1400),
        I(at('baixe'), at('na'), 'phone', side='r', y=440),
        I(at('na'), at('e', 1), 'pip', bg=(255, 71, 163)),
        I(at('na'), at('e', 1), 'pill', txt='PINK FRIDAY', bg=(23, 18, 118), y=330, sfx=[('chime', 0, .4)]),
        I(at('15'), at('e', 1), 'big', txt='R$ 15', sub='DE DESCONTO', y=520, fill=(255, 255, 255), sfill=(23, 18, 118), sfx=[('cash', 0, .5)]),
        I(at('ganha') + 0.2, at('e', 1), 'ico', i='party-popper', s=170, side='r', y=930, card=False),
        I(at('desconto', 2), at('quando'), 'ico', i='money-bag', side='l', y=700, label='FICA GUARDADO'),
        I(at('quando'), at('depois'), 'ico', i='fire', side='r', y=700, label='QUANDO O GÁS ACABAR', lfs=38),
        I(at('depois'), at('mas', 2), 'ico', i='spiral-calendar', side='l', y=700, label='SÓ ATÉ 30/11', sfx=[('pop', 0, .45), ('alarm', 0.1, .3)]),
        I(at('mas', 2), at('hoje'), 'ico', i='mobile-phone', side='r', y=700, label='FICA NO APP'),
        I(at('hoje', 2), at('desconto', 4), 'pill', txt='HOJE: SÓ BAIXE', icon='mobile-phone-with-arrow', y=1400),
        I(at('desconto', 4), 99, 'ico', i='pink-heart', side='r', y=700, label='ESPERANDO VOCÊ'),
    ]

def f7(at, E):
    return [
        I(0.6, 3.0, 'big', txt='2X', side='l', y=700, fs=200),
        I(at('uma'), at('sem'), 'img', src=C+'chama-premio-airfryer.webp', h=360, side='r', y=640, label='AIR FRYER'),
        I(at('sem'), at('na'), 'ico', i='money-with-wings', side='l', y=700, label='SEM PAGAR A MAIS', lfs=40),
        I(at('na'), at('ganha'), 'pip', bg=(27, 95, 170)),
        I(at('na'), at('ganha'), 'img', src=C+'chama-hero.webp', h=760, y=300),
        I(at('ganha'), at('e', 1), 'big', txt='100', sub='EM NOVEMBRO', y=1380, fs=190),
        I(at('e', 1), at('são'), 'big', txt='+100', sub='EM DEZEMBRO', y=1380, fs=190),
        I(at('são'), at('novembro', 2), 'pip', bg=(27, 95, 170)),
        I(at('são'), at('novembro', 2), 'big', txt='200', sub='NÚMEROS DA SORTE', y=300, fs=240, sfx=[('whoosh', -0.1, .3), ('cash', 0.05, .5)]),
        I(at('concorrer'), at('novembro', 2), 'row', srcs=[C+'chama-premio-airfryer.webp', C+'chama-premio-liquidificador.webp', C+'chama-premio-sanduicheira.webp', C+'chama-premio-panelas.webp'], h=190, card=True, y=780),
        I(at('prêmios'), at('novembro', 2), 'pill', txt='20 PRÊMIOS', y=1080, icon='wrapped-gift'),
        I(at('novembro', 2), at('faça'), 'ico', i='hourglass-not-done', side='r', y=700, label='NOVEMBRO ACABANDO', lfs=38, sfx=[('pop', 0, .45), ('alarm', 0.1, .3)]),
        I(at('faça'), at('é'), 'ico', i='telephone-receiver', side='l', y=700, label='0800 010 9669'),
        I(at('é'), 99, 'img', src=C+'chama-senhora-comemorando.webp', h=600, side='r', y=600),
        I(at('bora'), 99, 'ico', i='party-popper', side='l', y=700, card=False, s=230),
    ]

def d1(at, E):
    return [
        I(1.5, 3.3, 'ico', i='shopping-cart', side='r', y=700, label='BLACK FRIDAY'),
        I(at('e', 1), at('mas', 1), 'img', src='botijao-p13.png', h=340, side='l', y=650, label='E O GÁS?'),
        I(at('mas', 1), at('é', 1), 'img', src='mascote-joia.png', h=430, side='r', y=620),
        I(at('é', 1), at('baixe'), 'pill', txt='PINK FRIDAY', icon='pink-heart', y=1400, sfx=[('whoosh', 0, .3), ('chime', 0.05, .4)]),
        I(at('baixe'), at('e', 2), 'phone', side='r', y=440),
        I(at('e', 2), at('e', 3), 'pip', bg=(255, 71, 163)),
        I(at('e', 2), at('e', 3), 'big', txt='R$ 15', sub='NO 1º PEDIDO', y=420, fill=(255, 255, 255), sfill=(23, 18, 118), sfx=[('cash', 0, .5)]),
        I(at('ganhe') + 0.3, at('e', 3), 'ico', i='money-bag', s=200, y=860, card=False),
        I(at('você', 1), at('o', 3), 'ico', i='check-mark-button', side='r', y=700, label='NÃO PRECISA COMPRAR AGORA', lfs=34),
        I(at('o', 3), at('quando'), 'ico', i='money-bag', side='l', y=700, label='FICA GUARDADO'),
        I(at('quando'), at('mas', 2), 'ico', i='fire', side='r', y=700, label='QUANDO O GÁS ACABAR', lfs=38),
        I(at('mas', 2), at('então'), 'ico', i='spiral-calendar', side='l', y=700, label='SÓ ATÉ 30/11', sfx=[('pop', 0, .45), ('alarm', 0.1, .3)]),
        I(at('então'), 99, 'ico', i='mobile-phone-with-arrow', side='r', y=700, label='BAIXE AGORA'),
    ]

def f1(at, E):
    return [
        I(1.3, 3.1, 'ico', i='cross-mark', side='l', y=700, label='SEM CHEIRO'),
        I(at('nenhum'), at('aquele'), 'ico', i='exploding-head', side='r', y=700, card=False, s=260),
        I(at('aquele'), at('de', 2), 'ico', i='test-tube', side='l', y=700, label='COLOCADO NO GÁS', lfs=40),
        I(at('de', 2), at('para'), 'pill', txt='DE PROPÓSITO!', icon='light-bulb', y=1400),
        I(at('para'), at('então'), 'ico', i='police-car-light', side='r', y=700, label='AVISO DE VAZAMENTO', lfs=38, sfx=[('pop', 0, .45), ('alarm', 0.1, .3)]),
        I(at('então'), at('não', 2), 'ico', i='house', side='l', y=700, label='SENTIU EM CASA?', lfs=40),
        I(at('não', 2), at('abra'), 'ico', i='warning', side='r', y=700, label='NÃO IGNORE'),
        I(at('abra'), at('e', 2), 'pip', bg=(27, 95, 170)),
        I(at('abra'), at('e', 2), 'ico', i='window', s=210, y=230, label='1. ABRA AS JANELAS', lfs=44),
        I(at('fecha'), at('e', 2), 'ico', i='wrench', s=210, y=560, label='2. FECHE O REGISTRO', lfs=44),
        I(at('saia'), at('e', 2), 'ico', i='door', s=210, y=880, label='3. SAIA DE PERTO', lfs=44),
        I(at('e', 2), at('você', 4), 'ico', i='speech-balloon', side='r', y=700, label='COMENTE AQUI'),
        I(at('você', 4), 99, 'ico', i='thinking-face', side='l', y=700, label='VOCÊ SABIA?'),
    ]

SPECS = dict(d2=d2, f7=f7, d1=d1, f1=f1)

FOT = '/home/claude/petersongal/donagas-conteudo/famagas-oficina/gerador/assets/fotos/'
RED = (200, 35, 35); PINK = (255, 71, 163); BLUE = (27, 95, 170); NAVY = (23, 18, 118)

def f2(at, E):
    return [
        I(0.3, 3.0, 'ico', i='warning', side='r', y=700, label='CHEIRO DE GÁS'),
        I(at('primeira'), at('perigosa'), 'ico', i='person-running', side='l', y=700, label='TODO MUNDO FAZ'),
        I(at('perigosa'), at('acender'), 'ico', i='bomb', side='r', y=700, label='A MAIS PERIGOSA', sfx=[('pop', 0, .45), ('alarm', 0.1, .3)]),
        I(at('acender'), at('nããão'), 'pip', bg=(25, 25, 40)),
        I(at('acender'), at('nããão'), 'ico', i='light-bulb', s=330, y=330, label='ACENDER A LUZ?', lfs=56),
        I(at('nããão'), at('faísca'), 'ico', i='prohibited', side='l', y=700, label='NÃO!', lfs=60, sfx=[('buzz', 0, .6), ('stamp', 0, .5)]),
        I(at('faísca'), at('com'), 'ico', i='high-voltage', side='r', y=700, label='FAÍSCA'),
        I(at('com'), at('então'), 'ico', i='collision', side='l', y=700, label='FAÍSCA + GÁS', sfx=[('pop', 0, .45), ('stamp', 0.1, .5)]),
        I(at('então'), at('abra'), 'pip', bg=RED),
        I(at('então'), at('abra'), 'ico', i='no-entry', s=300, y=330, label='NÃO LIGUE NEM DESLIGUE NADA', lfs=40),
        I(at('abra'), at('lá'), 'pip', bg=BLUE),
        I(at('abra'), at('lá'), 'ico', i='window', s=200, y=230, label='ABRA PORTAS E JANELAS', lfs=42),
        I(at('feche'), at('lá'), 'ico', i='wrench', s=200, y=560, label='FECHE O REGISTRO', lfs=42),
        I(at('saia'), at('lá'), 'ico', i='door', s=200, y=880, label='SAIA DE CASA', lfs=42),
        I(at('fora'), at('e', 4), 'big', txt='193', sub='BOMBEIROS', y=1380, fill=(255, 255, 255), sfill=RED, sfx=[('alarm', 0, .35)]),
        I(at('ligue', 2), at('e', 4), 'ico', i='telephone-receiver', side='r', y=700, label='LÁ DE FORA'),
        I(at('mande'), 99, 'ico', i='house', side='l', y=700, label='MANDE PRA FAMÍLIA', lfs=40),
        I(at('mais', 2), 99, 'pill', txt='COMPARTILHE', icon='link', y=1400),
    ]

def f3(at, E):
    return [
        I(at('deita'), at('não'), 'img', src='botijao-p13.png', h=360, rot=90, side='r', y=700, label='DEITADO?'),
        I(at('não'), at('o', 3), 'ico', i='prohibited', side='l', y=700, label='NÃO FAÇA ISSO', sfx=[('buzz', 0, .5), ('pop', 0, .4)]),
        I(at('o', 3), at('deitado'), 'img', src='botijao-p13.png', h=380, side='r', y=620, label='SEMPRE EM PÉ'),
        I(at('deitado'), at('acabou'), 'pip', bg=RED),
        I(at('deitado'), at('acabou'), 'img', src='botijao-p13.png', h=560, rot=90, y=260),
        I(at('líquido'), at('acabou'), 'ico', i='droplet', s=180, y=700, label='SAI LÍQUIDO', lfs=48),
        I(at('isso', 2), at('acabou'), 'pill', txt='MUITO PERIGOSO', icon='warning', y=1000, bg=(255, 255, 255), fg=RED, sfx=[('alarm', 0, .35)]),
        I(at('acabou'), at('troque'), 'ico', i='cross-mark', side='l', y=700, label='ACABOU? ACABOU!'),
        I(at('troque'), at('e', 2), 'ico', i='repeat-button', side='r', y=700, label='TROQUE O BOTIJÃO'),
        I(at('e', 2), at('comenta'), 'ico', i='eyes', side='l', y=700, label='JÁ VIU ISSO?'),
        I(at('comenta'), 99, 'ico', i='speech-balloon', side='r', y=700, label='COMENTA AQUI'),
        I(at('comenta'), 99, 'ico', i='backhand-index-pointing-down', side='l', y=740, card=False, s=230),
    ]

def f4(at, E):
    return [
        I(at('mangueira'), at('e', 1), 'ico', i='spiral-calendar', side='r', y=700, label='TEM VALIDADE'),
        I(at('e', 1), at('vá'), 'ico', i='alarm-clock', side='l', y=700, label='VENCIDA?', sfx=[('pop', 0, .45), ('alarm', 0.1, .3)]),
        I(at('vá'), at('no'), 'ico', i='person-running', side='r', y=700, label='VÁ AGORA'),
        I(at('no'), at('nela', 1), 'pip', photo=FOT + 'fogao-desligado.jpg'),
        I(at('no'), at('nela', 1), 'ico', i='magnifying-glass-tilted-left', s=260, y=380, label='OLHE A MANGUEIRA', lfs=50),
        I(at('nela', 1), at('ela'), 'ico', i='writing-hand', side='l', y=700, label='A DATA VEM ESCRITA', lfs=40),
        I(at('ela'), at('mangueira', 3), 'big', txt='5 ANOS', sub='DE VALIDADE', y=1380, fs=170),
        I(at('mangueira', 3), at('e', 5), 'pip', bg=RED),
        I(at('mangueira', 3), at('e', 5), 'ico', i='warning', s=220, y=240, label='MANGUEIRA VENCIDA', lfs=50),
        I(at('resseca'), at('e', 5), 'pill', txt='RESSECA', y=640, bg=(255, 255, 255), fg=RED),
        I(at('racha'), at('e', 5), 'pill', txt='RACHA', y=790, bg=(255, 255, 255), fg=RED),
        I(at('pode', 2), at('e', 5), 'pill', txt='PODE VAZAR GÁS', icon='droplet', y=940, bg=(255, 255, 255), fg=RED, sfx=[('whoosh', 0, .3), ('alarm', 0.05, .3)]),
        I(at('e', 5), at('escreva'), 'ico', i='eyes', side='r', y=700, label='OLHOU A SUA?'),
        I(at('escreva'), 99, 'ico', i='speech-balloon', side='l', y=700, label='ESCREVA O ANO'),
        I(at('escreva'), 99, 'ico', i='writing-hand', side='r', y=740, card=False, s=230),
    ]

def f5(at, E):
    return [
        I(0.3, at('fósforo'), 'ico', i='stop-sign', side='l', y=700, label='PARE!'),
        I(at('fósforo'), at('isso', 1), 'ico', i='fire', side='r', y=700, label='FÓSFORO? ISQUEIRO?', lfs=38),
        I(at('isso', 1), at('o', 1), 'ico', i='bomb', side='l', y=700, label='VAI DAR ERRADO', sfx=[('buzz', 0, .5), ('pop', 0, .4)]),
        I(at('o', 1), at('é', 3), 'ico', i='check-mark-button', side='r', y=700, label='O JEITO CERTO'),
        I(at('é', 3), at('feche'), 'pip', bg=BLUE),
        I(at('é', 3), at('feche'), 'row', srcs=['droplet', 'soap'], h=200, card=True, y=230),
        I(at('água'), at('feche'), 'pill', txt='ÁGUA + SABÃO', y=520),
        I(at('passe'), at('feche'), 'pill', txt='NA MANGUEIRA E NO REGISTRO', y=660, fs=42, bg=(255, 255, 255), fg=NAVY),
        I(at('fizer'), at('feche'), 'ico', i='bubbles', s=190, y=790, label='FEZ BOLHA = VAZAMENTO', lfs=40, sfx=[('pop', 0, .4), ('alarm', 0.1, .3)]),
        I(at('feche'), at('chame'), 'ico', i='wrench', side='l', y=700, label='FECHE O REGISTRO'),
        I(at('chame'), at('salve'), 'ico', i='hammer-and-wrench', side='r', y=700, label='CHAME UM PROFISSIONAL', lfs=36),
        I(at('salve'), 99, 'ico', i='pushpin', side='l', y=700, label='SALVE ESTE VÍDEO'),
        I(at('um', 2), 99, 'ico', i='folded-hands', side='r', y=740, card=False, s=230),
    ]

def f6(at, E):
    return [
        I(0.8, at('pode'), 'ico', i='shopping-cart', side='r', y=700, label='COMPROU GÁS?'),
        I(at('100'), at('é'), 'big', txt='100', sub='NÚMEROS DA SORTE', y=1380, fs=210, sfx=[('whoosh', -0.1, .3), ('cash', 0.05, .5)]),
        I(at('números'), at('é'), 'ico', i='four-leaf-clover', side='l', y=700, card=False, s=250),
        I(at('é'), at('são'), 'pip', bg=BLUE),
        I(at('é'), at('são'), 'img', src=C + 'chama-hero.webp', h=760, y=300),
        I(at('são'), at('e', 3), 'pip', bg=BLUE),
        I(at('são'), at('e', 3), 'big', txt='20 PRÊMIOS', y=240, fs=150),
        I(at('tem'), at('e', 3), 'row', srcs=[C + 'chama-premio-airfryer.webp', C + 'chama-premio-liquidificador.webp', C + 'chama-premio-sanduicheira.webp', C + 'chama-premio-panelas.webp'], h=190, card=True, y=640),
        I(at('e', 3), at('comprou', 2), 'ico', i='money-with-wings', side='l', y=700, label='NADA A MAIS'),
        I(at('comprou', 2), at('e', 4), 'ico', i='check-mark-button', side='r', y=700, label='COMPROU, PARTICIPA', lfs=40),
        I(at('e', 4), at('ano'), 'ico', i='spiral-calendar', side='l', y=700, label='SORTEIO 05/01'),
        I(at('ano'), at('faça'), 'img', src=C + 'chama-senhora-comemorando.webp', h=600, side='r', y=600),
        I(at('ano'), at('faça'), 'ico', i='sparkles', side='l', y=740, card=False, s=230),
        I(at('faça'), 99, 'ico', i='telephone-receiver', side='l', y=700, label='0800 010 9669'),
        I(at('faça'), 99, 'img', src=C + 'chama-moeda1.webp', h=200, side='r', y=760),
    ]

def d3(at, E):
    return [
        I(at('girar'), at('são'), 'pip', bg=PINK),
        I(at('girar'), at('são'), 'wheel', y=390, R=270, spin=4.2, land=2, turns=5),
        I(at('são'), at('é', 1), 'big', txt='R$ 10 A R$ 25', sub='DE DESCONTO', y=1380, fs=120, sfx=[('whoosh', -0.1, .3), ('cash', 0.05, .5)]),
        I(at('é', 1), at('o', 2), 'img', src='mascote-celular.png', h=470, side='r', y=600),
        I(at('o', 2), at('tudo'), 'phone', side='r', y=440),
        I(at('tudo'), at('você', 2), 'pill', txt='TUDO NUM LUGAR SÓ', icon='sparkles', y=1400),
        I(at('você', 2), at('desconto', 3), 'ico', i='repeat-button', side='l', y=700, label='GIRA 1 VEZ'),
        I(at('desconto', 3), at('pro'), 'ico', i='check-mark-button', side='r', y=700, label='ENTRA SOZINHO', lfs=42),
        I(at('pro'), at('quer'), 'ico', i='fire', side='l', y=700, label='QUANDO PRECISAR', lfs=42),
        I(at('quer'), at('comenta'), 'ico', i='thinking-face', side='r', y=700, label='QUER GIRAR?'),
        I(at('comenta'), 99, 'pill', txt='COMENTE ROLETA', icon='speech-balloon', y=1400, sfx=[('whoosh', 0, .3), ('notify', 0.1, .35)]),
        I(at('comenta'), 99, 'ico', i='backhand-index-pointing-down', side='r', y=740, card=False, s=230),
    ]

def d4(at, E):
    return [
        I(0.05, at('12'), 'big', txt='R$ 10', y=1380, fs=200),
        I(at('12'), at('15'), 'big', txt='R$ 12', y=1380, fs=200),
        I(at('15'), at('20'), 'big', txt='R$ 15', y=1380, fs=200),
        I(at('20'), at('25'), 'big', txt='R$ 20', y=1380, fs=200),
        I(at('25'), at('quanto'), 'big', txt='R$ 25', y=1380, fs=200, sfx=[('whoosh', -0.1, .3), ('cash', 0.05, .5)]),
        I(at('quanto'), at('só'), 'ico', i='thinking-face', side='r', y=700, label='QUANTO VOCÊ GANHA?', lfs=38),
        I(at('só'), at('todo'), 'pip', bg=PINK),
        I(at('só'), at('todo'), 'wheel', y=390, R=270, spin=3.8, land=3, turns=5),
        I(at('todo'), at('e', 1), 'ico', i='raising-hands', side='l', y=700, label='TODO MUNDO GANHA', lfs=40),
        I(at('e', 1), at('comenta'), 'phone', side='r', y=440),
        I(at('entra'), at('comenta'), 'ico', i='check-mark-button', side='l', y=700, label='ENTRA SOZINHO', lfs=42),
        I(at('comenta'), at('depois'), 'pill', txt='COMENTE ROLETA', icon='speech-balloon', y=1400, sfx=[('whoosh', 0, .3), ('notify', 0.1, .35)]),
        I(at('comenta'), 99, 'ico', i='backhand-index-pointing-down', side='r', y=740, card=False, s=230),
        I(at('depois'), 99, 'ico', i='money-bag', side='l', y=700, label='QUANTO SAIU?'),
    ]

def d6(at, E):
    return [
        I(1.0, at('a que', 1), 'big', txt='3', sub='TIPOS DE PESSOA', side='l', y=640, fs=230),
        I(at('a que', 1), at('a que', 2), 'ico', i='keycap-1', side='l', y=700, card=False, s=200),
        I(at('a que', 1), at('a que', 2), 'img', src='botijao-p13.png', h=360, side='r', y=620, label='BALANÇA O BOTIJÃO', lfs=38),
        I(at('a que', 2), at('e', 1), 'ico', i='keycap-2', side='l', y=700, card=False, s=200),
        I(at('a que', 2), at('perguntando'), 'ico', i='telephone-receiver', side='r', y=700, label='LIGA PRA 5 LUGARES', lfs=38),
        I(at('perguntando'), at('e', 1), 'ico', i='downcast-face-with-sweat', side='r', y=700, label='E O PREÇO?'),
        I(at('e', 1), at('e', 3), 'pip', bg=PINK),
        I(at('e', 1), at('e', 3), 'ico', i='keycap-3', x=70, y=300, card=False, s=170),
        I(at('abre'), at('e', 3), 'phone', y=270),
        I(at('e', 3), at('mande'), 'ico', i='thinking-face', side='r', y=700, label='QUAL É VOCÊ?'),
        I(at('mande'), 99, 'ico', i='face-with-tears-of-joy', side='l', y=700, label='MANDE PRA ELA'),
        I(at('balança', 2), 99, 'img', src='botijao-p13.png', h=330, side='r', y=640),
    ]

def r1(at, E):
    return [
        I(0.2, at('comenta', 2), 'pill', txt='COMENTE ROLETA', icon='speech-balloon', y=1400),
        I(0.2, at('comenta', 2), 'ico', i='backhand-index-pointing-down', side='r', y=740, card=False, s=230),
        I(at('comenta', 2), at('comenta', 3), 'pip', bg=PINK),
        I(at('comenta', 2), at('comenta', 3), 'wheel', y=390, R=270, spin=2.6, land=4, turns=4),
        I(at('comenta', 3), at('comenta', 4), 'ico', i='link', side='l', y=700, label='TE MANDO O LINK'),
        I(at('comenta', 3), at('comenta', 4), 'big', txt='R$ 10 A R$ 25', y=1380, fs=120, sfx=[('cash', 0, .5)]),
        I(at('comenta', 4), 99, 'ico', i='money-bag', side='r', y=700, label='DESCONTO NO GÁS'),
        I(at('comenta', 4), 99, 'pill', txt='COMENTE ROLETA', icon='speech-balloon', y=1400),
    ]

SPECS.update(f2=f2, f3=f3, f4=f4, f5=f5, f6=f6, d3=d3, d4=d4, d6=d6, r1=r1)
