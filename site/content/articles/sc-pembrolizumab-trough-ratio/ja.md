基準日：本記事の事実関係は2026年11月1日時点の公開情報による。

皮下投与ペムブロリズマブ（790 mg、6週ごと）を静脈内投与（400 mg、6週ごと）と比べた第3相試験MK-3475A-D77（皮下群251例、静脈内群126例の2対1割り付け）では、1回目の投与周期の濃度時間曲線下面積（AUC）の幾何平均比が1.14（96%信頼区間 1.06–1.22）、3回目の投与周期の最低濃度（\(C_{\mathrm{trough}}\)）の比が1.67（94%信頼区間 1.52–1.84）だった。非劣性の基準は0.8で、どちらも満たした ([1](#ref-1), [2](#ref-2))。皮下群では、静脈内群に比べて、初回周期のAUCは14%、第3周期末のトラフ濃度は67%高かった。この差が吸収の遅れだけで説明できるかを、添付文書の薬物動態値を使った典型患者の計算で確かめる。

## 方法

入力は、添付文書にある皮下投与の生物学的利用率（約60%）、血中濃度のピークまでの時間（「約4日までに」とだけ記載）、分布容積（6 L）、終末半減期（22日）である ([2](#ref-2))。添付文書の値は、皮下投与の母集団解析から得た平均値（変動係数付き）で、後述のモデルBが使う静脈内投与の典型値 ([3](#ref-3)) とは対象集団が異なる。両者が互いに整合する保証はない。添付文書は、クリアランスが投与開始後の経過時間とともに低下するとも記載している（定常状態で195 mL/日）。

- モデルA：1コンパートメントと一次吸収。吸収速度定数 \(k_a\) は、ピークまでの時間が4日になる値（0.857/日）として解いた。添付文書は統計量を示していないため、「約4日」を一次吸収モデルのピーク時間とみなす仮定を置いた。
- モデルB：Ahamadiらの2コンパートメントモデル ([3](#ref-3)) の典型値に、一次吸収の投与部位を足したもの。\(k_a\) は走査した。
- 比較する方式は、皮下790 mgと静脈内400 mg（30分点滴）の6週ごと。3回目の投与周期の最低濃度（第3投与周期の終了時点の濃度）、定常状態の最低濃度、1回目の投与周期のAUCの比を求めた。生物学的利用率は0.60に固定し、両群のクリアランスは同じとした。
- 個人間のばらつきと時間とともに変わるクリアランスは入れていない。

計算は、行列指数関数による厳密解で行い、1回目のAUC比は常微分方程式の数値解と照合した。

## 結果

添付文書の値（ピークまで約4日）で計算すると、モデルAの3回目の最低濃度比は1.23だった。モデルBは同じ \(k_a\)（0.857/日）で1.22だったが、モデルBのピークは約2日で、4日に合わせると \(k_a\) は0.35/日で、比は1.28だった。定常状態の比は、どちらのモデルでも3回目の比と小数点以下2桁まで同じだった。1回の投与間隔（6週）で吸収の残りがほぼなくなるためである。添付文書は3回目の最低濃度を定常状態と呼ぶ一方、定常状態には16週までに達するとも記載している ([2](#ref-2))。定常状態のAUC比は、投与量の比と生物学的利用率の積、\(790 \times 0.60/400 = 1.185\)で、吸収の速さに依存しない。モデルBの1回目のAUC比は1.17で、報告値1.14（1.06–1.22）の範囲に入った。

吸収をもっと遅くすれば最低濃度比は上がる（図1、表1）。報告値1.67に届くのは、モデルAで \(k_a\) が約0.10/日（ピークまで約17日）、モデルBで約0.08/日（モデルBのピークまで約16日）のときだった。報告値の信頼区間の下限1.52でも、モデルAで \(k_a\) が約0.14/日（ピークまで約14日）、モデルBで約0.12/日（同約11日）が必要だった。

![図1　生物学的利用率0.60を仮定したときの、3回目の投与周期の最低濃度比（皮下790 mg / 静脈内400 mg、6週ごと）と吸収速度定数の関係。帯は報告された比の94%信頼区間 ([1](#ref-1))。モデルA：1コンパートメント。モデルB：Ahamadiらの2コンパートメント ([3](#ref-3))。典型患者でばらつきは含まない。](shared/sc-pembrolizumab-trough-ratio/figures/01-trough-ratio-vs-ka.png)

表1　吸収速度定数 \(k_a\) と3回目の最低濃度比（生物学的利用率0.60、典型患者）。ピークまでの時間は、各モデルで単回投与後の最大濃度の時点。

| \(k_a\) (per day) | Model A peak (days) | Model A | Model B peak (days) | Model B |
| ---: | ---: | ---: | ---: | ---: |
| 0.08 | 19.2 | 1.76 | 16.0 | 1.68 |
| 0.20 | 11.0 | 1.41 | 6.4 | 1.37 |
| 0.60 | 5.2 | 1.25 | 2.7 | 1.24 |
| 0.857 | 4.0 | 1.23 | 2.1 | 1.22 |
| 1.40 | 2.8 | 1.21 | 1.5 | 1.21 |

添付文書の定常状態の値は、モデルAと合わない点がある ([2](#ref-2))。皮下投与6週ごとの平均濃度は、42日のAUC 2,798 µg·日/mL から66.6 µg/mL で、最低濃度39 µg/mL はその0.59倍である。同じ比は、モデルAで0.50、モデルBでも約0.5だった。蓄積比は添付文書の1.6に対し、半減期22日の1コンパートメントでは1.36になる。AUCは、添付文書の定常状態クリアランス195 mL/日から計算すると2,431、モデルAでは2,507で、添付文書の2,798より10〜15%低い。

## 考察

結果として、生物学的利用率0.60とピークまで約4日という吸収の特性から、典型患者の最低濃度比は1.2〜1.3になった。報告された1.67（1.52–1.84）は、吸収だけでは再現できなかった。再現にはモデル上のピークが16〜17日になる吸収が必要で、添付文書の「約4日までに」という記載から大きく離れる。

解釈として、吸収の遅れは、添付文書と矛盾しない仮定の範囲では、1.67を説明するのに足りなかった。残る説明の候補は次のとおりで、どれも本記事では確かめていない。

- 報告の比は、試験の患者から推定した幾何平均比であり、典型患者の計算と同じではない。個人間のばらつき、2群の薬物動態評価対象の違い、静脈内群の最低濃度が典型値より低い可能性がある。皮下群が高いことだけが原因とは限らない。
- 添付文書の蓄積比（1.6）は、半減期22日の1コンパートメントの1.36より大きい。消失相後半の濃度低下がより緩やかになるか、吸収が一次過程でない場合は、AUCより最低濃度が大きく上がる。
- 本記事の入力は、皮下投与の平均値（添付文書）と静脈内投与の典型値（Ahamadi）の混在で、定常状態のAUCも約1割（2,798と2,507）食い違う。
- 生物学的利用率は0.60に固定した。0.70にすると、モデルAの比は1.44になる。
- 論文には2026年の訂正が出ている ([4](#ref-4))。内容は確認できておらず、本記事が引用した数値に関係するかは不明である。

限界として、\(k_a\) は添付文書にない値で、ピーク時間から逆算した。結果は試験データの再解析ではなく、公表された要約値の整合性の確認である。添付文書の値は一部が同じ試験に由来し、報告された比とは独立でない。

## 結論

添付文書の吸収特性（生物学的利用率約60%、ピークまで約4日）に沿った一次吸収モデルでは、皮下投与ペムブロリズマブの3回目の最低濃度比は典型患者で1.2〜1.3になり、報告されたモデル推定の1.67より低かった。吸収の遅れだけで1.67に届くには、モデル上のピークが16〜17日になる必要があり、添付文書の記載から大きく離れる。差の原因は、この計算では特定できない。

## データとコードの公開状況

計算コード（`analysis.py`、`figures.py`）、検査（`test_analysis.py`）、結果の表を配布資料に含めた。Python 3（numpy、scipy、pandas、matplotlib）で、`python analysis.py`、`python figures.py`、`python -m pytest test_analysis.py` の順に実行する。入力はすべて公開された文献と添付文書の値で、患者データは使っていない。

再実行用の資料一式は[配布資料](shared/sc-pembrolizumab-trough-ratio/sc-pembrolizumab-trough-ratio-companion.zip)に置いた。


## 参照

<span id="ref-1"></span>1. Felip, E., Rojas, C., Schenker, M., Kowalski, D., Casarini, I., Csöszi, T., Şendur, M., Martins, J., Calles Blanco, A., Wang, C.-C., Wang, M., Ramirez Fallas, R., Yoshioka, H., Nair, S., Song, X., Deng, X., Lala, M., Eiras, R., & Takahashi, T. (2025). Subcutaneous versus intravenous pembrolizumab, in combination with chemotherapy, for treatment of metastatic non-small-cell lung cancer: The phase III 3475A-D77 trial. *Annals of Oncology*, *36*(7), 775–785. [https://doi.org/10.1016/j.annonc.2025.03.012](https://doi.org/10.1016/j.annonc.2025.03.012)

<span id="ref-2"></span>2. Merck Sharp & Dohme LLC. (2025, September). *KEYTRUDA QLEX (pembrolizumab and berahyaluronidase alfa-pmph) injection, for subcutaneous use* [Package insert]. U.S. Food and Drug Administration. [https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/761467s000lbl.pdf](https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/761467s000lbl.pdf) [Section 12.3; cited 2026 Nov 1.]

<span id="ref-3"></span>3. Ahamadi, M., Freshwater, T., Prohn, M., Li, C., de Alwis, D., de Greef, R., Elassaiss-Schaap, J., Kondic, A., & Stone, J. (2016). Model-based characterization of the pharmacokinetics of pembrolizumab: A humanized anti-PD-1 monoclonal antibody in advanced solid tumors: Pharmacokinetics of pembro in solid tumors. *CPT: Pharmacometrics & Systems Pharmacology*, *6*(1), 49–57. [https://doi.org/10.1002/psp4.12139](https://doi.org/10.1002/psp4.12139)

<span id="ref-4"></span>4. Felip, E., Rojas, C., Schenker, M., Kowalski, D., Casarini, I., Csöszi, T., Şendur, M., Martins, J., Calles Blanco, A., Wang, C.-C., Wang, M., Ramirez Fallas, R., Yoshioka, H., Nair, S., Song, X., Deng, X., Lala, M., Eiras, R., & Takahashi, T. (2026). Corrigendum to “Subcutaneous versus intravenous pembrolizumab, in combination with chemotherapy, for treatment of metastatic non-small-cell lung cancer: The phase III 3475A-D77 trial”. *Annals of Oncology*. [https://doi.org/10.1016/j.annonc.2026.02.002](https://doi.org/10.1016/j.annonc.2026.02.002) [content not checked]
