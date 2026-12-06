Daraxonrasibの初期試験では、RAS G12変異を有する膵管腺がんの二次治療集団における無増悪生存期間（PFS）の中央値が8.5か月だった。同じ中央値から指数曲線を引くと、12か月時点のPFSは37.6%になる。FDA審査資料に掲載されたKaplan–Meier（KM）推定値は13.1%だった ([1](#ref-1))。

## 同じ中央値でも時点ごとの値は変わる

PFSは、この試験で定義された病勢進行または死亡までの時間を指す。ここではFDA審査資料に掲載された治験担当医評価のKM推定値を使用した。指数モデルでは一定のハザードを仮定し、中央値を $m$ として $S(t)=2^{-t/m}$ と置いた。差は掲載値からモデル値を引いた値である ([1](#ref-1))。

公表値と指数曲線による推定の比較を表1に示す。

**表1.** 初期試験の時点別PFSと中央値から求めた指数曲線。

| Month | Published KM estimate (95% CI) | Exponential model | Difference (percentage points) |
| ---: | ---: | ---: | ---: |
| 6 | 77.5% (54.0–90.0%) | 61.3% | +16.2 |
| 9 | 46.5% (24.3–66.1%) | 48.0% | −1.5 |
| 12 | 13.1% (1.1–39.9%) | 37.6% | −24.5 |

12か月の指数モデル値は掲載された点ごとの95%信頼区間に含まれる。各時点の差は記述量であり、同じ試験の中央値から作った曲線との適合度検定には使っていない。

## 6〜12か月の曲線下面積を挟む

KM曲線は単調非増加なので、6〜9か月と9〜12か月の各区間で、右端の高さを使えば面積の下限、左端の高さを使えば上限になる。掲載された丸め値をそのまま使うと、下限は $3(0.465+0.131)=1.788$ か月、上限は $3(0.775+0.465)=3.720$ か月になる。指数モデルの面積は2.909か月でこの範囲に入る。この範囲は公表点と単調性に基づく決定論的な範囲で、母集団の面積に対する信頼区間ではない。面積は無増悪で過ごす時間のうち、6〜12か月の窓に含まれる部分に対応する。

## 第3相の中央値から推定できる範囲

RASolute 302のRAS G12集団では、盲検下独立中央判定によるPFS中央値はdaraxonrasib群で7.3か月、化学療法群で3.5か月だった。仮にKM中央値を曲線が初めて50%以下になる時点と定義すれば、daraxonrasib群の9か月と12か月の曲線の値はいずれも50%以下と分かる。中央値だけからは、その範囲内でどれほど低いかは識別できない。試験と評価方法が異なるため、初期試験のランドマークを第3相に移植せず、試験固有の曲線またはランドマークを使う ([2](#ref-2), [3](#ref-3))。

## データとコードの公開状況

元データはFDA審査資料に掲載された集計値を使用した。計算コードは[コンパニオンZIP](shared/daraxonrasib-pfs-landmarks/companion.zip)に収録した。

## 参照

1. <a id="ref-1"></a> U.S. Food and Drug Administration. (2026). *Daraxonrasib multidisciplinary review, NDA 220910*. [https://www.accessdata.fda.gov/drugsatfda_docs/nda/2026/220910Orig1s000MultidisciplineR.pdf#page=156](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2026/220910Orig1s000MultidisciplineR.pdf#page=156)
2. <a id="ref-2"></a> O’Reilly, E. M., Wainberg, Z. A., Hendifar, A. E., Borad, M. J., Pietrantonio, F., Pant, S., Hammel, P., Cremolini, C., Manji, G. A., Oberstein, P. E., Garrido-Laguna, I., Springfeld, C., Azad, N. S., Ueno, M., Chui, S. Y., Zhang, Y., Patel, H., Lee, Y., Salman, Z., & Wolpin, B. M. (2026). Daraxonrasib or chemotherapy in previously treated metastatic pancreatic cancer. *New England Journal of Medicine*, *395*(4), 325–337. [https://doi.org/10.1056/NEJMoa2605555](https://doi.org/10.1056/NEJMoa2605555) *N Engl J Med*. 2026.
3. <a id="ref-3"></a> U.S. Food and Drug Administration. (2026). *Daraxonrasib* [Package insert]. [https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/220910Orig1s000lbl.pdf#page=16](https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/220910Orig1s000lbl.pdf#page=16) [Section 14.]
