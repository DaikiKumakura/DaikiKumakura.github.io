# 上田アトラクター x'' + 0.05x' + x^3 = 7.5 cos t の断面を計算し、色を塗るための型紙（透明度だけの絵）を src/assets に作る
#   python tools/fold.py
# 0 はホームの全体図、1〜6 は各ページの帯（横3:縦1）。周期を7等分した瞬間を順に使う
# BACK 周期前の x の位置で点を 60:25:15 に分け、a ベース、b サブ、c アクセントにする。top は最も密なところ
import numpy as np
from PIL import Image
K, B, S, T, P = .05, 7.5, 70, 2 * np.pi, 1400
ORBITS, BURN, KEEP, BACK = 60000, 30, 50, 2
h = T / S
def step(x, v, s):
    f = lambda x, v, t: B * np.cos(t) - K * v - x * x * x
    t = s * h; a = f(x, v, t); x2, v2 = x + h/2*v, v + h/2*a; b = f(x2, v2, t + h/2); x3, v3 = x + h/2*v2, v + h/2*b; c = f(x3, v3, t + h/2); x4, v4 = x + h*v3, v + h*c; d = f(x4, v4, t + h)
    return x + h/6*(v + 2*v2 + 2*v3 + v4), v + h/6*(a + 2*b + 2*c + d)
def sections(back=BACK):
    g = np.random.default_rng(5); x, v = g.uniform(1.6, 3.3, ORBITS), g.uniform(-4, 5, ORBITS); past, out = [], [[] for _ in range(7)]
    for c in range(BURN + KEEP):
        past = (past + [x])[-(back + 1):]
        for s in range(S):
            if c >= BURN and s % (S // 7) == 0: out[s // (S // 7)].append((x.astype('f4'), v.astype('f4'), past[0].astype('f4')))
            x, v = step(x, v, s)
    return [[np.concatenate(q) for q in zip(*o)] for o in out]
def grid(x, v, n=2 * P):  # 2倍で数えて半分に縮める
    lo, hi = [q.min() for q in (x, v)], [q.max() for q in (x, v)]; m = .02
    return (((v - hi[1]) / (lo[1] - hi[1]) * (1 - 2*m) + m) * n).astype(int) * n + (((x - lo[0]) / (hi[0] - lo[0]) * (1 - 2*m) + m) * n).astype(int)
def count(i, n=2 * P):
    d = np.bincount(i, minlength=n * n).reshape(n, n).astype(float); return d.reshape(P, 2, P, 2).sum((1, 3))
def tone(d, n): v = np.log1p(d * 3.6e6 / n * 1.1) / np.log(26); return np.clip(v, 0, 1)
def layers(p):
    x, v, was = p; i = grid(x, v); d = count(i); u = tone(d, len(x)); A = np.clip(u / .5, 0, 1) ** .9; top = np.clip((u - .72) / .28, 0, 1) * .85
    q = np.quantile(was, [.6, .85]); k = np.digitize(was, q); r = [count(i[k == j]) ** 3 for j in range(3)]; w = [A * q / np.maximum(sum(r), 1) for q in r]  # 3乗：混ざる所は多い色に寄せ、濁りを防ぐ
    return {'a': w[0] / np.maximum(1 - w[1] - w[2], 1e-6), 'b': w[1] / np.maximum(1 - w[2], 1e-6), 'c': w[2], 'top': top * .6 * (1 - r[2] / np.maximum(sum(r), 1))}  # 上に重ねて割合どおりになる濃さ
def crop(L):
    s = sum(L.values()); H = P // 3; w = np.linspace(.5, 1.2, P); y = max(range(0, P - H, 10), key=lambda y: (s[y:y + H] * w).sum()); return {k: a[y:y + H] for k, a in L.items()}
def save(a, name):
    z = np.full(a.shape + (4,), 255, 'uint8'); z[..., 3] = (np.clip(a, 0, 1) * 255).round(); Image.fromarray(z, 'RGBA').save(f'src/assets/{name}.webp', quality=50, alpha_quality=70, method=5)
if __name__ == '__main__':
    for n, p in enumerate(sections()):
        L = layers(p); L = crop(L) if n else L
        for k, a in L.items(): save(a, f'fold-{n}-{k}')
