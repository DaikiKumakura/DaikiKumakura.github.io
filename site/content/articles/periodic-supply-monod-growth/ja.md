**QOI: 同じ平均の栄養濃度なら、培地を一定にするより周期的に変動させると増殖は遅くなるか。遅くなる条件は何か。**

**COU: 変動する供給の下での増殖の比較に、平均濃度だけで足りるかどうかを判断する材料にする。結論は理論上の条件であり、特定の菌株や薬の予測には使わない。**

QOI（question of interest）は本稿が答える問い、COU（context of use）は答えの使い道である。

**答え：増殖率を $u$ に保つのに必要な供給の速度 $g(u)$ が凸なら、周期的な供給の長期増殖率は、同じ平均の一定供給を超えない。** $g$ が凸であることは、供給に対する定常状態の増殖率 $\varphi=g^{-1}$ が凹である（供給を増やすほど増え方が鈍る）ことと同じである。逆に、$g$ が凹になる区間（$\varphi$ が低い供給の側で凸になる、しきい値のような応答）があれば、その区間に対応する2水準の供給を等時間ずつゆっくり切り替えるだけで、一定供給を上回る例ができる。前者は Jensen の不等式の帰結で、後者はその条件が必要でもあることを示す。

前提は、決定論的なモデルで、供給 $S(t)$ は有界な周期関数として外から与え、菌は栄養を消費せず、密度依存もなく、菌体は指数増殖することである。$g$ は $C^1$ 級で、凸性の議論には $C^2$ 級を使う。数値は、輸送体のモデル $g(u)=(bu+u^2)/(M-u)$（結合・解離と、成長による希釈を想定した形）の $b/M=0.5$、平均供給 $\bar s=1$、相対振幅 $\alpha=0.8$ の例と、人工的な凸でない例（$g(u)=cu/(1+u/k)+Bu^2/(M-u)$）に限った値である。輸送体のモデルは常に凸で、周期 $10/M$ の矩形波では、長期増殖率が一定供給より 12.9% 低かった。凸でない例で、2水準（0.005 と 0.08）を周期 $1000/M$ で切り替えると 8.7% 高かった。損失の大きさは増殖率の分散を使って両側から評価できるが、上限は緩い場合がある。

記号：$S(t)$ は外から与える栄養の供給（濃度）、$a$ は濃度を速度に換算する係数、$s=aS$ は換算後の供給（1/時間）である。以下、$S$ と $s$ はどちらも「供給」と呼び、区別が要るときは記号で示す。$u$ は比増殖率（1/時間）、$M$ は $u$ の上限、$g(u)$ は増殖率を $u$ に保つのに必要な供給の速度（$s$ と同じ次元）、$\varphi=g^{-1}$ は供給に対する定常状態の増殖率、$X$ は菌体量（任意の単位）、$\bar S$ は $S$ の周期平均、$\lambda$ は長期増殖率である。数値計算では時間を $1/M$ を単位として測る。相対振幅 $\alpha$ は、供給が $\bar s(1\pm\alpha)$ の間を動くことを表す（矩形波は2水準、正弦波は最大と最小）。

## 背景と目的

微生物の増殖率は、培地の栄養濃度に対して飽和する形で書かれる ([1](#ref-1))。実際の培養では濃度が時間とともに変わるので、同じ平均濃度でも、一定の場合と変動する場合で増殖が違えば、平均濃度だけでは比較できない。差の向きは、応答関数の曲がり方で決まる。応答関数が凹なら、変動は平均の応答を下げる。この性質は Jensen の不等式 ([2](#ref-2)) の帰結で、環境の変動の効果を予測する一般的な議論として生態学に紹介されている ([3](#ref-3))。

競争の理論では、競争排除と、変動する環境での種の多様性の維持機構について古典的な文献がある ([4](#ref-4), [5](#ref-5))。連続培養（ケモスタット）の理論は単行本にまとめられている ([6](#ref-6))。細胞内の化学反応のモデルから細菌の増殖則を導く研究 ([7](#ref-7))、制約に基づく枠組みで増殖則を論じた研究 ([8](#ref-8))、周期 30 秒から 60 分の栄養変動の下で大腸菌の増殖を測った実験 ([9](#ref-9))、貯蔵型の Droop モデルの周期強制の理論 ([10](#ref-10)) もある。確認した範囲は、書誌データだけ（参照 1, 2, 4, 5, 7, 10）と、要約まで（参照 3, 6, 8, 9）で、全文は確認しておらず、体系的な文献調査もしていない。確認した範囲では、増殖率そのものを状態に持つ最小のモデルで、周期入力の下の長期増殖率を、存在・一意性・吸引から損失の大きさまで一箇所にまとめた資料は確認できなかった。ただし個々の要素は標準的な手法で、本稿は新規の理論的貢献を主張しない。

本稿の目的は、凹性または凸性の議論が、増殖率が遅れを持って供給に追随するモデルでも成り立つ条件を、証明と、直接積分による数値計算で確かめることにある。

## 問題設定

扱うモデルは、菌体量 $X$、比増殖率 $u$、外から与える供給 $S(t)$ の三つで書く。

$$\frac{dX}{dt}=uX,\qquad \frac{du}{dt}=(M-u)\bigl(aS(t)-g(u)\bigr),\qquad 0\le u<M \tag{1}$$

$M$（1/時間）は $u$ の上限、$a$ は濃度 $S$ を速度（1/時間）に換算する係数、$g(u)$（1/時間）は増殖率を $u$ に保つのに必要な供給の速度である。$S$ は外から与える時間関数で、菌は栄養を消費しない。消費による帰還と密度依存は扱わず、$X$ は指数的に増え続ける。

具体例として、輸送体が基質と結合して増殖に使われる反応を考え、$u$ の式が $u'=aS(M-u)-bu-u^2$（$b>0$ は解離と触媒の速度の和）になるモデルを使う。これは式 (1) の $g(u)=(bu+u^2)/(M-u)$ に当たる。$u^2$ の項を除くと定常状態は $u=Ms/(s+b)$（$s=aS$）の Monod 型になり、$u^2$ の項は成長による希釈に当たると解釈できる。この項を含めても $g$ は凸で、供給に対する定常増殖率 $\varphi$ は凹で飽和する。この形は本稿のモデルの定義として与え、質量作用則からの導出は本稿では扱わない。以下の証明が使う $g$ の性質は、後の仮定に挙げたものだけである。

一定の供給 $S\equiv\bar S$ では、$g(u)=a\bar S$ の根 $u_c=g^{-1}(a\bar S)$ が安定な平衡点で、長期増殖率は $u_c$ である。周期 $\omega$ の供給 $S(t)$ に対する長期増殖率は

$$\lambda=\lim_{t\to\infty}\frac{1}{t}\log\frac{X(t)}{X(0)}$$

で定義する。比較するのは、同じ周期平均 $\bar S=\omega^{-1}\int_0^{\omega}S\,dt$ を持つ供給の下での $\lambda$ と $u_c$ である。同じ平均濃度の比較であり、供給した栄養の総量を揃える比較は、物質収支が要る別の問題で、本稿では扱わない。

数値計算は $M=1$ の無次元形で行う。時間を $1/M$ の単位で測り、$u$、$g$、$aS$ を $M$ で割れば、式 (1) は $M=1$ の同じ形になる。

## 仮定と定義

仮定を次の三つに絞る。

- A1：$S:[0,\infty)\to[0,\infty)$ は有界で区分的に連続な $\omega$ 周期関数、$a>0$。
- A2：$g:[0,M)\to[0,\infty)$ は $C^1$ 級で、$g(0)=0$、$g'>0$、$u\uparrow M$ で $g(u)\to\infty$。凸性や分散の評価を使う箇所では $C^2$ 級とする。
- A3：初期値は $u(0)\in[0,M)$、$X(0)>0$。

$v=-\log(1-u/M)\in[0,\infty)$ とおくと $u=M(1-e^{-v})$ で、式 (1) は次のスカラーの式になる。

$$\frac{dv}{dt}=aS(t)-G(v),\qquad G(v)=g\bigl(M(1-e^{-v})\bigr) \tag{2}$$

$G$ は $G(0)=0$、$G'(v)=Me^{-v}g'(u)>0$、$G(v)\to\infty$ を満たす。$S_{\max}=\sup S$ に対し、$G(V)=aS_{\max}$ を満たす $V$ をとる（$S_{\max}=0$ なら $V=0$）。$V_0=\max(v(0),V)$ に対し、$m_0=\min_{[0,V_0]}G'$ と書く。$G'$ は連続で正なので $m_0>0$ である。$V_0=V$ のときは $m_0$ を $m$ と書く。また $\varphi(s)=g^{-1}(s)$ を、供給 $s=aS$ に対する定常状態の増殖率とする。

## 導出

### 周期解の存在・一意性・吸引

**命題1.** A1〜A3 の下で、式 (2) の解は全時刻で存在して $[0,V_0]$ に留まる。$[0,V]$ に値を持つ $\omega$ 周期解 $v^*$ がただ一つ存在し、それは $v\ge 0$ のただ一つの周期解である。任意の初期値 $v(0)$ からの解は
$$|v(t)-v^*(t)|\le e^{-m_0t}\,|v(0)-v^*(0)|$$
を満たす。

*証明.* $v=0$ で $v'=aS\ge0$ なので、$v\ge0$ は保たれる。$v>V$ なら $G(v)>aS_{\max}\ge aS$ で $v'<0$ だから、$[0,V_0]$ は保たれる。有界なので解は全時刻で存在し、$G$ が $C^1$ 級で局所リプシッツなので解は一意である。2つの解 $v_1,v_2$ の差は $(v_1-v_2)'=-c(t)(v_1-v_2)$ を満たす。ここで $c(t)=\int_0^1G'(\theta v_1+(1-\theta)v_2)\,d\theta\ge m_0$ である。よって $|v_1-v_2|$ は $e^{-m_0t}$ 以下の割合で減る。周期写像 $P(v_0)=v(\omega;v_0)$ は $[0,V]$ をそれ自身に写し、リプシッツ定数は $e^{-m\omega}<1$ なので、Banach の不動点定理によりただ一つの不動点 $v^*(0)$ を持ち、これが周期解を与える。他の周期解 $v_p$ があれば $|v_p-v^*|\to0$ で、両者とも周期関数なので一致する。$\square$

### 長期増殖率と周期平均の恒等式

$u=M(1-e^{-v})$ は $v$ に対して $M$-リプシッツなので、$|u(t)-u^*(t)|\le M|v(t)-v^*(t)|$ は指数的に減る。したがって任意の初期値で、$X$ の対数の増え方は $\int_0^tu\,ds$ で、これは $\int_0^tu^*\,ds$ と有界な差しか持たない。

**命題2.** 長期増殖率は初期値によらず $\lambda=\bar u^*:=\omega^{-1}\int_0^\omega u^*dt$ で、周期解に沿って

$$a\bar S=\overline{g(u^*)} \tag{3}$$

が成り立つ（上線は周期平均）。

*証明.* 前段から $\lambda=\bar u^*$ である。式 (2) の $v^*$ を1周期で積分すると $v^*(\omega)=v^*(0)$ なので $0=\int_0^\omega(aS-G(v^*))\,dt=\omega a\bar S-\int_0^\omega g(u^*)\,dt$ になる。$\square$

### 凸な $g$ では周期供給は遅い

**定理3.** $g$ が凸なら、すべての周期供給で $\lambda\le u_c$ である。等号は、$g$ が $u^*$ の値域 $[u_{\min},u_{\max}]$ 上でアフィンであることと同値である。$g$ が狭義凸なら、$S$ がほとんど至るところ一定である場合を除き、$\lambda<u_c$ である。

*証明.* 式 (3) と Jensen の不等式から $g(\lambda)=g(\bar u^*)\le\overline{g(u^*)}=a\bar S=g(u_c)$ である。$g$ は増加関数なので $\lambda\le u_c$。Jensen の不等式の等号条件は、凸関数が値域上でアフィンであること。狭義凸なら等号は $u^*$ が定数のときに限る。このとき $v^*$ も定数で、式 (2) から $aS(t)=G(v^*)$ がほとんど至るところ成り立つので、$S$ はほとんど至るところ一定である。$\square$

### 凸でない $g$ の反例

$\varphi=g^{-1}$ は、$g$ が凹な範囲で凸になる。$\varphi'=1/g'$ より $\varphi''=-g''/g'^3$ だからである。$\varphi$ が凸な範囲で、2水準の供給をゆっくり切り替えると、増殖率は一定供給を超える。次の命題は、この切替の遅い極限の誤差を明示する。

**命題4.** $S$ が、半周期 $\omega/2$ ずつ $s_2=aS_2$ と $s_1=aS_1$（$0\le s_1<s_2$）をとる矩形波とする。$V=G^{-1}(s_2)$、$m=\min_{[0,V]}G'$ とおくと

$$\Bigl|\lambda-\tfrac12\bigl(\varphi(s_1)+\varphi(s_2)\bigr)\Bigr|\le\frac{2MV}{m\,\omega} \tag{4}$$

である。

*証明.* 一定の $s_i$ をとる半周期では、$v_i=G^{-1}(s_i)$ に対し $w=v-v_i$ が $w'=-(G(v)-G(v_i))$ を満たす。$v^*$ と $v_i$ は $[0,V]$ にあるので $|w(0)|\le V$ で、命題1と同じ議論で $|w(t)|\le Ve^{-mt}$ である。よって半周期の間 $\int|u^*-u_i|\,dt\le M\int|w|\,dt\le MV/m$ で、$u_i=M(1-e^{-v_i})=\varphi(s_i)$ である。2つの半周期を合わせると $|\int_0^\omega u^*dt-\tfrac{\omega}{2}(u_1+u_2)|\le2MV/m$ で、$\omega$ で割れば式 (4) になる。$\square$

**系5.** $g\in C^2$ とする。$g''(u_0)<0$ となる $u_0\in(0,M)$ があれば、$\lambda>u_c$ となる周期的な2水準の供給が存在する。したがって、$g$ が $C^2$ 級のとき、「すべての周期供給で $\lambda\le u_c$」は $g$ が凸であることと同値である。

*証明.* $s_0=g(u_0)>0$ とおく。$\varphi''(s_0)=-g''(u_0)/g'(u_0)^3>0$ だから、ある $\delta\in(0,s_0)$ で $\varphi$ は $[s_0-\delta,s_0+\delta]$ 上で狭義凸である。$s_1=s_0-\delta$、$s_2=s_0+\delta$ ととれば、$\Delta=\tfrac12(\varphi(s_1)+\varphi(s_2))-\varphi(s_0)>0$ で、一定供給の平均 $(s_1+s_2)/2=s_0$ に対する $u_c=\varphi(s_0)$ である。式 (4) より、$\omega>2MV/(m\Delta)$ のとき $\lambda\ge\tfrac12(\varphi(s_1)+\varphi(s_2))-2MV/(m\omega)>u_c$ になる。逆向きは定理3である。$\square$

### 損失の大きさの評価

$g\in C^2$ とし、周期解の値域 $[u_{\min},u_{\max}]$ 上で $0\le\kappa_1\le g''\le\kappa_2$、$0<\gamma_1\le g'\le\gamma_2$ とする。$\mathrm{Var}(u^*)=\overline{(u^*-\bar u^*)^2}$ を周期解の分散とする。

**命題6.**

$$\frac{\kappa_1}{2\gamma_2}\,\mathrm{Var}(u^*)\le u_c-\lambda\le\frac{\kappa_2}{2\gamma_1}\,\mathrm{Var}(u^*) \tag{5}$$

*証明.* Taylor の定理から $g(u)-g(\bar u^*)-g'(\bar u^*)(u-\bar u^*)\in[\tfrac{\kappa_1}{2},\tfrac{\kappa_2}{2}](u-\bar u^*)^2$ である。周期平均をとると線形項が消え、$D:=\overline{g(u^*)}-g(\lambda)\in[\tfrac{\kappa_1}{2},\tfrac{\kappa_2}{2}]\mathrm{Var}(u^*)$ になる。式 (3) から $D=g(u_c)-g(\lambda)$ であり、$\kappa_1\ge0$ より $D\ge0$ である。$g(u_{\min})\le\overline{g(u^*)}=g(u_c)\le g(u_{\max})$ より $u_c$ も値域に入るので、平均値の定理から $D/\gamma_2\le u_c-\lambda\le D/\gamma_1$ である。$\square$

### 輸送体モデルの厳密な式

$g(u)=(bu+u^2)/(M-u)$ は $A=M^2+bM$ とおくと $g(u)=A/(M-u)-(2M+b)+(M-u)$ と書ける。$g'(u)=A/(M-u)^2-1$、$g''(u)=2A/(M-u)^3>0$ で、$g'(0)=b/M>0$ である。$g$ は $[0,M)$ で狭義凸で、A2 を満たす。$g'$ と $g''$ は増加関数なので、式 (5) の定数は値域の端点で決まる（$\kappa_1=g''(u_{\min})$、$\kappa_2=g''(u_{\max})$、$\gamma_1=g'(u_{\min})$、$\gamma_2=g'(u_{\max})$）。

**命題7.** 輸送体モデルでは、$w=M-u^*$ として

$$D=\overline{g(u^*)}-g(\lambda)=A\Bigl(\overline{\tfrac1w}-\tfrac{1}{\bar w}\Bigr)\ge0,\qquad u_c-\lambda=\frac{D}{g'(\xi)} \tag{6}$$

である（$\xi$ は $\lambda$ と $u_c$ の間の点）。

*証明.* $g$ の分解から、$A/(M-u)$ の項だけが非線形で、$(M-u)$ の項は周期平均を保つ。これと平均値の定理から従う。$\square$

### 有限の観察窓

$[0,T]$ の窓で平均した増殖率と周期平均の差は、過渡の長さに由来する。

**命題8.** 任意の初期値 $v(0)$ と任意の $T>0$ に対し

$$\Bigl|\frac1T\int_0^Tu\,dt-\bar u^*\Bigr|\le\frac{MV_0/m_0+M\omega}{T}$$

である。

*証明.* $\int_0^T|u-u^*|dt\le M\int_0^\infty|v-v^*|dt\le MV_0/m_0$ と、$T$ が $\omega$ の整数倍でないことによる端の項 $|\int_0^Tu^*dt-T\bar u^*|\le M\omega$ を足す。$\square$

## 数値による検証

### 方法

導出とは別の方法（直接積分）で、式 (2) の常微分方程式（ODE）を数値的に解いて検算した。区分定数の入力では各区間で、正弦では1周期を、SciPy の DOP853 法（相対許容誤差 $10^{-11}$）で積分した（環境と版は「データとコードの公開状況」に示す）。周期解は、周期写像 $P(v_0)-v_0=0$ をシューティング法（Brent 法）で解いて求め、別の初期値から最大400周期を積分した結果と比べた。フロケ乗数（周期解のまわりの微小な摂動が1周期で何倍になるか。1未満なら周期解は安定）は、$\exp(-\int_0^\omega G'(v^*)dt)$ と、周期写像の有限差分で求めた。平均 $\bar u^*$、$\mathrm{Var}(u^*)$、$\overline{g(u^*)}$、$\overline{1/w}$ は、周期解と同じ積分で求めた。乱数は 20261114 で固定した。パラメータは $b/M=0.5$（無次元）、$\bar s=a\bar S/M=1$、相対振幅 $\alpha=0.8$ を基準にした。

この検算のスクリプトは、導出の後に、同じ著者が、$G$、$g$、評価の定数と同じ式を使って書いた。盲検ではなく、独立した実装でもない。検算が示すのは、導出の誤りを見つけうる検査で反証がなかったことであり、証明の独立した裏付けではない。

### 等しい平均の3種類の供給

一定供給では $u_c=0.5000$（$g(0.5)=1$）である。計算した周期は 0.1、0.3、1、3、10、30、100（単位 $1/M$）の7つで、表1はそのうち 0.1、1、10、100 の矩形波と正弦波の結果である（7つすべては配布アーカイブの `equal_mean_comparison.csv`）。

表1. 同じ平均の供給（矩形波と正弦波、$b/M=0.5$、$\bar s=1$、相対振幅 $\alpha=0.8$）の下の周期解。$u_c=0.5000$。

| Input | Period (1/M) | Mean $u^*$ | Relative loss (%) | $\mathrm{Var}(u^*)$ | Bound on $u_c-\bar u^*$ (Equation 5) | Floquet multiplier |
|---|---|---|---|---|---|---|
| Square | 0.1 | 0.49992 | 0.016 | \(3.33 \times 10^{-5}\) | \(7.17 \times 10^{-5}\) to \(8.90 \times 10^{-5}\) | 0.779 |
| Square | 1 | 0.49302 | 1.40 | \(2.96 \times 10^{-3}\) | \(2.74 \times 10^{-3}\) to \(1.88 \times 10^{-2}\) | 0.0832 |
| Square | 10 | 0.43555 | 12.9 | \(3.09 \times 10^{-2}\) | \(1.05 \times 10^{-2}\) to \(5.66 \times 10^{-1}\) | \(5.0 \times 10^{-11}\) |
| Square | 100 | 0.41929 | 16.1 | \(3.90 \times 10^{-2}\) | \(1.32 \times 10^{-2}\) to \(7.17 \times 10^{-1}\) | \(2.7 \times 10^{-102}\) |
| Sine | 0.1 | 0.49995 | 0.0097 | \(2.02 \times 10^{-5}\) | \(4.53 \times 10^{-5}\) to \(5.20 \times 10^{-5}\) | 0.779 |
| Sine | 1 | 0.49578 | 0.84 | \(1.78 \times 10^{-3}\) | \(2.26 \times 10^{-3}\) to \(8.12 \times 10^{-3}\) | 0.0828 |
| Sine | 10 | 0.46625 | 6.75 | \(1.59 \times 10^{-2}\) | \(6.29 \times 10^{-3}\) to \(2.47 \times 10^{-1}\) | \(2.7 \times 10^{-11}\) |
| Sine | 100 | 0.46205 | 7.59 | \(1.85 \times 10^{-2}\) | \(6.29 \times 10^{-3}\) to \(3.38 \times 10^{-1}\) | \(5.3 \times 10^{-106}\) |

注：Relative loss は $(u_c-\bar u^*)/u_c$。$\mathrm{Var}(u^*)$ は周期解の分散。Bound は式 (5) の下限と上限（$u_c-\bar u^*$ の絶対値）。Floquet multiplier は $\exp(-\int G')$ で、周期写像の傾き。$\omega$ は周期、$m$ は $G'$ の最小値。表中の \(5.0 \times 10^{-11}\) は $5.0\times10^{-11}$ を表す。

周期が短いほど（供給の変動が増殖率に伝わる前に平均される）損失は小さく、長いほど大きく、矩形波は切替が遅い極限 $\tfrac12(\varphi(s_1)+\varphi(s_2))=0.41748$ に近づく（相対損失 16.5%）。計算した7つの周期の2種類の入力すべてで、損失は非負で、式 (5) の範囲に入った。シューティング法と長時間積分の平均増殖率の差は最大 $1.3\times10^{-13}$、式 (3) の残差は最大 $1.0\times10^{-12}$、式 (6) の厳密な $D$ と直接計算の差は最大 $1.2\times10^{-15}$ だった。フロケ乗数は、周期が 3 以下では2通りの方法の相対差が $7\times10^{-7}$ 以下で一致した。周期が 10 以上では、積分による値は $5.1\times10^{-11}$ 以下だったが、有限差分の値は丸め誤差に埋もれ（絶対値は最大 $2.9\times10^{-8}$ で、負の値も出た）、比較できなかった。乗数が常に 1 より小さいことは、積分による値で確かめた。

![一定供給、矩形波、正弦波の3つの供給（上）と、輸送体モデルの周期解の比増殖率（下）。](shared/periodic-supply-monod-growth/figures/fig1_equal_mean_inputs.png)

図1. 同じ平均の3つの供給（上：一定、矩形波、正弦波。$s=aS$、平均 $\bar s=1$、相対振幅 $\alpha=0.8$、周期 $10/M$）と、輸送体モデル（$b/M=0.5$）の周期解の比増殖率 $u^*(t)$（下）。点線は各周期解の平均 $\bar u^*$（橙：矩形波 0.436、青：正弦波 0.466）、灰色の太線は一定供給の増殖率 $u_c=0.500$。

![供給の周期に対する、一定供給からの相対的な増殖率の損失（矩形波と正弦波）。](shared/periodic-supply-monod-growth/figures/fig2_loss_vs_period.png)

図2. 供給の周期（横軸、$1/M$ の単位、対数軸）と、一定供給に対する相対的な増殖率の損失 $(u_c-\bar u^*)/u_c$（縦軸、%）。輸送体モデル（$b/M=0.5$）、平均供給 $\bar s=1$、相対振幅 $\alpha=0.8$。橙の破線は矩形波の切替の遅い極限。

### 乱数による検算

$b/M$ を 0.05〜3 の対数一様、周期を 0.05〜50 の対数一様に引いた。供給は、確率 0.8 で2〜5区間の区分定数（区間数は一様、各区間の長さの比は Dirichlet(1.5)、水準は対数正規（対数の標準偏差 0.7）で、各区間を確率 0.15 で供給ゼロにした）、確率 0.2 で正弦（平均は対数正規（対数の標準偏差 0.5）、相対振幅は 0.1〜1 の一様）とした。300通りを輸送体モデルで検算した。表2に結果を示す。

表2. 乱数300通り（区分定数 240、正弦 60）での検算（輸送体モデル、凸な $g$）。

| Check | Result |
|---|---|
| (a) Identity, Equation (3): max residual | \(1.7 \times 10^{-12}\) |
| (b) Jensen, Theorem 3: draws with loss < 0 | 0 of 300 (smallest loss \(2.2 \times 10^{-9}\)) |
| (c) Exact gap, Equation (6): max difference to direct computation | \(5.8 \times 10^{-15}\) |
| (d) Two-sided bound, Equation (5): violations | 0 of 300 |
| (e) Contraction of the period map, Proposition 1: draws with excess over the bound above \(10^{-10}\) | 0 of 300 (2 draws have an excess above \(10^{-12}\), maximum \(4.5 \times 10^{-12}\); largest ratio to the bound, where the bound is above \(10^{-8}\): 0.96) |
| (f) Floquet multiplier ≤ exp(−mω) | 0 violations of 300 |
| Relative growth loss $(u_c-\bar u^*)/u_c$ | median 0.46%; 75th percentile 2.6%; maximum 44%; above 1% in 40% of draws |

注：(e) の超過は ODE の許容誤差（$10^{-11}$）の範囲で、違反として数えなかった。(e)(f) の $m$ は $G'$ の最小値、$\omega$ は周期。表中の \(1.7 \times 10^{-12}\) は $1.7\times10^{-12}$ を表す。絶対差 $u_c-\bar u^*$ と分散 $\mathrm{Var}(u^*)$ の比は、この乱数設計の300通りで 1.25〜4.42 だった。この範囲は設計に依存する経験値で、式 (5) が与える定数ではない。

![乱数300通りの、増殖率の損失と式 (5) の範囲。](shared/periodic-supply-monod-growth/figures/fig3_jensen_gap_bound.png)

図3. 乱数300通り（横軸は損失の小さい順の通し番号）での、一定供給に対する増殖率の損失 $u_c-\bar u^*$（橙の点）と、式 (5) の下限から上限まで（青の線）。輸送体モデル。

式 (5) の上限は、$g'$ と $g''$ の値域の変化が大きいとき（増殖率が $M$ に近い範囲に及ぶとき）に緩く、300通りの上限と下限の比の中央値は 2.7 だった。下限は 1 に近づく例があった（下限と損失の比の最大 0.9995）。

### 凸でない $g$ の反例

$g(u)=cu/(1+u/k)+Bu^2/(M-u)$（$c=1$、$k=0.2$、$B=1$、$M=1$）は $g(0)=0$、$g'>0$、$u\to M$ で発散し、$u<0.1058$ で凹である（凹の区間の端は $g''=0$ の根 $u=0.105809$ で、この端に対応する供給は $g(0.105809)=0.0817$）。これは $\varphi$ が低い供給の側（$s<0.0817$）で凸になる、しきい値のような応答を人工的に作った例で、特定の生物の応答ではない。入力の2水準（0.005 と 0.08）はこの側に入る。供給が $s=0.005$ と $0.08$ を等時間ずつとる場合（平均 0.0425）を、周期を変えて計算した（表3）。比較として、同じ入力を凸な輸送体モデル（$b/M=0.5$）にも与えた。

表3. 2水準の供給（0.005 と 0.08、等時間）の下の平均増殖率の、一定供給に対する相対的な変化（%）。

| Period (1/M) | Non-convex g | Convex transport g (\(b/M = 0.5\)) |
|---|---|---|
| 0.3 | +0.0089 | −0.0083 |
| 1 | +0.098 | −0.092 |
| 3 | +0.80 | −0.76 |
| 10 | +4.32 | −4.39 |
| 30 | +7.21 | −8.05 |
| 100 | +8.29 | −9.52 |
| 1000 | +8.71 | −10.08 |
| Slow-switching limit | +8.76 | −10.15 |

注：切替の遅い極限は $\tfrac12(\varphi(s_1)+\varphi(s_2))$ と $u_c$ の比較。式 (4) の誤差の評価は全周期で成り立った（周期 1000 の誤差の評価値 $3.6\times10^{-4}$ に対し、実際の誤差は $2.3\times10^{-5}$）。

![凸でない $g$ の反例の3つのパネル。](shared/periodic-supply-monod-growth/figures/fig4_nonconvex_counterexample.png)

図4. 凸でない $g$ の反例。左：$g(u)=cu/(1+u/k)+Bu^2/(M-u)$（$c=1$、$k=0.2$、$B=1$、$M=1$。橙）と輸送体の $g$（$b/M=0.5$。青）。水色の帯は凸でない $g$ が凹の区間（$u<0.1058$）。中央：凸でない $g$ の逆関数 $\varphi=g^{-1}$（橙）と、供給 0.005 と 0.08 を結ぶ弦（灰色の破線）。青の点は一定の平均供給（0.0425）の増殖率 0.0498、橙の点は切替の遅い極限 0.0542。右：2水準の供給（0.005 と 0.08、等時間）の周期（横軸、対数軸）と、一定供給に対する平均増殖率の変化（%）。橙：凸でない $g$、青：凸な輸送体の $g$。

凸でない $g$ では、供給の周期が長いほど一定供給に対する増殖率が上がり、凸な輸送体モデルでは同じ入力で下がった。周期が短いと両者とも 0 に近づく。変動が速いと、増殖率は平均の供給に対する平衡点に近くなるからである。

### 有限の観察窓

命題8を、輸送体モデル（$b/M=0.5$、周期 10 の矩形波、平均 1）で確かめた。周期解の平均は 0.43555 である。初期値が $v(0)=0$ のとき、窓の長さ $T=10$、50、500 での窓の平均と周期平均の差は $7.2\times10^{-3}$、$1.4\times10^{-3}$、$1.4\times10^{-4}$ で、$T$ に反比例して減った。$v(0)=V$ では $1.2\times10^{-2}$、$2.4\times10^{-3}$、$2.4\times10^{-4}$ だった。命題8の上限（1.19、0.238、0.0238）は全窓で成り立ったが、実際の差の約100〜170倍で、緩い。

## 応答曲線への類比

増殖の例とは別に、同じ曲率の議論は、曝露 $C(t)$ に瞬時に応答する効果 $E(C)$ の平均にも使える。$E$ が凹なら、同じ平均曝露で曝露が変動すると平均効果は下がり、凸なら上がる。\(E_{\max}\) モデル（最大効果に飽和する式）$E(C)=C^h/(\mathrm{EC}_{50}^h+C^h)$ で計算した。$\mathrm{EC}_{50}$ は効果が最大の半分になる曝露、$h$ は Hill 係数（曲線の傾きの急さ）で、曝露は $\mathrm{EC}_{50}$ の単位で表す（表4）。

表4. 瞬時応答 $E(C)=C^h/(1+C^h)$ の下で、一定の曝露と、同じ平均の2水準（等時間）の曝露の平均効果。

| Hill coefficient h | Exposure levels | Mean exposure | Effect, constant | Effect, two-level | Difference |
|---|---|---|---|---|---|
| 1 | 0.2 and 1.8 | 1.0 | 0.500 | 0.405 | −0.095 |
| 1 | 0.5 and 3.5 | 2.0 | 0.667 | 0.556 | −0.111 |
| 3 | 0.2 and 0.9 | 0.55 | 0.143 | 0.215 | +0.072 |
| 3 | 0.4 and 1.6 | 1.0 | 0.500 | 0.432 | −0.068 |
| 3 | 0.2 and 1.8 | 1.0 | 0.500 | 0.431 | −0.069 |

注：$h=1$ では $E$ は全域で凹。$h=3$ では $E''=0$ となる曝露が $0.794\,\mathrm{EC}_{50}$ で、それより低い範囲は凸。

$h=1$ では常に平均効果が下がった。$h=3$ では、2水準 0.2 と 0.9 の組でだけ上がった。この組の平均曝露 0.55 は変曲点（0.794）より低いが、高い方の水準 0.9 は変曲点を超えているので、この結果は曲率だけでなく、2点を結ぶ弦が曲線より上に来ることによる。これは曲率の議論だけを移した類比で、薬物動態の遅れや作用部位への移行を含まず、特定の薬の結果ではない。増殖モデルで周期が短いと損失が 0 に近づくことは、応答が曝露に遅れて追随する場合に、変動が平均化される効果に当たる。

## 考察

本稿の主な結果は、標準的な議論を、遅れを持つ式 (1) に当てはめて書き下したものである。Jensen の不等式 ([2](#ref-2))、変動の効果の向きが応答関数の曲率で決まること ([3](#ref-3))、競争の理論の相対的非線形性 ([4](#ref-4), [5](#ref-5)) は知られた枠組みで、本稿はこれらの全文を確認しておらず、記述の正確さを検証していない。周期入力のケモスタットの理論 ([6](#ref-6))、増殖則の導出 ([7](#ref-7))、貯蔵型モデルの周期強制 ([10](#ref-10)) は、題名と書誌から関連すると判断した文献で、モデルの形が違う（本稿は供給が外から与えられ、菌が消費しない）。

本稿が標準的な手法で明示的に書き下した点は、次の四つである。いずれも既存の教科書的な手法の適用であり、新規の理論的貢献とは主張しない。

- スカラー式 (2) の縮小写像による周期解の存在・一意・吸引（命題1）。
- 凸でない $g$ に対する、切替の遅い極限の明示的な誤差評価 $2MV/(m\omega)$ と、凸性と不等式の同値（命題4、系5）。
- 損失の両側評価（式 (5)）。
- 輸送体モデルの厳密な式（式 (6)）。

定理3の要点は、静的な Jensen の議論が、増殖率が遅れて供給に追随する式 (1) でも、周期によらず保たれることである。切替が遅い極限では、静的な予測 $\tfrac12(\varphi(s_1)+\varphi(s_2))$ と一致する（命題4）。これらが既存の文献にあるかどうかは、確認した範囲では分からない。

結果の読み方として、$\varphi$ は供給に対する定常状態の増殖率なので、$\varphi$ が凹であることと $g$ が凸であることは同じである。制約に基づく枠組みの研究 ([8](#ref-8)) は、要約の範囲で、増殖が栄養の流入量に対して収穫逓減を示す結果を含む。流入量を本稿の供給 $aS$ に対応づけるのは仮定で、$\varphi$ の凹性と同じ向きの性質であるが、その対応は確認していない。本稿の証明から、$\varphi$ が凹の範囲では、周期的な供給は同じ平均の一定供給より遅くなる。変動する栄養の下で増殖の低下を測った実験 ([9](#ref-9)) の向きは、この予測と合う。ただし、要約の範囲では、その低下は1回の切替から予測した値より小さいと報告され、主題は本稿のモデルに含まれない増殖生理である。向きが合うことは検証ではなく、本稿はその説明や再現を主張しない。実験の周期（30 秒〜60 分）と本稿の無次元の周期との対応づけも行っていない。

## 限界

- 供給 $S(t)$ は外から与えられ、菌は消費しない。密度依存もなく、$X$ は指数的に増え続ける。ケモスタットのように菌が栄養を消費して濃度が変わる系（帰還のある系）には、命題1〜8は適用できない。
- 比較は同じ平均濃度の下で行った。供給した栄養の総量を揃える比較には、物質収支が必要で、本稿の結論はそのまま当てはまらない。
- 単一の集団の決定論的なモデルである。確率的な絶滅、複数の菌株の競争は扱わない。
- $g$ の仮定は A2 で、命題4〜7は $C^2$ 級を使う。輸送体モデルの式の形は定義として与えたもので、その導出や実際の菌株への当てはめは検証していない。
- 数値は無次元形（$M=1$）の少数の例と、乱数300通りの輸送体モデルの検算である。凸でない $g$ は人工的な1つの関数形の例にすぎず、特定の生物の応答ではない。検算は、導出の後に同じ著者が同じ式を使って書いたもので、盲検でも独立した実装でもない。導出が正しいことの反証がなかったことを示すもので、証明の代わりではない。
- 乱数の検算は、上に示した分布（$b/M$、周期、区間数、水準）で引いた300通りで、損失の中央値などの数値はこの設計に依存する。
- 式 (5) の上限は、増殖率が $M$ に近い範囲に及ぶと緩い。命題8の上限は、実際の差の約100〜170倍だった。
- 参照の確認範囲は、書誌データだけ（参照 (1, 2, 4, 5, 7, 10)）と、要約まで（参照 (3, 6, 8, 9)）で、全文は確認していない。

## 結論

すべての周期供給で、長期増殖率が同じ平均濃度の一定供給を超えないのは、増殖率を保つのに必要な供給の速度 $g$ が凸であるとき、かつそのときに限る。これは、$g$ が $C^2$ 級で、供給が有界な周期関数として外から与えられ、菌が栄養を消費せず密度依存もない決定論的なモデルの範囲の結論である。この向きは、増殖率が遅れて供給に追随する場合も全周期で保たれ（定理3）、切替が遅い極限では静的な Jensen の予測と一致する（命題4）。数値は、$b/M=0.5$ の輸送体と人工的な凸でない例で、導出が反証されなかったことを示すにとどまる。消費による帰還のある系、供給した栄養の総量を揃える比較、実際の菌株には、この結論は適用できない。平均濃度だけでは変動する供給の下での増殖を比べるには足りず、応答関数の曲がり方が要る。

## データとコードの公開状況

再実行用の資料（`analysis/` のスクリプト、`outputs/` の集計表・図・ログ、表のハッシュの一覧 `MANIFEST_SHA256.txt`）は[配布アーカイブ](shared/periodic-supply-monod-growth/periodic-supply-monod-growth-companion.zip)に含めた。入力データはなく、すべて式から計算する。環境は Python 3.12.4 ([11](#ref-11))、NumPy 2.2.6 ([12](#ref-12))、SciPy 1.14.0 ([13](#ref-13))、pandas 2.2.2 ([14](#ref-14))、Matplotlib 3.9.1 ([15](#ref-15))、乱数シードは 20261114 である。実行は `python -X utf8 analysis/01_periodic_solution.py`、`02_random_checks.py`、`03_nonconvex_counterexample.py`、`04_finite_window_and_response_analogy.py`、`05_figures.py`、`06_manifest.py` を順に行う。

## 参照

<span id="ref-1"></span>1. Monod, J. (1949). THE GROWTH OF BACTERIAL CULTURES. *Annual Review of Microbiology*, *3*(1), 371–394. [https://doi.org/10.1146/annurev.mi.03.100149.002103](https://doi.org/10.1146/annurev.mi.03.100149.002103) Bibliographic data only.

<span id="ref-2"></span>2. Jensen, J. L. W. V. (1906). Sur les fonctions convexes et les inégalités entre les valeurs moyennes [On convex functions and the inequalities between mean values; English title translated by the author]. *Acta Mathematica*, *30*, 175–193. [https://doi.org/10.1007/BF02418571](https://doi.org/10.1007/BF02418571) [Bibliographic data only.]

<span id="ref-3"></span>3. Ruel, J. J., & Ayres, M. P. (1999). Jensen’s inequality predicts effects of environmental variation. *Trends in Ecology & Evolution*, *14*(9), 361–366. [https://doi.org/10.1016/S0169-5347(99)01664-X](https://doi.org/10.1016/S0169-5347%2899%2901664-X) 01664-X). Indexing pages and summaries read; full text not checked.

<span id="ref-4"></span>4. Armstrong, R. A., & McGehee, R. (1980). Competitive Exclusion. *The American Naturalist*, *115*(2), 151–170. [https://doi.org/10.1086/283553](https://doi.org/10.1086/283553) Bibliographic data only.

<span id="ref-5"></span>5. Chesson, P. (2000). Mechanisms of maintenance of species diversity. *Annual Review of Ecology and Systematics*, *31*(1), 343–366. [https://doi.org/10.1146/annurev.ecolsys.31.1.343](https://doi.org/10.1146/annurev.ecolsys.31.1.343) Bibliographic data only.

<span id="ref-6"></span>6. Smith, H. L., & Waltman, P. (1995). *The theory of the chemostat: Dynamics of microbial competition*. Cambridge University Press. [https://doi.org/10.1017/CBO9780511530043](https://doi.org/10.1017/CBO9780511530043) Bibliographic data and search summaries only; full text not checked.

<span id="ref-7"></span>7. Pandey, P. P., & Jain, S. (2016). Analytic derivation of bacterial growth laws from a simple model of intracellular chemical dynamics. *Theory in Biosciences*, *135*(3), 121–130. [https://doi.org/10.1007/s12064-016-0227-9](https://doi.org/10.1007/s12064-016-0227-9) Bibliographic data only.

<span id="ref-8"></span>8. Yamagishi, J. F., & Hatakeyama, T. S. (2025). Global constraint principle for microbial growth laws. *Proceedings of the National Academy of Sciences*, *122*(40), Article e2515031122. [https://doi.org/10.1073/pnas.2515031122](https://doi.org/10.1073/pnas.2515031122) Open-access summary read; full text not checked. The concavity with respect to nutrient influx is as stated in the summary.

<span id="ref-9"></span>9. Nguyen, J., Fernandez, V., Pontrelli, S., Sauer, U., Ackermann, M., & Stocker, R. (2021). A distinct growth physiology enhances bacterial growth under rapid nutrient fluctuations. *Nature Communications*, *12*(1), Article 3662. [https://doi.org/10.1038/s41467-021-23439-8](https://doi.org/10.1038/s41467-021-23439-8) Abstract-level summary read; full text not checked.

<span id="ref-10"></span>10. Pascual, M. (1994). Periodic response to periodic forcing of the Droop equations for phytoplankton growth. *Journal of Mathematical Biology*, *32*(8), 743–759. [https://doi.org/10.1007/BF00168795](https://doi.org/10.1007/BF00168795) Bibliographic data only.

<span id="ref-11"></span>11. Python Software Foundation. (2024). *Python* (Version 3.12.4) [Computer software]. [https://www.python.org/](https://www.python.org/)

<span id="ref-12"></span>12. Harris, C. R., Millman, K. J., van der Walt, S. J., Gommers, R., Virtanen, P., Cournapeau, D., Wieser, E., Taylor, J., Berg, S., Smith, N. J., Kern, R., Picus, M., Hoyer, S., van Kerkwijk, M. H., Brett, M., Haldane, A., del Río, J. F., Wiebe, M., Peterson, P., . . . Oliphant, T. E. (2020). Array programming with NumPy. *Nature*, *585*(7825), 357–362. [https://doi.org/10.1038/s41586-020-2649-2](https://doi.org/10.1038/s41586-020-2649-2) Software: NumPy, version 2.2.6.

<span id="ref-13"></span>13. Virtanen, P., Gommers, R., Oliphant, T. E., Haberland, M., Reddy, T., Cournapeau, D., Burovski, E., Peterson, P., Weckesser, W., Bright, J., van der Walt, S. J., Brett, M., Wilson, J., Millman, K. J., Mayorov, N., Nelson, A. R. J., Jones, E., Kern, R., Larson, E., . . . Vázquez-Baeza, Y. (2020). SciPy 1.0: Fundamental algorithms for scientific computing in Python. *Nature Methods*, *17*(3), 261–272. [https://doi.org/10.1038/s41592-019-0686-2](https://doi.org/10.1038/s41592-019-0686-2) Software: SciPy, version 1.14.0.

<span id="ref-14"></span>14. McKinney, W. (2010). Data structures for statistical computing in Python. In *Proceedings of the Python in Science Conference* (pp. 56–61). SciPy. [https://doi.org/10.25080/Majora-92bf1922-00a](https://doi.org/10.25080/Majora-92bf1922-00a) Software: pandas, version 2.2.2.

<span id="ref-15"></span>15. Hunter, J. D. (2007). Matplotlib: A 2D graphics environment. *Computing in Science & Engineering*, *9*(3), 90–95. [https://doi.org/10.1109/MCSE.2007.55](https://doi.org/10.1109/MCSE.2007.55) Software: Matplotlib, version 3.9.1.
