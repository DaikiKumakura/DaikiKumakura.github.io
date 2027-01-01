## 定義

**分布容積（V）**は、体内の薬物量を血漿中濃度で割った値である。薬物がどこでも血漿中濃度で存在するとしたときに必要な体積にあたる。組織に強く結合する薬物は、Vが大きい。

## コンパートメントモデル

2-compartmentモデルでは、**V1**が中心（血漿と速く平衡する組織）、**V2**が末梢の分布容積である。**Vss**は定常状態の分布容積で、2-compartmentモデルではV1 + V2になる。

## 抗体の場合

モノクローナル抗体は分布容積が小さく、V1は数Lのオーダーである。このサイトで再実装した公表モデルでは、pembrolizumabがV1 = 3.48 L、V2 = 4.06 L、nivolumabがV1 = 3.63 L、V2 = 2.78 Lである（[抗PD-1抗体の解析](../writing/fixed-vs-weight-dosing.html)）。

## 半減期との関係

1-compartmentモデルでは、半減期はln 2 × V / CLになる（[半減期](half-life-ja.html)）。[tarlatamabの解析](../writing/tarlatamab-summary-pk.html)は、分布容積を含む4つのパラメータを、公表された要約値からどこまで識別できるかを問う。

## 参照

- [Pharmacokinetics. StatPearls. NCBI Bookshelf.](https://www.ncbi.nlm.nih.gov/books/NBK557744/)
