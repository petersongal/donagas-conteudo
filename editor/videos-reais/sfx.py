"""Efeitos sonoros sintetizados (base: famagas-meta/gas-do-povo-videos/audio.py)."""
import numpy as np
from scipy.signal import butter, sosfilt
SR = 48000
rng = np.random.default_rng(7)
def lp(x, f): return sosfilt(butter(2, f, 'lp', fs=SR, output='sos'), x)
def hp(x, f): return sosfilt(butter(2, f, 'hp', fs=SR, output='sos'), x)
def bp(x, lo, hi): return sosfilt(butter(2, [lo, hi], 'bp', fs=SR, output='sos'), x)
def whoosh(d=.35):
    n = int(d*SR); x = rng.standard_normal(n); t = np.arange(n)/SR
    f = np.linspace(400, 4000, n); y = np.zeros(n)
    for i in range(0, n, 1024): fc = f[i]; y[i:i+1024] = bp(x[i:i+1024], fc*0.6, min(fc*1.6, 20000))
    return y*np.sin(np.pi*t/d)**2*0.7
def pop():
    n = int(.12*SR); t = np.arange(n)/SR; f = 300+900*np.exp(-t*60)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*30)*0.8
def ding(f=1568):
    n = int(1.0*SR); t = np.arange(n)/SR
    x = np.sin(2*np.pi*f*t)+0.5*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*4)+0.25*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*8)
    return x*np.exp(-t*3.5)*0.4
def chime(): return ding(1319)+np.concatenate([np.zeros(int(.07*SR)), ding(1976)])[:SR]
def stamp():
    n = int(.3*SR); t = np.arange(n)/SR
    th = np.sin(2*np.pi*np.cumsum(90+120*np.exp(-t*40))/SR)*np.exp(-t*18)
    return (th + lp(rng.standard_normal(n), 2500)*np.exp(-t*40)*0.6)*0.9
def tick():
    n = int(.04*SR); t = np.arange(n)/SR; return np.sin(2*np.pi*2400*t)*np.exp(-t*120)*0.5
def cash():
    x = np.zeros(int(1.0*SR))
    for k in range(5): i = int(k*0.025*SR); s = tick(); x[i:i+len(s)] += s*0.6
    c = ding(2093)+ding(2637)*0.6; i = int(.12*SR); x[i:i+len(c)] += c[:len(x)-i]; return x
def riser(d=.6):
    n = int(d*SR); t = np.arange(n)/SR
    return hp(rng.standard_normal(n), 2000)*(t/d)**2*0.35 + np.sin(2*np.pi*np.cumsum(np.linspace(200, 1200, n))/SR)*(t/d)**2*0.12
def alarm():
    n = int(.6*SR); t = np.arange(n)/SR; f = np.where((t*6).astype(int) % 2 == 0, 880, 660)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*2)*0.25
def boing():
    n = int(.4*SR); t = np.arange(n)/SR; f = 180+260*np.sin(t*40)*np.exp(-t*8)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*7)*0.5
def notify(): return np.concatenate([ding(1760)[:int(.12*SR)], ding(2349)])*0.7
def buzz():
    n = int(.35*SR); t = np.arange(n)/SR; return lp(np.sign(np.sin(2*np.pi*110*t)), 1200)*np.exp(-t*5)*0.25
SFX = dict(whoosh=whoosh, pop=pop, ding=ding, chime=chime, stamp=stamp, tick=tick, cash=cash, riser=riser,
           alarm=alarm, boing=boing, notify=notify, buzz=buzz)
_cache = {}
def get(name):
    if name not in _cache: _cache[name] = SFX[name]()
    return _cache[name]
