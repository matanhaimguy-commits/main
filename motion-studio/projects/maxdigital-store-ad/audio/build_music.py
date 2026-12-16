# Music bed for the store-track ad, built from the explainer's ElevenLabs music_v1 track (music_src.mp3, nothing new
# generated): the uplifting bars (downbeat 55.61 to 75.60 s) loop from 0 s, the track's drop (48.92 s) lands on the brand
# reveal, and one bar (60.05 to 62.28 s) is repeated after the drop so the track's resolved ending falls near the end card.
import json, os, subprocess
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); SR = 48000
EV = json.load(open(os.path.join(HERE, 'events.json')))
brand = EV['cues']['cuts'][6]; end = EV['duration']
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(HERE, 'music_src.mp3'), '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
m = np.frombuffer(raw, np.float32).reshape(-1, 2)
S = lambda a, b: m[int(a * SR):int(b * SR)]
def xjoin(parts, xf=0.06):
    n = int(xf * SR); out = parts[0].copy()
    for p in parts[1:]:
        r = np.linspace(0, 1, n, dtype=np.float32)[:, None]
        out = np.concatenate([out[:-n], out[-n:] * (1 - r) + p[:n] * r, p[n:]])
    return out
loop = S(55.61, 75.60)
pre = xjoin([loop, loop, loop])[-int((brand + 0.06) * SR):]
post = xjoin([S(48.92, 62.28), S(60.05, m.shape[0] / SR)])
bed = xjoin([pre, post])
N = int(end * SR); out = np.zeros((N, 2), np.float32); out[:min(N, len(bed))] = bed[:N]
sf.write(os.path.join(HERE, 'music.wav'), out, SR, subtype='PCM_24')
print(f'music.wav {end:.2f} s; brand {brand:.2f} s; bed {len(bed) / SR:.2f} s ({len(bed) / SR - end:+.2f} s vs film end)')
