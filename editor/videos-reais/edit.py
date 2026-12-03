"""Editor dos vídeos reais (29/11/2026). Câmera com zoom por frase, legenda grande palavra a palavra,
gancho no topo nos primeiros segundos, logo, cartão final, trilha baixa sob a voz.
uso: python3 edit.py NOME   (lê specs.json[NOME], cam/NOME, cut/NOME*)"""
import sys, json, re, subprocess, numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from functools import lru_cache
FPS = 30; W, H = 1080, 1920; SR = 48000
R = '/home/claude/petersongal/donagas-conteudo/'
name = sys.argv[1]
S = json.load(open('/home/claude/v/specs.json'))[name]
dona = S['marca'] == 'dona'
COR = (255, 71, 163) if dona else (247, 213, 42)          # destaque
COR2 = (23, 18, 118) if dona else (10, 42, 102)           # marinho / azul-noite
FUNDO = (255, 71, 163) if dona else (27, 95, 170)
FONT = '/home/claude/v/fonts/' + ('Nunito-900.ttf' if dona else 'Montserrat-900.ttf')
LOGO = Image.open(R + ('marca/assets/Logos/logo-horizontal-branco.png' if dona else 'famagas-oficina/gerador/assets/logo-famagas.png')).convert('RGBA')
MUS = R + ('reels/musica/opcao-1-alegre-violao.mp3' if dona else 'famagas-oficina/reels/musica/opcao-1-pagode-leve.mp3')
F = lambda s: ImageFont.truetype(FONT, s)

# ---------------- palavras e legendas ----------------
Wd = json.load(open(f'cut/{name}.words.json'))
NORM = [(r'^gas([.,!?]*)$', r'gás\1'), (r'^Gas([.,!?]*)$', r'Gás\1'), (r'[bp]utij[ãa]o', 'botijão'), (r'^esqueiro', 'isqueiro'),
        (r'^interrupitor', 'interruptor'), (r'^reseca', 'resseca')]
words = []
for i, (a, b, w) in enumerate(Wd):
    w = S.get('fix', {}).get(str(i), w)
    for p, q in NORM: w = re.sub(p, q, w)
    if w: words.append([a, b, w])
# junta "Dona Gás" / "Fama Gás"
j = []
for a, b, w in words:
    if j and j[-1][2].lower() in ('dona', 'fama') and re.sub(r'[.,!?]', '', w).lower() in ('gás', 'gas'):
        j[-1] = [j[-1][0], b, ('Dona Gás' if j[-1][2].lower() == 'dona' else 'FamaGás') + re.sub(r'[^.,!?]', '', w)]
    else: j.append([a, b, w])
words = j
if len(sys.argv) > 2 and sys.argv[2] == 'words':
    print(' '.join(f'{w}@{a:.1f}' for a, b, w in words)); sys.exit()
HL = set(S.get('hl', []))
BRK = set(S.get('brk', []))
def clean(w): return re.sub(r'[.,!?]', '', w).lower()
chunks = []; cur = []
for a, b, w in words:
    cur.append([a, b, w]); txt = ' '.join(x[2] for x in cur)
    nxt_gap = None
    k = words.index([a, b, w])
    if k+1 < len(words): nxt_gap = words[k+1][0] - b
    if re.search(r'[.,?!]$', w) or (len(cur) >= 3 and len(txt) >= 10) or len(txt) >= 15 or (nxt_gap is not None and nxt_gap > 0.22 and len(cur) >= 1 and len(txt) >= 6) or k in BRK:
        chunks.append(cur); cur = []
if cur: chunks.append(cur)
speech_end = words[-1][1]
END0 = round(speech_end + 0.25, 2); TAIL = S.get('tail', 2.6); DUR = END0 + TAIL
def at(word, n=1, end=False):
    c = 0
    for a, b, w in words:
        if clean(w) == word.lower():
            c += 1
            if c == n: return b if end else a
    raise KeyError(f'{name}: palavra {word!r} #{n} não achada')
import fxspecs
from fx import FX
FXI = fxspecs.SPECS.get(name, lambda at, E: [])(at, None)
nfr_cam = len(__import__('glob').glob(f'cam/{name}/f*.jpg'))

# frases (para o zoom)
sent = [0.0] + [words[i+1][0] - 0.03 for i in range(len(words)-1) if re.search(r'[.?!]$', words[i][2])]
sent = sorted(set(sent))
ZOOM = [1.0, 1.13, 1.06, 1.18]
def zoom_at(t):
    k = max(i for i, s in enumerate(sent) if s <= t + 1e-6)
    return ZOOM[k % len(ZOOM)]

# ---------------- desenho ----------------
def text_img(txt, size, fill, stroke=10, stroke_fill=(0, 0, 0), maxw=980):
    f = F(size)
    while f.getlength(txt) > maxw and size > 40:
        size -= 4; f = F(size)
    bb = f.getbbox(txt, stroke_width=stroke)
    im = Image.new('RGBA', (bb[2]-bb[0]+20, bb[3]-bb[1]+20), (0, 0, 0, 0))
    d = ImageDraw.Draw(im); d.text((10-bb[0], 10-bb[1]), txt, font=f, fill=fill, stroke_width=stroke, stroke_fill=stroke_fill)
    return im

@lru_cache(maxsize=256)
def caption_img(ci, wi):
    """chunk ci com a palavra wi destacada (wi=-1: nenhuma)"""
    ch = chunks[ci]; size = 92
    toks = [x[2].upper() for x in ch]
    toks = [re.sub(r'[.,]+$', '', t) for t in toks]
    f = F(size); sp = f.getlength(' ')
    tw = sum(f.getlength(t) for t in toks) + sp*(len(toks)-1)
    while tw > 1000: size -= 4; f = F(size); sp = f.getlength(' '); tw = sum(f.getlength(t) for t in toks) + sp*(len(toks)-1)
    hgt = int(size*1.45)
    im = Image.new('RGBA', (int(tw)+60, hgt+40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x = 30
    for k, t in enumerate(toks):
        on = (k == wi)
        col = COR if on else (255, 255, 255)
        d.text((x, 20), t, font=f, fill=col, stroke_width=11, stroke_fill=(0, 0, 0))
        x += f.getlength(t) + sp
    sh = im.copy().filter(ImageFilter.GaussianBlur(8)); a = np.array(sh); a[..., :3] = 0; a[..., 3] = (a[..., 3]*0.55).astype(np.uint8)
    out = Image.new('RGBA', im.size, (0, 0, 0, 0)); out.alpha_composite(Image.fromarray(a), (0, 6)); out.alpha_composite(im)
    return out

def rounded(w, h, r, fill):
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); ImageDraw.Draw(im).rounded_rectangle((0, 0, w-1, h-1), r, fill=fill); return im

# gancho (topo)
HOOK = S['hook']; HOOK_T = S.get('hook_t', 3.0)
def hook_img():
    lines = HOOK.split('|'); imgs = []
    for k, l in enumerate(lines):
        imgs.append(text_img(l.upper(), 84 if k == 0 else 72, (255, 255, 255) if k == 0 else COR, stroke=0))
    w = max(i.width for i in imgs) + 70; h = sum(i.height for i in imgs) + 50
    box = rounded(w, h, 36, COR2 + (238,))
    y = 25
    for i in imgs: box.alpha_composite(i, ((w-i.width)//2, y)); y += i.height
    return box
HIMG = hook_img()
lg = LOGO.copy(); lg.thumbnail((330, 90))
if dona:
    BADGE = rounded(lg.width+44, lg.height+28, 30, (255, 71, 163, 235)); BADGE.alpha_composite(lg, (22, 14))
else:
    BADGE = lg

# cartão final
def end_card():
    im = Image.new('RGBA', (W, H), FUNDO + (255,))
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for x in range(-H, W, 110): d.line([(x, 0), (x+H, H)], fill=(255, 255, 255, 22), width=30)
    im.alpha_composite(lay)
    big = LOGO.copy(); big.thumbnail((820, 240)); im.alpha_composite(big, ((W-big.width)//2, 470))
    card_lines = S['end']
    tis = [text_img(card_lines[0], 86, (255, 255, 255) if dona else COR, stroke=0)] + [text_img(l, 56, COR2, stroke=0) for l in card_lines[1:]]
    pw = max(t.width for t in tis) + 100
    ph = tis[0].height + 40 + sum(t.height + 22 for t in tis[1:]) + 50
    card = rounded(pw, ph, 46, (255, 255, 255, 255))
    top = rounded(pw, tis[0].height + 50, 46, (COR2 if dona else COR2) + (255,))
    card.alpha_composite(top, (0, 0)); card.alpha_composite(tis[0], ((pw-tis[0].width)//2, 25))
    y = tis[0].height + 70
    for t in tis[1:]: card.alpha_composite(t, ((pw-t.width)//2, y)); y += t.height + 22
    im.alpha_composite(card, ((W-pw)//2, 830))
    return im.convert('RGB')
ENDC = end_card()
for _it in FXI: _it['t1'] = min(_it['t1'], END0)
FXO = FX(FXI, dona, FONT)

def ease(x): x = min(1, max(0, x)); return 1 - (1-x)**3

def frame(i):
    t = i / FPS
    if t >= END0:
        k = (t - END0) / 0.35
        if k >= 1: return ENDC
        # entrada do cartão: desliza de baixo
        cam = cam_frame(min(nfr_cam, int(END0*FPS)), END0)
        base = cam.copy(); off = int(H*(1-ease(k))); base.paste(ENDC, (0, off)); return base
    cam = cam_frame(min(nfr_cam, i+1), t)
    pp = FXO.pip_active(t)
    im = FXO.draw_pip(pp, t, load_cam(max(1, min(nfr_cam, i+1)))) if pp else cam.convert('RGBA')
    im = FXO.draw(im, t)
    # logo
    if t > HOOK_T + 0.2:
        a = ease((t - HOOK_T - 0.2)/0.3); b = BADGE.copy()
        if a < 1: b.putalpha(Image.fromarray((np.array(b.split()[3])*a).astype(np.uint8)))
        im.alpha_composite(b, ((W-b.width)//2, 120))
    # gancho
    if t < HOOK_T:
        k = ease(t/0.25); out = 1 - ease((t-(HOOK_T-0.25))/0.25) if t > HOOK_T-0.25 else 1
        s = 0.85 + 0.15*k
        hi = HIMG.resize((int(HIMG.width*s), int(HIMG.height*s)))
        if out < 1: hi.putalpha(Image.fromarray((np.array(hi.split()[3])*out).astype(np.uint8)))
        im.alpha_composite(hi, ((W-hi.width)//2, 190))
    # legenda
    for ci, ch in enumerate(chunks):
        t0 = ch[0][0]; t1 = chunks[ci+1][0][0] if ci+1 < len(chunks) else ch[-1][1]+0.3
        if t1 - ch[-1][1] > 0.7: t1 = ch[-1][1] + 0.5
        if t0 - 0.05 <= t < t1:
            wi = max([k for k, x in enumerate(ch) if x[0] <= t + 0.02] or [0])
            ci_im = caption_img(ci, wi)
            pop = ease((t - t0 + 0.05)/0.12); s = 0.9 + 0.1*pop
            c2 = ci_im if s >= 0.999 else ci_im.resize((int(ci_im.width*s), int(ci_im.height*s)))
            im.alpha_composite(c2, ((W-c2.width)//2, S.get('cap_y', 1240) - c2.height//2))
            break
    return im.convert('RGB')

@lru_cache(maxsize=4)
def load_cam(k): return Image.open(f'cam/{name}/f{k:05d}.jpg').convert('RGB')
def cam_frame(k, t):
    # qualidade (03/12/2026): os quadros da câmera vêm em resolução maior (1620x2880 quando o iPhone grava em 4K);
    # o zoom recorta dessa imagem grande e só então reduz para 1080x1920 (LANCZOS), sem ampliar pixels.
    im = load_cam(max(1, k)); z = zoom_at(t); IW, IH = im.size
    if z == 1.0: return im if (IW, IH) == (W, H) else im.resize((W, H), Image.LANCZOS)
    cw, chh = int(IW/z), int(IH/z); cx = IW//2; cy = int(IH*0.42)
    x0 = max(0, min(IW-cw, cx - cw//2)); y0 = max(0, min(IH-chh, cy - chh//2))
    return im.crop((x0, y0, x0+cw, y0+chh)).resize((W, H), Image.LANCZOS)

# ---------------- áudio ----------------
def audio():
    n = int(DUR*SR)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'cut/{name}_voz.wav', '-af',
                    'highpass=f=80,afftdn=nf=-28,acompressor=threshold=-20dB:ratio=3:attack=5:release=120,loudnorm=I=-15:TP=-1.5:LRA=7',
                    '-ac', '1', '-ar', str(SR), f'aud/{name}_voz.wav'], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-stream_loop', '-1', '-i', MUS, '-t', str(DUR+1), '-ac', '1', '-ar', str(SR), f'aud/{name}_mus.wav'], check=True)
    v, _ = sf.read(f'aud/{name}_voz.wav'); m, _ = sf.read(f'aud/{name}_mus.wav')
    voz = np.zeros(n); voz[:min(n, len(v))] = v[:n]
    mus = np.zeros(n); mus[:min(n, len(m))] = m[:n]; mus /= (np.max(np.abs(mus)) + 1e-9)
    g = np.full(n, 0.10); k = int(END0*SR); r = int(0.5*SR)
    g[k:] = np.concatenate([np.linspace(0.10, 0.38, min(r, n-k)), np.full(max(0, n-k-r), 0.38)])[:n-k]
    g[:int(0.4*SR)] = np.linspace(0.0, 0.10, int(0.4*SR))
    mix = voz + mus*g
    import sfx as SF
    for tt, nm, gg in FXO.sounds():
        x = SF.get(nm); i0 = int(tt*SR)
        if i0 < 0: x = x[-i0:]; i0 = 0
        j0 = min(n, i0+len(x))
        if i0 < n: mix[i0:j0] += x[:j0-i0]*gg*0.8
    fd = int(0.8*SR); mix[-fd:] *= np.linspace(1, 0, fd)
    mix = np.tanh(mix*1.05)/np.tanh(1.05)*0.97
    sf.write(f'aud/{name}.wav', mix, SR, subtype='PCM_16')

if __name__ == '__main__':
    import os; os.makedirs('aud', exist_ok=True); os.makedirs('saida', exist_ok=True); os.makedirs('previa', exist_ok=True)
    if len(sys.argv) > 2 and sys.argv[2] == 'previa':
        for t in [float(x) for x in sys.argv[3].split(',')]:
            frame(int(t*FPS)).resize((540, 960)).save(f'previa/{name}_{t:05.1f}.jpg', quality=85)
        print('caps', [' '.join(x[2] for x in c) for c in chunks]); print('END0', END0, 'DUR', round(DUR, 2)); sys.exit()
    audio()
    out = f"saida/{S['arquivo']}.mp4"
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-i', f'aud/{name}.wav', '-c:v', 'libx264', '-preset', 'slow', '-crf', '17', '-maxrate', '20M', '-bufsize', '40M', '-profile:v', 'high', '-tune', 'film', '-g', '60',
                          '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for i in range(int(DUR*FPS)):
        p.stdin.write(frame(i).tobytes())
    p.stdin.close(); p.wait()
    print('ok', out, round(DUR, 2), 's')
