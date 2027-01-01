標準の免疫チェックポイント阻害薬を約6か月受けて完全または部分奏効した進行・転移がん患者に対し、同じ1回量を12週ごとに投与して効果を維持できるか。MOIOは標準間隔と延長間隔を比較した無作為化第3相試験で、無増悪生存期間（PFS）の非劣性マージンをハザード比（HR）1.30とした ([1](#ref-1))。ESMO 2026で示された初回中間解析で、このマージンと中止基準にデータがどこまで近づいたかを確認した。

## 初回中間解析と最終解析では判定が異なる

発表スライドでは、最終解析の非劣性基準を、修正ITT集団と無作為化後に治療を受けた集団の双方でHRの90%信頼区間上限が1.30以下になることとした。初回中間解析では、PFSのHRが1を上回る方向の片側\(P\)値が0.0192未満であれば早期中止を検討する計画だった ([2](#ref-2))。

修正ITTの308人では、12週群対標準群のPFS HRは1.35（96.16%信頼区間0.90〜2.04）、片側\(P\)値は0.0635。無作為化後に治療を受けた339人ではHR 1.28（96.16%信頼区間0.86〜1.90）だった。予定したPFSの中間中止境界には達しなかった。副次評価項目の全生存期間（OS）では、修正ITTの死亡が標準群16/152、12週群31/156で、HR 2.04（95%信頼区間1.08〜3.85）だった。試験チームは、OSが標準群に有利な方向に傾いた中間結果を受け、独立データ監視委員会が登録中止を勧告したと報告した ([2](#ref-2), [3](#ref-3))。

## 公表区間からマージンとの差を概算する

点推定を中心とする対数HRの正規近似を置き、96.16%信頼区間の対数尺度での幅から標準誤差を逆算した。表1の上限は、同じ近似を90%の区間に置き換えたもの。対数HR上で平坦な非正規化事前分布を置いた場合のHRが1.30未満である確率も併記した。

**表1. 初回中間解析の公表値からの近似計算。**

| Analysis population | Reported PFS HR | Upper bound of approximate two-sided 90% interval | Approximate posterior \(P(\mathrm{HR} < 1.30)\), flat log-HR prior |
| --- | ---: | ---: | ---: |
| Modified intention-to-treat | 1.35 | 1.87 | 42.4% |
| Randomized and treated | 1.28 | 1.75 | 53.2% |

表1では、点推定1.28がマージンを下回っていても、上限は1.75だった。丸められた中間解析の集計に対するWald型の近似であり、試験が予定した最終解析の再現や、今後の試験成功確率の計算ではない。二つの解析集団は重なっており、表の確率を掛け合わせて両集団の確率を求めることもできない。

12週群では投与量を補う設計ではなかったので、線形薬物動態でクリアランスを固定すれば、定常状態の時間平均濃度は投与間隔に反比例する。ただし試験は複数の薬剤とがん種を含む。集計ハザード比から特定薬剤の濃度や作用持続が生存差の原因だったかは分からない。今回の発表が示すのは、試験全体で中間時点のデータが非劣性を裏づけるほど精密ではなく、OSにも群間差が見えたことである。

## 再現用資料

[近似計算のコードと集計結果](shared/moio-reduced-frequency-pk/moio-reduced-frequency-pk.zip)。

## 参照

1. <a id="ref-1"></a>Gravis, G., Marino, P., Olive, D., Penault-LLorca, F., Delord, J.-P., Simon, C., Lamrani-Ghaouti, A., Sabatier, R., Ciccolini, J., & Boher, J.-M. (2023). A non-inferiority randomized phase III trial of standard immunotherapy by checkpoint inhibitors vs. reduced dose intensity in responding patients with metastatic cancer: The MOIO protocol study. *BMC Cancer*, *23*(1), Article 393. [https://doi.org/10.1186/s12885-023-10881-8](https://doi.org/10.1186/s12885-023-10881-8)
2. <a id="ref-2"></a>Gravis, G., Barthelemy, P., Korakis, I., Monnet, I., Falkowski, S., Billemont, B., et al. (2026, October 26). *MOIO: Interim analyses of a phase III randomized non-inferiority trial assessing reduced-frequency immune checkpoint inhibitors in responding patients with advanced/metastatic cancer* [Conference presentation, LBA10]. ESMO Congress. [https://oncologypro.esmo.org/congress-resources/esmo-congress-2026?presentation=moio__interim_analyses_of_a_phase_iii_randomized_n](https://oncologypro.esmo.org/congress-resources/esmo-congress-2026?presentation=moio__interim_analyses_of_a_phase_iii_randomized_n) [Analysis plan slide: [https://pbs.twimg.com/media/HVkcFm8XMAEeKZC.jpg](https://pbs.twimg.com/media/HVkcFm8XMAEeKZC.jpg); PFS slide: [https://pbs.twimg.com/media/HVkcFnHWYAAy6Qe.jpg](https://pbs.twimg.com/media/HVkcFnHWYAAy6Qe.jpg); OS slide: [https://pbs.twimg.com/media/HVkbLn3WAAAoblB.jpg](https://pbs.twimg.com/media/HVkbLn3WAAAoblB.jpg).]
3. <a id="ref-3"></a>Institut Paoli-Calmettes. (2026). *ESMO 2026: MOIO study presentation by Gwenaëlle Gravis*. [https://www.institutpaolicalmettes.fr/esmo-2026-etude-moio-gwenaelle-gravis/](https://www.institutpaolicalmettes.fr/esmo-2026-etude-moio-gwenaelle-gravis/) [Trial team report.]
