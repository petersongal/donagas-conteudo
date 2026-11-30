"""Confere voz x boca: atraso entre a voz do mp4 final e a voz do corte (deve ser <= 40 ms)."""
import sys, subprocess, numpy as np, soundfile as sf, json
from scipy.signal import correlate
for name in sys.argv[1:]:
    S = json.load(open('specs.json'))[name]
    subprocess.run(['ffmpeg','-v','error','-y','-i',f"saida/{S['arquivo']}.mp4",'-ac','1','-ar','16000','/tmp/f.wav'],check=True)
    a,_ = sf.read('/tmp/f.wav'); b,_ = sf.read(f'cut/{name}.wav')
    n = min(len(a), len(b), 16000*20); a=a[:n]-a[:n].mean(); b=b[:n]-b[:n].mean()
    c = correlate(a, b, mode='full', method='fft'); lag = (np.argmax(c) - (n-1))/16
    print(name, 'atraso voz', round(lag,1), 'ms', 'OK' if abs(lag) <= 40 else 'ERRO')
