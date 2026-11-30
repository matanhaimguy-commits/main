# v6 music bed, built from audio/v4/music.mp3 (ElevenLabs music_v1, nothing new generated):
# the uplifting bars (downbeat 55.61 to 75.60 s of the track) loop from 0.00 s so the bed is uplifting from the start
# (owner, v5), the track's own drop (48.92 s) lands on the brand reveal, and four bars (60.05 to 68.94 s) are taken out of
# the post-drop section so the track's resolved ending falls on the end card.
import json, os, subprocess
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); SR = 48000
EV = json.load(open(os.path.join(HERE, 'events.json')))
brand = EV['cues']['cuts'][7]; end = EV['duration']
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(HERE, '..', 'v4', 'music.mp3'), '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
m = np.frombuffer(raw, np.float32).reshape(-1, 2)
S = lambda a, b: m[int(a * SR):int(b * SR)]
def xjoin(parts, xf=0.06):
    n = int(xf * SR); out = parts[0].copy()
    for p in parts[1:]:
        r = np.linspace(0, 1, n, dtype=np.float32)[:, None]
        out = np.concatenate([out[:-n], out[-n:] * (1 - r) + p[:n] * r, p[n:]])
    return out
loop = S(55.61, 75.60)
pre = xjoin([loop, loop, loop])
pre = pre[-int((brand + 0.06) * SR):]                       # ends exactly at the brand cut (+ crossfade)
post = xjoin([S(48.92, 60.05), S(68.94, m.shape[0] / SR)])  # drop on the brand, 4 bars out
bed = xjoin([pre, post])
N = int(end * SR); out = np.zeros((N, 2), np.float32); out[:min(N, len(bed))] = bed[:N]
sf.write(os.path.join(HERE, 'music_v6.wav'), out, SR, subtype='PCM_24')
print(f'music_v6.wav {end:.2f} s; brand {brand:.2f} s; bed length {len(bed) / SR:.2f} s (ending hit lands {len(bed) / SR - end:+.2f} s vs film end)')
