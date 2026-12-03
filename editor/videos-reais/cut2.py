"""Corte SINCRONIZADO v3 (29/11/2026) — base: famagas-meta/gas-do-povo-videos/cut.py v2.
Escolhe uma tomada (palavras i0..i1), tira trechos (drops) e as pausas, sem cortar palavra.
Quadros e amostras saem do mesmo intervalo (tempo do contêiner) => voz x boca exata.
uso: python3 cut2.py NOME IMG_86xx i0 i1 [a-b ...]   (a-b = descartar palavras a..b)
saída: cut/NOME_voz.wav (48k), cut/NOME.wav (16k), cam/NOME/f%05d.jpg, cut/NOME.words.json, cut/NOME.json"""
import numpy as np, soundfile as sf, sys, json, subprocess, os, shutil, glob
name, v, i0, i1 = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
drops = [tuple(map(int, x.split('-'))) for x in sys.argv[5:]]
FPS = 30; SR = 48000
src = f'/mnt/user-data/uploads/{v}.MOV'
def st(sel):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', sel, '-show_entries', 'stream=start_time', '-of', 'csv=p=0', src],
                                capture_output=True, text=True).stdout.strip() or 0)
OFF = st('a') - st('v')

x, sr = sf.read(f'wav/{v}.wav')
hop = sr // 100; n = len(x) // hop
db = np.array([20*np.log10(np.sqrt(np.mean(x[i*hop:(i+1)*hop]**2))+1e-9) for i in range(n)])
db = np.convolve(db, np.ones(3)/3, mode='same')
floor = np.percentile(db, 5); quiet = db < floor + 13
D = json.load(open(f'tr/{v}.json'))
W = [[w['s'], w['e'], w['w'].strip()] for s in D for w in s['words']]
dropset = set(k for a, b in drops for k in range(a, b+1))
keepidx = [k for k in range(i0, i1+1) if k not in dropset]

def quietest(a, b):
    """ponto mais silencioso (10 ms) entre a e b"""
    ia, ib = max(0, int(a*100)), min(n-1, int(b*100))
    if ib <= ia: return (a+b)/2
    return (ia + int(np.argmin(db[ia:ib+1]))) / 100

# blocos contínuos de palavras mantidas
blocks = []; cur = [keepidx[0]]
for k in keepidx[1:]:
    if k == cur[-1] + 1: cur.append(k)
    else: blocks.append(cur); cur = [k]
blocks.append(cur)
keepA = []
for bl in blocks:
    a, b = bl[0], bl[-1]
    # início: logo antes da 1ª palavra, no ponto mais silencioso do vão anterior
    prev_end = W[a-1][1] if a > 0 else max(0, W[a][0]-0.6)
    s = quietest(max(prev_end, W[a][0]-0.45), W[a][0]+0.02) if a > 0 else max(0, W[a][0]-0.12)
    nxt = W[b+1][0] if b+1 < len(W) else n/100
    e = quietest(W[b][1]-0.02, min(nxt, W[b][1]+0.45))
    e = max(e, W[b][1] + 0.06)
    keepA.append([s, e])
# tira pausas pelo volume: piso local (janela de 3 s) + 12 dB, nunca acima de -38 dB; só pausa >= 0,40 s
from scipy.ndimage import percentile_filter
lfloor = percentile_filter(db, 10, size=301, mode='nearest')
quiet = (db < lfloor + 12) & (db < -38)
final = []
for s, e in keepA:
    i, ie = int(s*100), int(e*100); pos = s
    while i < ie:
        if quiet[i]:
            j = i
            while j < ie and quiet[j]: j += 1
            if (j - i) >= 40:
                ca, cb = i/100 + 0.14, j/100 - 0.08
                if ca > pos: final.append([pos, ca])
                pos = cb
            i = j
        else: i += 1
    if e > pos: final.append([pos, e])
final = [q for q in final if q[1] - q[0] > 0.04]

tmp = f'tmp_{name}'; shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-map', '0:v:0', '-vf', "hflip,fps=30,scale='if(gte(ih,2880),1620,1080)':'if(gte(ih,2880),2880,1920)':flags=lanczos", '-qmin', '1', '-q:v', '1', f'{tmp}/s%05d.jpg'], check=True)
NF = len(glob.glob(f'{tmp}/s*.jpg'))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-map', '0:a:0', '-ac', '1', '-ar', str(SR), f'{tmp}/a.wav'], check=True)
a_raw, _ = sf.read(f'{tmp}/a.wav')
aud = np.concatenate([np.zeros(int(round(OFF*SR))), a_raw])
keepV = []
for a, b in final:
    fa = int(round((a+OFF)*FPS)); fb = min(NF, int(round((b+OFF)*FPS)))
    if fb - fa >= 2: keepV.append([fa, fb])
keepV[0][0] = max(keepV[0][0], int(np.ceil(OFF*FPS)))
cam = f'cam/{name}'; shutil.rmtree(cam, ignore_errors=True); os.makedirs(cam)
out_a = []; k = 1; FADE = int(0.010*SR)
for fa, fb in keepV:
    for f in range(fa, fb):
        shutil.copyfile(f'{tmp}/s{f+1:05d}.jpg', f'{cam}/f{k:05d}.jpg'); k += 1
    L = int(round((fb-fa)*SR/FPS)); s0 = int(round(fa*SR/FPS))
    seg = aud[s0:s0+L].copy(); seg = np.pad(seg, (0, L - len(seg)))
    seg[:FADE] *= np.linspace(0, 1, FADE); seg[-FADE:] *= np.linspace(1, 0, FADE)
    out_a.append(seg)
voz = np.concatenate(out_a)
os.makedirs('cut', exist_ok=True)
sf.write(f'cut/{name}_voz.wav', voz, SR, subtype='PCM_24')
sf.write(f'cut/{name}.wav', voz[::3], 16000)
json.dump({'v': v, 'off': OFF, 'frames': keepV, 'keep': keepidx}, open(f'cut/{name}.json', 'w'))
def mp(t):
    f = (t + OFF) * FPS; acc = 0
    for fa, fb in keepV:
        if f < fa: return acc / FPS
        if f <= fb: return (acc + f - fa) / FPS
        acc += fb - fa
    return acc / FPS
json.dump([[round(mp(W[i][0]), 3), round(mp(W[i][1]), 3), W[i][2]] for i in keepidx], open(f'cut/{name}.words.json', 'w'), ensure_ascii=False)
print(f'{name} ({v}): off {OFF:.3f}s, {len(keepV)} trechos, {k-1} quadros = {(k-1)/FPS:.2f}s, áudio {len(voz)/SR:.2f}s')
shutil.rmtree(tmp)
