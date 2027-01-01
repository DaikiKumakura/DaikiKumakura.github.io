Suppose I have 0.168 nM XTX500 in an assay well. At that concentration I expect half the maximal CD8 T-cell response, measured by STAT5 phosphorylation ([1](#ref-1)). What happens if I leave the XTX500 concentration alone and add 0.660 nM XTX501?

XTX500 is the unmasked version of XTX501, a PD-1–targeted interleukin-2 (IL-2) fusion protein. The mask limits IL-2 activity while leaving the PD-1 binding site available ([1](#ref-1), [2](#ref-2)). In a tumor, some molecules may have lost their masks while others still carry them. Both could bind PD-1 on the same cell.

I get two answers for the well. The signal stays at 50% of maximum, or it falls to 17%. The difference comes from what I assume the intact drug does once it binds.

## What the \(\mathrm{EC}_{50}\) leaves out

I used a simple concentration–response model for the normalized signal \(S\).

\[
S=\frac{A}{A+E(1+cM/K)}
\]

Here \(A\) is the local active concentration and \(M\) the intact masked concentration. I used the reported XTX500 \(\mathrm{EC}_{50}\) of 0.168 nM for \(E\), assuming XTX500 approximates the cleavage product. For \(K\), I used the reported PD-1 binding dissociation constant of XTX501, 0.165 nM ([1](#ref-1)). That gives me a concentration scale. The binding assay alone cannot tell me how much signaling I lose.

At \(c=0\), intact drug has no effect on the signal. At \(c=1\), I assume full competition in this equation. I chose 0.660 nM because it is four times \(K\). With \(A=E\), the signal is then \(1/(2+4c)\).

Now take the intact drug out of the well. Setting \(M=0\) removes \(c\) from the equation. I could measure the entire XTX500 curve perfectly and still have both answers.

## Does the longer half-life compensate?

Masking prolonged exposure in an animal study ([2](#ref-2)). My **question of interest** was whether this advantage could offset competition in tissue when the two products start at the same molar plasma concentration.

I used a spatial quantitative systems pharmacology (QSP) model. Its **context of use (CoU)** is to choose the next pharmacology experiment. The **quantity of interest (QoI)** is the 21-day mean CD8 signal after masked drug minus the corresponding mean after unmasked drug. A positive difference favors the masked product on this measure.

I simulated each product separately on 16 pretreatment tissue sections from non-small cell lung cancer ([3](#ref-3)). The sections supply the tissue layout. All drug concentrations and signals below are simulated.

**Table 1. Mean signal on a scale of 0 to 1, giving each section equal weight.**

| Competition | Masked | Unmasked | Difference |
| --- | ---: | ---: | ---: |
| None | 0.375 | 0.233 | +0.143 |
| Full | 0.155 | 0.233 | −0.077 |

I calculated the differences before rounding. Try moving the slider from 0.41 to 0.42. Then select section 13 and see whether the comparison still reverses.

<div id="model-panel" hidden style="margin:1.3em 0;padding:1em;background:#f4f8fa;border-block:1px solid #c9d7df;color:#1d3446;font-variant-numeric:tabular-nums">
<label for="competition"><strong>Competition, c</strong> &nbsp; <output id="strength" for="competition">1.00</output></label>
<input id="competition" type="range" min="0" max="100" step="1" value="100" style="width:100%;margin:0;accent-color:#205981;height:36px">
<div style="display:flex;justify-content:space-between;font-size:.87em"><span>0 · None</span><span>1 · Full</span></div>
<p>Signal in the example well &nbsp; <strong id="well"></strong></p>
<label for="section-choice">Tissue</label>
<select id="section-choice" style="font:inherit;max-width:100%;padding:.32em"><option value="0">All 16 sections</option></select>
<p>Mean signal over 21 days</p>
<div style="display:grid;grid-template-columns:auto 1fr auto;align-items:center;gap:.6em">
<span>Masked</span><div style="background:#dde6eb"><div id="m-bar" style="height:.88em;background:#205981"></div></div><span id="masked"></span>
<span>Unmasked</span><div style="background:#dde6eb"><div id="u-bar" style="height:.88em;background:#ad461e"></div></div><span id="unmasked"></span>
</div>
<p aria-live="polite" aria-atomic="true"><strong>Difference &nbsp; <span id="difference"></span></strong> &nbsp; <span id="higher"></span></p>
<button id="reset-model" type="button" style="font:inherit;padding:.25em .8em;cursor:pointer">Reset</button>
</div>

The mean difference changes sign at about \(c=0.41\). Only section 13 still favors masking at full competition. The crossing depends on the exposure assumptions. It has no established biological cutoff value.

<details>
<summary>Exposure assumptions and model checks</summary>
<p>I started both plasma curves at 62.5 nM and assumed exponential decay. I scaled a 3.4-day half-life from a monkey analogue by (70/3)<sup>0.15</sup> to get 5.45 days. For the unmasked comparator I multiplied this by the mouse half-life ratio of 1.3/6, giving 1.18 days <a href="#ref-2">[2]</a>. These are hypothetical human profiles. Matching the starting concentration gives the masked arm much more plasma exposure. Matching 21-day plasma AUC instead shifted the full-competition difference from −0.077 to −0.205.</p>
<p>Drug enters 2,838 regions at rates scaled by a vascular marker score. Neighboring regions exchange drug. Both forms leave at 1/day. I scaled cleavage at 0.25/day by a score based on MMP2, MMP9 and MMP14 RNA. RNA abundance is an uncertain proxy for enzyme activity. I weighted each region by area and a tumor marker score, then averaged over time and across sections.</p>
<p>The browser solves the transport equations in three-hour steps and reuses the resulting concentrations when you move the slider. Halving the step gave −0.079 at full competition. Replacing each section with one well-mixed region gave −0.083. The spatial detail changed the mean far less than the assumption about competition. These checks cannot establish which assumption holds in vivo.</p>
</details>

## What a day 7 biopsy would miss

<img id="section-film" src="shared/one-ec50-two-answers/day7.png" alt="Section 5. Unmasked signal peaks early near 0.8. Masked signal peaks near 0.24 and persists after the curves cross shortly after day 7.">

<button id="section-play" type="button" hidden style="font:inherit;padding:.35em .8em;cursor:pointer">Play 21 days</button>

**Figure 1. Simulated CD8 signal in section 5.** Each hexagon represents one region. Both maps use the same scale. The curves show section means. This [animation](shared/one-ec50-two-answers/section5.gif) stays at full competition regardless of the slider setting.

On day 7, I would see 0.23 and 0.26. A week later, I would see 0.19 and 0.006. By then the masked product looks much better. The early unmasked peak still gives it the higher 21-day average, 0.232 versus 0.187.

## The measurement I would make next

I would repeat the XTX500 curve on PD-1–positive CD8 T cells with several fixed concentrations of intact XTX501. I would also measure both forms during the assay. If the mask comes off in the well, the active concentration changes and the experiment answers a different question.

At 0.660 nM intact drug, the two models predict an apparent \(\mathrm{EC}_{50}\) of 0.168 or 0.840 nM. A shift in the curve would tell me more about competition than another estimate of the \(\mathrm{EC}_{50}\) for XTX500 alone. I would still need local concentrations of both forms before using the model to compare clinical doses. The signal here says nothing directly about tumor shrinkage.

[Results for 101 settings (CSV)](shared/one-ec50-two-answers/comparison.csv) · [Model code](shared/one-ec50-two-answers/simulation.js) · [Regional inputs](shared/one-ec50-two-answers/tissue.js)

## References

1. <a id="ref-1"></a>Xilio Therapeutics. [*Unleashing the Potential of Immuno-Oncology Therapies*, slide 10](https://xiliotx.gcs-web.com/static-files/0858e9cf-fd93-4938-8f02-396e622e8edf#page=10). PD-1 binding and CD8 T-cell pSTAT5 assays.
2. <a id="ref-2"></a>Eryilmaz E, et al. [XTX501, a tumor-activated PD1/IL2 bispecific molecule](https://xiliotx.com/wp-content/uploads/2024/04/AACR-2024-XTX501.pdf). AACR Annual Meeting, 2024. Preclinical pharmacology poster.
3. <a id="ref-3"></a>Behera V, et al. [Conserved principles of spatial biology define tumor heterogeneity and immunotherapy sensitivity](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE292299). NCBI Gene Expression Omnibus, GSE292299.

<script defer src="shared/one-ec50-two-answers/tissue.js"></script>
<script defer src="shared/one-ec50-two-answers/simulation.js"></script>
