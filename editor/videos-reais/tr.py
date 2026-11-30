import sys, json, glob, os
from faster_whisper import WhisperModel
import wave, numpy as np
m = WhisperModel("/home/claude/m/small", device="cpu", compute_type="int8", cpu_threads=2)
def load(p):
    w = wave.open(p); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32)/32768.0; return a
for w in sorted(glob.glob("wav/*.wav")):
    b = os.path.basename(w)[:-4]
    out = f"tr/{b}.json"
    if os.path.exists(out):
        continue
    segs, _ = m.transcribe(load(w), language="pt", word_timestamps=True, vad_filter=False, beam_size=5)
    data = []
    for s in segs:
        data.append({"start": s.start, "end": s.end, "text": s.text,
                     "words": [{"w": x.word, "s": x.start, "e": x.end, "p": x.probability} for x in s.words]})
    json.dump(data, open(out, "w"), ensure_ascii=False)
    print(b, flush=True)
