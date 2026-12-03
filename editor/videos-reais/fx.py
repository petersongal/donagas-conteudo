"""Camada dinâmica dos vídeos reais: figurinhas (ícones 3D), imagens, etiquetas, números grandes,
roleta girando, celular do app, câmera em círculo. Cada item entra com 'pop' e efeito sonoro.
Item: dict(t0, t1, k=tipo, ...). Tipos: ico, img, pill, big, row, pip, wheel, phone."""
import math, re, numpy as np
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H = 1080, 1920
AST = '/home/claude/v/ast/'
FONTS = '/home/claude/v/fonts/'

def ease_out_back(x):
    x = min(1, max(0, x)); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3*(x-1)**3 + c1*(x-1)**2
def ease(x): x = min(1, max(0, x)); return 1 - (1-x)**3

class FX:
    def __init__(self, items, dona, font):
        self.items = items; self.dona = dona; self.font = font
        self.COR = (255, 71, 163) if dona else (247, 213, 42)
        self.COR2 = (23, 18, 118) if dona else (10, 42, 102)
        self.ACC = (255, 71, 163) if dona else (27, 95, 170)
        self.cache = {}

    # ---------- utilidades ----------
    def F(self, s): return ImageFont.truetype(self.font, s)
    @lru_cache(maxsize=128)
    def asset(self, name, h):
        p = AST + ('png/' + name + '.png' if '/' not in name and not name.endswith(('.png', '.webp')) else name)
        im = Image.open(p).convert('RGBA'); bb = im.getbbox(); im = im.crop(bb)
        r = h / im.height; return im.resize((max(1, int(im.width*r)), int(h)), Image.LANCZOS)
    def shadow(self, im, r=14, a=0.45, dy=10):
        al = im.split()[3].filter(ImageFilter.GaussianBlur(r))
        sh = Image.new('RGBA', (im.width+4*r, im.height+4*r+dy), (0, 0, 0, 0))
        blk = Image.new('RGBA', im.size, (0, 0, 0, 255)); blk.putalpha(al.point(lambda v: int(v*a)))
        sh.alpha_composite(blk, (2*r, 2*r+dy)); sh.alpha_composite(im, (2*r, 2*r)); return sh
    def text(self, s, size, fill, stroke=0, sfill=(0, 0, 0), maxw=960):
        f = self.F(size)
        while f.getlength(s) > maxw and size > 30: size -= 3; f = self.F(size)
        bb = f.getbbox(s, stroke_width=stroke)
        im = Image.new('RGBA', (bb[2]-bb[0]+8, bb[3]-bb[1]+8), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((4-bb[0], 4-bb[1]), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=sfill); return im
    def pill(self, s, size=54, bg=None, fg=(255, 255, 255), padx=34, pady=18, r=None):
        bg = bg or self.COR2; ti = self.text(s, size, fg)
        w, h = ti.width + 2*padx, ti.height + 2*pady
        im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); ImageDraw.Draw(im).rounded_rectangle((0, 0, w-1, h-1), r or h//2, fill=bg)
        im.alpha_composite(ti, (padx, pady)); return im
    def card(self, inner, pad=26, bg=(255, 255, 255, 255), r=44):
        w, h = inner.width + 2*pad, inner.height + 2*pad
        im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); ImageDraw.Draw(im).rounded_rectangle((0, 0, w-1, h-1), r, fill=bg)
        im.alpha_composite(inner, (pad, pad)); return im
    def stack(self, top, bottom, gap=-18):
        w = max(top.width, bottom.width); h = top.height + bottom.height + gap
        im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); im.alpha_composite(top, ((w-top.width)//2, 0))
        im.alpha_composite(bottom, ((w-bottom.width)//2, top.height + gap)); return im

    # ---------- construção (uma vez por item) ----------
    def build(self, it):
        key = id(it)
        if key in self.cache: return self.cache[key]
        k = it['k']; im = None
        if k == 'ico':
            ic = self.asset(it['i'], it.get('s', 250))
            im = self.card(ic) if it.get('card', True) else ic
            if it.get('label'): im = self.stack(im, self.pill(it['label'], it.get('lfs', 46), bg=it.get('lbg')), -14)
        elif k == 'img':
            im = self.asset(it['src'], it.get('h', 420))
            if it.get('rot'): im = im.rotate(it['rot'], resample=Image.BICUBIC, expand=True)
            if it.get('label'): im = self.stack(im, self.pill(it['label'], it.get('lfs', 46), bg=it.get('lbg')), -10)
        elif k == 'pill':
            im = self.pill(it['txt'], it.get('fs', 58), bg=it.get('bg', self.COR2 if it.get('dark', True) else self.COR),
                           fg=it.get('fg', self.COR if not self.dona else (255, 255, 255)))
            if it.get('icon'):
                ic = self.asset(it['icon'], im.height + 30); w = ic.width + im.width - 10
                c = Image.new('RGBA', (w, max(ic.height, im.height)), (0, 0, 0, 0))
                c.alpha_composite(im, (ic.width - 30, (c.height-im.height)//2)); c.alpha_composite(ic, (0, (c.height-ic.height)//2)); im = c
        elif k == 'big':
            im = self.text(it['txt'], it.get('fs', 230), it.get('fill', self.COR), stroke=16, sfill=it.get('sfill', self.COR2))
            if it.get('sub'): im = self.stack(im, self.pill(it['sub'], it.get('sfs', 48)), -6)
        elif k == 'row':
            parts = []
            for nm in it['srcs']:
                a = self.asset(nm, it.get('h', 230)); parts.append(self.card(a, pad=18, r=34) if it.get('card') else a)
            it['_parts'] = parts
            w = sum(p.width for p in parts) + 20*(len(parts)-1); im = Image.new('RGBA', (w, max(p.height for p in parts)), (0, 0, 0, 0))
        if im is not None and k not in ('row', 'img'): im = im.rotate(it.get('rot', 0), resample=Image.BICUBIC, expand=True) if it.get('rot') else im
        if im is not None and it.get('shadow', True) and k != 'row': im = self.shadow(im)
        self.cache[key] = im; return im

    def place(self, im, it):
        side = it.get('side', 'c'); y = it.get('y', 420)
        if 'x' in it: x = it['x']
        elif side == 'l': x = 20
        elif side == 'r': x = W - im.width - 20
        else: x = (W - im.width)//2
        return x, y

    # ---------- desenho por quadro ----------
    def pip_active(self, t):
        return next((it for it in self.items if it['k'] == 'pip' and it['t0'] <= t < it['t1']), None)

    def draw_pip(self, it, t, camimg):
        bg = Image.new('RGBA', (W, H), (it.get('bg') or self.ACC) + (255,))
        if it.get('photo'):
            ph = Image.open(it['photo'] if it['photo'].startswith('/') else AST + it['photo']).convert('RGB')
            r = max(W/ph.width, H/ph.height); ph = ph.resize((int(ph.width*r)+2, int(ph.height*r)+2))
            ox = (ph.width-W)//2; oy = (ph.height-H)//2; ph = ph.crop((ox, oy, ox+W, oy+H))
            z = 1 + 0.06*(t - it['t0'])/(it['t1'] - it['t0'])
            ph = ph.resize((int(W*z), int(H*z))).crop((int(W*(z-1)/2), int(H*(z-1)/2), int(W*(z-1)/2)+W, int(H*(z-1)/2)+H))
            bg = ph.convert('RGBA'); dark = Image.new('RGBA', (W, H), (0, 0, 0, 70)); bg.alpha_composite(dark)
        else:
            lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
            for x in range(-H, W, 110): d.line([(x, 0), (x+H, H)], fill=(255, 255, 255, 20), width=30)
            bg.alpha_composite(lay)
        # câmera em círculo
        R = it.get('r', 230); cx, cy = it.get('cx', W//2), it.get('cy', 1560)
        k = ease_out_back((t - it['t0'])/0.3) if t - it['t0'] < 0.3 else 1
        out = 1 - ease((t - (it['t1']-0.15))/0.15) if t > it['t1'] - 0.15 else 1
        rr = max(8, int(R*min(k, 1.15)*(0.7+0.3*out)))
        f = camimg.width / W; s = int(900*f); cxs, cys = int(540*f), int(800*f)
        crop = camimg.crop((cxs - s//2, cys - s//2, cxs + s//2, cys + s//2)).resize((2*rr, 2*rr), Image.LANCZOS)
        m = Image.new('L', (2*rr, 2*rr), 0); ImageDraw.Draw(m).ellipse((0, 0, 2*rr-1, 2*rr-1), fill=255)
        ring = Image.new('RGBA', (2*rr+24, 2*rr+24), (0, 0, 0, 0)); ImageDraw.Draw(ring).ellipse((0, 0, 2*rr+23, 2*rr+23), fill=(255, 255, 255, 255))
        bg.alpha_composite(self.shadow(ring, 12, 0.35), (cx-rr-12-24, cy-rr-12-24))
        c = crop.convert('RGBA'); c.putalpha(m); bg.alpha_composite(c, (cx-rr, cy-rr))
        return bg

    def wheel(self, it, t):
        vals = it.get('vals', ['10', '12', '15', '20', '25', '10', '12', '15'])
        R = it.get('R', 330); n = len(vals)
        key = ('wheel', id(it))
        if key not in self.cache:
            S = 2*R + 40; im = Image.new('RGBA', (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
            d.ellipse((0, 0, S-1, S-1), fill=self.COR2)
            cols = [(255, 71, 163), (255, 255, 255), (255, 179, 217), (247, 213, 42)]
            f = self.F(int(R*0.2))
            for i in range(n):
                a0 = -90 + i*360/n - 180/n; d.pieslice((20, 20, S-21, S-21), a0, a0 + 360/n, fill=cols[i % len(cols)], outline=self.COR2, width=6)
            for i, v in enumerate(vals):
                ang = math.radians(-90 + i*360/n); tx = S/2 + math.cos(ang)*R*0.66; ty = S/2 + math.sin(ang)*R*0.66
                ti = self.text('R$' + v, int(R*0.17), self.COR2).rotate(-(i*360/n), expand=True, resample=Image.BICUBIC)
                im.alpha_composite(ti, (int(tx - ti.width/2), int(ty - ti.height/2)))
            d.ellipse((S/2-46, S/2-46, S/2+46, S/2+46), fill=self.COR2); d.ellipse((S/2-26, S/2-26, S/2+26, S/2+26), fill=(255, 255, 255))
            self.cache[key] = im
        base = self.cache[key]
        land = it.get('land', 2); spin = it.get('spin', 2.6); turns = it.get('turns', 4)
        p = min(1, max(0, (t - it['t0'])/spin)); p = 1 - (1-p)**3
        ang = (turns*360 + land*360/n) * p
        im = base.rotate(ang, resample=Image.BICUBIC)
        # ponteiro
        S = im.width; out = Image.new('RGBA', (S, S + 60), (0, 0, 0, 0)); out.alpha_composite(im, (0, 50))
        d = ImageDraw.Draw(out); d.polygon([(S/2-38, 0), (S/2+38, 0), (S/2, 90)], fill=(247, 213, 42), outline=self.COR2, width=6)
        return out

    def phone(self, it, t):
        key = ('phone', id(it))
        if key not in self.cache:
            w, h = 470, 900; SC = 0.78; im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
            d.rounded_rectangle((0, 0, w-1, h-1), 70, fill=(20, 20, 28)); d.rounded_rectangle((18, 18, w-19, h-19), 56, fill=(255, 255, 255))
            d.rounded_rectangle((18, 18, w-19, 190), 56, fill=(255, 71, 163)); d.rectangle((18, 120, w-19, 190), fill=(255, 71, 163))
            lg = Image.open('/home/claude/petersongal/donagas-conteudo/marca/assets/Logos/logo-horizontal-branco.png').convert('RGBA'); lg.thumbnail((300, 80))
            im.alpha_composite(lg, ((w-lg.width)//2, 80))
            f = self.F(30); fs = self.F(24)
            d.text((44, 215), 'Escolha sua revenda', font=f, fill=(23, 18, 118))
            for i, (nm, mk) in enumerate([('Revenda 1', 'Marca A'), ('Revenda 2', 'Marca B'), ('Revenda 3', 'Marca C')]):
                y = 270 + i*150; d.rounded_rectangle((40, y, w-41, y+128), 26, fill=(255, 227, 241))
                d.ellipse((60, y+24, 140, y+104), fill=(255, 71, 163)); d.text((160, y+28), nm, font=f, fill=(23, 18, 118))
                d.text((160, y+70), mk + ' · P13', font=fs, fill=(194, 24, 107))
                d.rounded_rectangle((w-150, y+40, w-60, y+88), 24, fill=(23, 18, 118)); d.text((w-136, y+50), 'Pedir', font=fs, fill=(255, 255, 255))
            d.rounded_rectangle((40, 740, w-41, 820), 40, fill=(255, 71, 163))
            ti = self.text('Compare e peça', 34, (255, 255, 255)); im.alpha_composite(ti, ((w-ti.width)//2, 780 - ti.height//2))
            d.text((w//2 - 80, 840), 'imagem ilustrativa', font=self.F(20), fill=(150, 150, 160))
            im = im.resize((int(w*SC), int(h*SC)), Image.LANCZOS)
            self.cache[key] = self.shadow(im, 20, 0.4)
        return self.cache[key]

    def draw(self, im, t):
        sfx = []
        for it in self.items:
            if it['k'] == 'pip' or not (it['t0'] <= t < it['t1']): continue
            dt = t - it['t0']; rem = it['t1'] - t
            if it['k'] == 'wheel': g = self.wheel(it, t)
            elif it['k'] == 'phone': g = self.phone(it, t)
            elif it['k'] == 'row':
                self.build(it); parts = it['_parts']; x0 = (W - (sum(p.width for p in parts) + 20*(len(parts)-1)))//2; x = x0
                for j, p in enumerate(parts):
                    kk = ease_out_back((dt - j*it.get('stag', 0.18))/0.28)
                    if kk > 0.02:
                        q = p.resize((max(1, int(p.width*kk)), max(1, int(p.height*kk))))
                        bob = int(6*math.sin((t*3 + j)*2))
                        im.alpha_composite(self.shadow(q, 10, 0.35), (int(x + p.width/2 - q.width/2) - 20, int(it.get('y', 500) + p.height - q.height) - 20 + bob))
                    x += p.width + 20
                continue
            else: g = self.build(it)
            # entrada / saída
            k = ease_out_back(dt/0.28); out = ease(rem/0.16) if rem < 0.16 else 1
            s = max(0.05, k*out) if it['k'] != 'wheel' else max(0.05, min(1, ease(dt/0.25))*out)
            bob = 0 if it['k'] in ('wheel', 'phone', 'big') else int(7*math.sin(t*5 + it['t0']))
            if it['k'] == 'big': s *= 1 + 0.04*math.sin(dt*9)
            gg = g if abs(s-1) < 0.01 else g.resize((max(1, int(g.width*s)), max(1, int(g.height*s))))
            x, y = self.place(g, it)
            im.alpha_composite(gg, (int(x + g.width/2 - gg.width/2), int(y + g.height/2 - gg.height/2) + bob))
        return im

    def sounds(self):
        out = []
        D = {'ico': [('pop', 0, .45)], 'img': [('whoosh', -0.05, .3), ('pop', 0.05, .4)], 'pill': [('whoosh', 0, .3)],
             'big': [('whoosh', -0.1, .3), ('ding', 0.05, .35)], 'pip': [('whoosh', 0, .4)], 'phone': [('whoosh', 0, .35), ('notify', 0.3, .3)],
             'wheel': [], 'row': []}
        for it in self.items:
            for nm, dt, g in it.get('sfx', D.get(it['k'], [])): out.append((it['t0'] + dt, nm, g))
            if it['k'] == 'row':
                for j in range(len(it['srcs'])): out.append((it['t0'] + j*it.get('stag', 0.18), 'pop', .4))
            if it['k'] == 'wheel':
                spin = it.get('spin', 2.6); tt = 0.0
                while tt < spin:  # ticks desacelerando
                    out.append((it['t0'] + tt, 'tick', .35)); tt += 0.05 + 0.25*(tt/spin)**2
                out.append((it['t0'] + spin, 'cash', .5))
        return out
