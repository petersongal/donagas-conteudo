"""Re-transcreve o áudio cortado para conferir que nenhuma palavra sumiu. uso: python3 check.py NOME [NOME...]"""
import sys, wave, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel("/home/claude/m/small", device="cpu", compute_type="int8", cpu_threads=2)
for name in sys.argv[1:]:
    w = wave.open(f'cut/{name}.wav'); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32)/32768
    segs, _ = m.transcribe(a, language='pt', beam_size=5)
    print('==', name, round(len(a)/16000, 1), 's'); print(' '.join(s.text.strip() for s in segs), flush=True)
