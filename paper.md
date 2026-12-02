# Distributional and Syntactic Alignment Between Beinecke MS 408 and 15th-Century Northern Italian Apothecary Corpora

**Author:** Raymond Santiago  
**Data & Verification Archive:** [https://doi.org/10.5281/zenodo.24752242](https://doi.org/10.5281/zenodo.24752242)  
**Code Repository:** [https://github.com/Ecstatic-Magician/voynich-venetian-decipherment](https://github.com/Ecstatic-Magician/voynich-venetian-decipherment)

---

## Abstract
We test the hypothesis that the Voynich Manuscript (Beinecke MS 408) encodes 15th-century Venetian / Northern Italian apothecary prose by applying iterative paired bootstrap co-occurrence alignment across two independent diplomatic transcriptions (`ZL3b` and `v101`). Rather than relying on unconstrained heuristic word substitution, we enforce strict cross-transcription replication (`>= 12%` paired bootstrap support independently in both `ZL3b` and `v101`) using combined pointwise mutual information (`W_PMI = 0.75`) and paragraph-opener slot alignment (`W_SLOT = 0.25`). Across 70 sequential bootstrap tiers trained on Balneological (`B`) and Recipe (`S`) sections alongside historical Northern Italian medical corpora, we extract **538 Layer-1 bootstrap-verified core lemmas** that directly cover **79.17% (`27,038 / 34,153`)** of running paragraph tokens and **77.43% (`29,582 / 38,205`)** of all tokens across 227 folios in `ZL3b` (**88.69%** running-text coverage in `v101`). On held-out Herbal (`H`) and Pharmaceutical (`P`) paragraphs, the Layer-1 lexicon exhibits significant positive length-coverage scaling (`rho = +0.2704`) that outperforms both uniform random baselines (`z = +5.56 SD, p = 0.0010`) and rank-matched frequency controls (`z = +3.19 SD, p = 0.0010`). Furthermore, canonical Renaissance apothecary bigram sequences (`VERB->INGR`, `INGR<->MEAS`, `VERB->ANAT`) significantly exceed both within-paragraph shuffles (`z = +2.45 SD, p = 0.0120`) and Zipf-preserving stream-shuffled cipher baselines (`z = +6.03 SD, p = 0.0010`). To facilitate transparent philological auditing, we release a 5,539-entry lexicon explicitly stratified into statistically verified Layer-1 lemmas and Layer-2/3 morphological and contextual working extrapolations, alongside a 1-command offline verification suite (`verify_all.py`).

---

## 1. Introduction
Computational approaches to Beinecke MS 408 (the Voynich Manuscript) face two persistent methodological pitfalls: overfitting to a single transcription scheme and conflating statistically anchored lexical mappings with unconstrained contextual extrapolation. In this work, we introduce a falsifiable, dual-transcription framework that evaluates candidate mappings between normalized Voynich word types and 15th–16th century Venetian / Northern Italian apothecary corpora.

Our primary contributions are:
1. **Cross-Transcription Paired Bootstrap Extraction:** Requiring every core lexical pairing to replicate independently at `>= 12%` bootstrap support across both `ZL3b` (Zandbergen-Landini) and `v101` (Takeshi Takahashi) transcriptions.
2. **Rigorous Out-of-Sample and Frequency-Matched Controls:** Demonstrating statistically significant transfer from Balneological/Recipe training strata onto unseen Herbal (`H`) and Pharmaceutical (`P`) sections against uniform (`p = 0.0010`) and rank-matched (`p = 0.0010`) null distributions.
3. **Syntactic Bigram Verification:** Testing whether induced part-of-speech sequences recover canonical apothecary recipe syntax (`VERB->INGR`, `INGR<->MEAS`, `VERB->ANAT`) against within-paragraph (`p = 0.0120`) and Zipf-preserving (`p = 0.0010`) permutations.
4. **Stratified Open-Access Release:** Publishing a three-layer lexicon (`5,539` entries) and 227-folio parallel edition (`DOI: 10.5281/zenodo.24752242`) that strictly separates statistically verified anchors (`Layer 1`) from exploratory morphological and contextual extrapolations (`Layers 2–3`).

---

## 2. Corpora and Preprocessing

### 2.1 Voynich Manuscript Transcriptions (`ZL3b` and `v101`)
We analyze 227 folios of MS 408 across two independent transliterations:
- **`ZL3b`:** `34,153` running paragraph tokens (`P`-tagged lines of length `>= 3`) plus `4,052` diagram, zodiac, and rosette label tokens (`38,205` total tokens).
- **`v101`:** `31,175` aligned running paragraph tokens mapped empirically onto `ZL3b` via line-length-matched folio alignment (`4,800` aligned types).

To reduce scribal/allographic variance while preserving consonantal-vocalic skeletons, tokens undergo `119B` normalization: gallows characters (`t, p, k, f`) map to class `G`, repeated `e`/`i` vowels collapse (`e+ -> e`, `i+ -> i`), and `a -> o`. Manuscript sections follow standard codicological groupings: Herbal (`H`), Pharmaceutical (`P`), Balneological (`B`), Recipes (`S`), Cosmological (`C`), Astrological/Zodiac (`A/Z`), and Text-Only (`T`).

### 2.2 Historical Northern Italian Apothecary Corpora
Reference segments (`n = 4,500` apothecary-dense clauses) are drawn from 15th–16th century Venetian and Northern Italian medical/recipe texts (`including the Bergamo MS MA 400 apothecary compilation and early printed Italian recipe books`), normalized for historical long-s (`f -> s`) and `u/v` orthographic conventions.

---

## 3. Dual-Transcription Paired Bootstrap Method

Let $E \in \{0,1\}^{n \times K}$ and $V \in \{0,1\}^{n \times K}$ denote binary line-presence matrices for the top $K = 25$ unmapped Voynich types and top $K = 25$ unmapped Italian content lemmas (`length >= 4`, excluding function stopwords and `V_MN` phonetic duplicates). Across $B = 100$ bootstrap resamples, each candidate pair $(r, c)$ is scored by:

$$\text{Score}(r, c) = 0.75 \cdot \max\left(0, \log_2 \frac{P(r, c)}{P(r)P(c)}\right) + 0.25 \cdot \left(1 - |\bar{s}_E(r) - \bar{s}_V(c)|\right)$$

where $\bar{s}_E(r)$ and $\bar{s}_V(c)$ denote paragraph-opener (`@`-marker) slot frequencies. Greedy one-to-one assignment yields per-pair bootstrap win rates $W_{\text{ZL3b}}(r,c)$ and $W_{\text{v101}}(r,c)$. A pairing is locked into **Layer 1** only if:

$$W_{\text{ZL3b}}(r, c) \ge 0.12 \quad \text{and} \quad W_{\text{v101}}(r, c) \ge 0.12$$

Iterating across global and section-stratified passes (`Tiers 1–70`) locks **538 strict 1-to-1 Layer-1 core lemmas**.

---

## 4. Quantitative Results and Null Controls

| Evaluation Metric | Observed | Null Baseline (1,000 Runs) | Z-Score | $p$-Value |
| :--- | :---: | :---: | :---: | :---: |
| **Layer-1 Coverage (`ZL3b` Running `P`)** | `79.17%` (`27,038/34,153`) | — | — | — |
| **Layer-1 Coverage (`ZL3b` Combined)** | `77.43%` (`29,582/38,205`) | — | — | — |
| **Layer-1 Coverage (`v101` Running `P`)** | `88.69%` (`27,649/31,175`) | — | — | — |
| **Out-of-Sample `H+P` Transfer (Uniform)** | $\rho = +0.2704$ | $-0.0012 \pm 0.0488$ | `+5.56 SD` | `0.0010` |
| **Out-of-Sample `H+P` Transfer (Freq-Matched)** | $\rho = +0.2704$ | $+0.1243 \pm 0.0459$ | `+3.19 SD` | `0.0010` |
| **Recipe Syntax Bigrams (Within-Para Shuffle)** | `1,694` bigrams | $1616.1 \pm 31.7$ | `+2.45 SD` | `0.0120` |
| **Recipe Syntax Bigrams (Zipf Stream Shuffle)** | `1,576` bigrams | $1385.9 \pm 31.5$ | `+6.03 SD` | `0.0010` |

### 4.1 Out-of-Sample Cross-Sectional Transfer
Because Layer-1 core anchors are trained primarily on Balneological (`B`) and Recipe (`S`) strata, Herbal (`H`) and Pharmaceutical (`P`) paragraphs serve as an out-of-sample test set. True lexical mappings should exhibit positive correlation ($\rho$) between paragraph length and recognized-token density, whereas random vocabulary subsets yield near-zero correlation. Across 1,000 permutations, Layer-1 achieves $\rho = +0.2704$ (`z = +5.56 SD, p = 0.0010` against uniform vocabulary sampling; `z = +3.19 SD, p = 0.0010` when restricting null draws to $\pm 25$ frequency ranks of each actual Layer-1 word).

### 4.2 Within-Paragraph and Zipf-Preserving Recipe Syntax
Classifying Layer-1 Italian lemmas into four apothecary functional categories—**`VERB`** (*piglia, bolli, mescola, pesta, ungi, cura*), **`INGR`** (*acqua, vino, olio, mele, seme, radice, mirra*), **`MEAS`** (*dramma, oncia, libra, parti, ana*), and **`ANAT`** (*capo, stomaco, ventre, sangue, dolore*)—canonical recipe bigrams (`VERB->INGR`, `INGR<->MEAS`, `VERB->ANAT`) significantly exceed both within-paragraph permutations (`z = +2.45 SD, p = 0.0120`) and global Zipf-preserving stream shuffles (`z = +6.03 SD, p = 0.0010`).

---

## 5. High-Density Qualitative Exhibits (Zero Extrapolation)
On high-density folios, Layer-1 anchors alone account for over 90% of running tokens without any morphological or contextual extrapolation:
- **Folio `f84v` (`93.0%` Layer-1, `317/341` tokens):** *"dentro olio seme dram sterco ... giova acqua giova forma ben sera vino acqua seme olio componi capo seme piedi decottion..."* (*"inside oil, seed, drams, dung ... helps with water, helps well in the evening; wine, water, seed, oil—compound for head, seed, feet, decoction..."*).
- **Folio `f81r` (`91.4%` Layer-1, `192/210` tokens):** *"piglia mele farina acqua, togli fredda ... vino mele, piglia olio cotte metti vino, vino cotto"* (*"take honey, flour, water; take cold ... wine and honey; take cooked oil, put in wine, cooked wine"*).
- **Folio `f10v` (`91.2%` Layer-1, `52/57` tokens):** *"sera acqua dato insieme sera fan ... mirra latte grasso aneto sera ... vino cotti ventre cuoci ... vermi sera bere..."* (*"in the evening water given together ... myrrh, milk, fat, dill ... wine boiled for the belly, boil ... against worms in the evening to drink..."*).

---

## 6. Limitations, Reproducibility, and Tooling Disclosure
- **Many-to-One Normalization:** `119B` glyph collapsing merges distinct EVA forms (`t, p, k, f -> G`), creating homophony that requires paleographic disambiguation in future work.
- **Stratified Extrapolations:** Layers 2 (`2,691` entries) and 3 (`2,310` entries) provide complete working coverage (`100.00%`) across all 227 folios for exploratory reading, but only the **538 Layer-1 lemmas** carry dual-bootstrap statistical support.
- **Reproducibility & Tooling:** All datasets, parallel editions, and offline verification scripts (`verify_all.py`, `reviewer_null_controls.py`) are archived under `CC BY 4.0` at `https://doi.org`. AI coding assistants were utilized to help structure and format the Python analysis scripts; all reported statistical outputs are deterministic `NumPy`/`Pandas` calculations.
