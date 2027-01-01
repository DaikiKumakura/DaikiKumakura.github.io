塩誘導性キナーゼ2（SIK2）に対して強い阻害薬でも、濃度が高ければSIK1やSIK3も阻害しうる。ECCOで報告されたNTX-147とNTX-856のヒト酵素ADP-Glo試験に基づいて、目標阻害と許容阻害を同時に満たす条件を簡単なモデルで比較した ([1](#ref-1))。

## 90%と10%を同時に満たせるか

遊離濃度を $C$ とし、各アイソフォームの阻害割合を $C^h/(C^h+K^h)$ と仮定する。$K$ はモデル上の半最大濃度、$h$ は共通のHill係数である。ここではポスター表1の丸め済みの見かけの阻害定数 $K_{i,app}$ を $K$ に代入する仮想計算とした。

SIK2を90%以上阻害する下限は $9^{1/h}K_2$。SIK1とSIK3を両方10%以下に抑える上限は $\min(K_1,K_3)/9^{1/h}$ になる。したがって、余裕がなくなる臨界点は、オフターゲットとSIK2の定数の比が $9^{2/h}$ に等しいところである。$h=1$ なら少なくとも81倍の比が要る。

| Compound | SIK2 potency parameter (nM) | Limiting off-target parameter (nM) | Model interval at \(h = 1\) (nM) | Critical h |
|---|---:|---:|---:|---:|
| NTX-147 | 2 | 240 (SIK3) | 18.0–26.7 | 0.918 |
| NTX-856 | 3 | 320 (SIK1) | 27.0–35.6 | 0.941 |

**表1.** ポスターの同一試験形式の丸め済み定数を使った仮想計算。臨界Hill係数では上下限が一致する。

## 選択性の順位と濃度域は同じ情報を持たない

NTX-147の上限はSIK3が、NTX-856ではSIK1が決める。Hill係数を0.8と置くと、両化合物で下限が上限を超え、条件を同時に満たす濃度はなくなる。逆に1.2なら、計算上の範囲はそれぞれ12.5〜38.5 nMと18.7〜51.3 nMに広がる。実際の傾きは今回の入力から推定していない。丸め済み定数から再計算したため、ポスター記載の選択性倍率と厳密に一致しない。

ここで扱ったのは報告された生化学定数を使った条件付きの範囲である。酵素試験の定数、細胞内遊離濃度、ヒトでの組織曝露は別々に確認する必要があり、この計算から投与量や臨床上の選択性を推定することはできない。

## データとコードの公開状況

[再現用ZIP](shared/sik2-selectivity-window/companion.zip)に丸め済みの入力値と計算コードがある。展開して `python analysis.py` を実行できる。

## 参照

1. <a id="ref-1"></a> Zhang, Y., Collis, L., Kumar, S., et al. (2026). *Selective SIK2 inhibition suppresses intestinal inflammation and promotes mucosal healing in models of colitis* [Poster P0115]. ECCO 2026. [https://www.nimbustx.com/wp-content/uploads/Zhang_SIK2-Pharmacology_ECCO-2026_Final.pdf#page=1](https://www.nimbustx.com/wp-content/uploads/Zhang_SIK2-Pharmacology_ECCO-2026_Final.pdf#page=1) [Poster, Table 1.]
