Among patients with a molecular decline, how many also responded on imaging? A 2025 daraxonrasib poster reports that 66 of 73 patients evaluable for molecular response with RAS-mutant metastatic pancreatic cancer treated at 160–300 mg in the second line or later had a greater than 50% decrease in RAS variant allele frequency in circulating tumor DNA (ctDNA) ([1](#ref-1)). The poster does not cross-tabulate the molecular and imaging outcomes for those 73 patients.

## If the imaging response count in the same group were known

To quantify what is missing, suppose 20 of the 73 patients responded on imaging. If all seven patients without a molecular decline responded on imaging, 13 patients would have both outcomes. If all 20 imaging responders had a decline, the overlap would be 20. Enumerating the integer counts that keep all four cells nonnegative confirms that both extremes are possible.

Imaging response in the decline group could range from 13/66 to 20/66, or 19.7% to 30.3%. In the other group it could range from 0/7 to 7/7. Either group could have the higher imaging response rate. These bounds isolate the uncertainty from missing joint counts even if both margins were known for the same group. The count of 20 is illustrative.

## What the poster supports

The imaging and molecular results should be read with their respective analysis populations and dose conditions. Using the displayed imaging count as if it belonged to the 73 molecularly evaluable patients would conflate those populations. The 66/73 proportion describes molecular declines among evaluable patients. Assessing prediction of individual imaging outcomes requires linked observations from the same patients within a defined observation window.

## Data and code availability

Run `python analysis.py` from the [reproducibility ZIP](shared/daraxonrasib-ctdna-response-bounds/companion.zip) to regenerate the illustrative bounds.

## References

1. <a id="ref-1"></a> Revolution Medicines. (2025). *Daraxonrasib in patients with previously treated pancreatic ductal adenocarcinoma* [Poster presentation]. ASCO Gastrointestinal Cancers Symposium. [https://www.revmed.com/wp-content/uploads/2025/01/ASCO-GI-RMC-6236-poster-16Jan2025-FINAL-for-uploading.pdf](https://www.revmed.com/wp-content/uploads/2025/01/ASCO-GI-RMC-6236-poster-16Jan2025-FINAL-for-uploading.pdf) [Sponsor poster.]
