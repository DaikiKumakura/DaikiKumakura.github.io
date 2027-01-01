## 定義

**Ctrough**（トラフ濃度）は、次回投与直前の薬物濃度である。**Cmin** は、投与間隔全体の中で最も低い濃度である。定常状態では **Ctrough,ss**、**Cmin,ss** と書く。

急速静注の後のように、次回投与まで濃度が下がり続ける場合は両者が一致する。吸収の開始が遅れると一致しないことがある。投与後も吸収が始まるまで濃度が下がり続け、投与の少し後に最低となるためである。

採血の時刻も影響する。投与前の採血が予定より早ければ、投与間隔の終点の濃度を表すとは限らない。採血点が少ないと、観測された最小値が実際の最低濃度より高いこともある。

## 他の曝露の指標との違い

- **Cmax：** 投与間隔の中で最も高い濃度（ピーク）。
- **Cavg：** 投与間隔のAUCを間隔の長さで割った平均濃度。線形のPKでは、定常状態で全身循環に入る平均速度をクリアランスで割った値に等しい。
- **Cmin：** 投与間隔内の最低濃度。観測値の最小値は採血時刻に左右される。
- **AUC：** 投与間隔の濃度–時間曲線の下の面積。

## 投与間隔が重要な理由

線形1コンパートメントモデルで急速静注を繰り返した定常状態では、平均曝露を同じにしたまま投与間隔を延ばすと、ピークは上がり、トラフは下がる。[抗PD-1抗体の投与方式のシミュレーション](../writing/fixed-vs-weight-dosing.html)では、pembrolizumab 400 mg 6週ごとは、200 mg 3週ごとと平均濃度がほぼ同じで、トラフは低かった。トラフと平均濃度のどちらが適切な基準かは、曝露反応の関係で決まり、この解析では決まらない。[tarlatamabの解析](../writing/tcell-engager-regimen-design.html)も、用量強度を一定にして間隔を変えたときに、同じ向きになることを示している。

## 関連する用語

[投与間隔の表記（Q2W、Q3W、Q4W）](dosing-interval-notation-ja.html)、[固定用量と体重換算用量](fixed-vs-weight-based-dosing-ja.html)。

## 参照

- [FDA. Exposure–Response Relationships: Study Design, Data Analysis, and Regulatory Applications. 2003.](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/exposure-response-relationships-study-design-data-analysis-and-regulatory-applications)
- [FDA. Bioavailability Studies Submitted in NDAs or INDs, PDF p. 30 (2022).](https://www.fda.gov/media/121311/download#page=30)
