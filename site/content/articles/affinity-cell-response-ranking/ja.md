Boltz-2は小分子とタンパク質の結合親和性を予測するモデルである ([1](#ref-1))。細胞アッセイの候補を選ぶ際、結合親和性の順位が正確だったとして、細胞内での標的占有も同じ順位になるだろうか。予測と細胞アッセイを組み合わせる試みも報告された ([2](#ref-2))。今回の計算は、候補ごとの対応データを用いた検証に先立ち、何が不足するかを二候補の仮想例で調べる。

## 親和性を正確に知っていても占有の順位は変わる

一対一の平衡結合を仮定し、遊離細胞内濃度を $C$、解離定数を $K_d$ とする。標的占有率は $C/(C+K_d)$ で、順位は $C/K_d$ で決まる。解離定数と濃度の単位はいずれもnMとする。

**表1.** 仮想の二候補における標的占有率。

| Candidate | Dissociation constant (nM) | Free intracellular concentration (nM) | Occupancy |
| --- | ---: | ---: | ---: |
| A | 10 | 1 | 9.1% |
| B | 50 | 50 | 50.0% |

候補Aの解離定数はBの5分の1である。両者の遊離細胞内濃度が等しければ、Aの占有率が高い。しかし、ここではAの濃度はBの50分の1で、占有率の順位は逆転する。占有率を直接推定できるのは、平衡と遊離濃度の仮定が成り立つ場合である。

## 細胞応答で検証するための分母

この例では、占有率と細胞応答の関係を推定していない。たとえ占有率から応答への変換が候補間で等しく、単調だと仮定しても、親和性のみでは細胞応答の向きを決められない。未知骨格での順位性能を調べるには、同じ標的・細胞条件で、予測値と実測応答を化合物単位で対応させた集合が要る。ここで扱った値はいずれもモデルの予測値や実測値ではない。

## データとコードの公開状況

[再計算用ZIP](shared/affinity-cell-response-ranking/companion.zip)で `python analysis.py` を実行すると表1を再現できる。

## 参照

1. <a id="ref-1"></a> Passaro, S., Corso, G., Wohlwend, J., Reveiz, M., Thaler, S., Somnath, V. R., Getz, N., Portnoi, T., Roy, J., Stark, H., Kwabi-Addo, D., Beaini, D., Jaakkola, T., & Barzilay, R. (2025, June 18). *Boltz-2: Towards accurate and efficient binding affinity prediction* [Preprint]. openRxiv. [https://doi.org/10.1101/2025.06.14.659707](https://doi.org/10.1101/2025.06.14.659707)
2. <a id="ref-2"></a> Beaini, D. (2026). *I ran Boltz-2 100 million times to check if it can simulate cell biology* [Technical report]. Valence Labs. [https://valencelabs.substack.com/p/i-ran-boltz-2-100-million-times-to](https://valencelabs.substack.com/p/i-ran-boltz-2-100-million-times-to)
