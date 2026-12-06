Dario Amodeiの2024年の論考には、強力なAIが開発されてから5〜10年で医学が急速に進歩するという見立てと、その文脈での大半のがんの排除や、罹患率と死亡率が95%以上減る可能性に言及する。2026年9月の論考は、今後5〜10年で主要疾患の大半をAIが治癒させる可能性に言及する。後者は公開時点を起算点と読めるが、がんに限定した数値予測は示していない。両方とも、がんについての判定規則と数値確率を指定していない ([1](#ref-1)) ([2](#ref-2))。

## 起算点を置くと締切が動く

2024年の論考は、強力なAIが早ければ2026年に登場しうる一方、もっと遅れる可能性も述べる。以下は登場年を仮定した足し算である。2030年は日付の感度を見るためにここで置いた値である。

| Assumed trigger year | Year + 5 | Year + 10 |
|---:|---:|---:|
| 2026 | 2031 | 2036 |
| 2030 | 2035 | 2040 |

2026年9月を起算点と読む場合、5年後は2031年9月、10年後は2036年9月になる。起算年の選択は判定に含まれる診断年や追跡期間を変える。

## 採点できる条件を先に書く

例として、米国SEER登録地域で遠隔転移を伴う肺がんと診断された成人のうち、2030年診断コホートの5年相対生存率が2020年診断コホートを10パーセントポイント以上上回る、という別の問いを置く。がんの分類、遠隔転移の定義、対象地域、年齢標準化、両年共通の推定法、判定に使うデータの締切を事前に固定する。必要なデータが欠けるか公開が遅れた場合の判定保留の規則も定める。2030年末までの診断例について5年追跡の観察窓は2035年末までで、さらにデータ公開を待つ必要がある。相対生存率は集団の観察生存率を比較可能な一般集団の期待生存率で割った指標で、個々の患者の治癒やAIによる因果効果とは別の問いに答える ([3](#ref-3)) ([4](#ref-4))。

この事象に仮の確率0.70が事前登録されていれば、成立時のBrierスコア $(0.70-1)^2$ は0.09、不成立時の $(0.70-0)^2$ は0.49になる。元の発言にこの確率や判定規則を割り当てる根拠はない。公開データが追跡期限に達しても、発言そのもののBrierスコアは計算できない。

[計算コード](shared/ai-cancer-forecast-scoreability/companion.zip)

## 参照

<a id="ref-1"></a>
1. Amodei, D. (2024, October). *Machines of loving grace*. [https://darioamodei.com/essay/machines-of-loving-grace](https://darioamodei.com/essay/machines-of-loving-grace) [§§ Basic assumptions and framework, Biology and health.]

<a id="ref-2"></a>
2. Amodei, D. (2026, September). *We must pace the frontier*. [https://wemustpacethefrontier.com/](https://wemustpacethefrontier.com/) [Introduction.]

<a id="ref-3"></a>
3. National Cancer Institute. (n.d.). *Cancer prognosis*. [https://www.cancer.gov/about-cancer/diagnosis-staging/prognosis](https://www.cancer.gov/about-cancer/diagnosis-staging/prognosis)

<a id="ref-4"></a>
4. SEER Surveillance Research Program. (n.d.). *Measures of cancer survival*. [https://surveillance.cancer.gov/survival/measures.html](https://surveillance.cancer.gov/survival/measures.html)
