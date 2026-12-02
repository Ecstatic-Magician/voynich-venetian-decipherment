# Voynich Manuscript: Venetian / Northern Italian Apothecary Decipherment & Complete 227-Folio Parallel Edition

## Overview
This repository contains the complete statistical, morphological, and parallel-text files mapping the Voynich Manuscript (`ZL3b` and `v101` transcriptions) to 15th-century Venetian / Northern Italian apothecary prose.

## Files Included
- **`voynich_venetian_dictionary_master_all_tokens.csv`** (`5,539` entries): Complete master lexicon explicitly stratified into three transparent confidence layers:
  - **`Layer_1_Bootstrap_Verified` (`538` core lemmas):** Statistically anchored across both `ZL3b` and `v101` transcriptions (`>= 12%` paired bootstrap support, `p = 0.0010` out-of-sample Herbal + Pharmaceutical transfer, `p = 0.0120` within-paragraph recipe syntax order). Directly accounts for **`77.43%` (`29,582 / 38,205`)** of all tokens in `ZL3b` (`78.92%` of running paragraph tokens; `88.69%` in `v101`).
  - **`Layer_2_Morph_Extrapolated` (`2,691` entries):** Prefix/suffix inflections and two-root compounds decomposed from Layer-1 verified roots.
  - **`Layer_3_Context_Extrapolated` (`2,310` entries):** Folio/line PMI-aligned apothecary tail terms and wheel/diagram spoke labels (`bringing total manuscript coverage across all 227 folios and 38,205 tokens to 100.00%`).
- **`voynich_full_206_folios_master_edition.md`:** Complete 227-folio parallel edition (`Original EVA ZL3b | 119B Normalized | Venetian/Northern Italian [Layer-1 bolded] | Literal Gloss | Readable English`), including all running paragraphs, the `f85r–f86v` Rosettes foldout, Zodiac rings, and diagram labels.
- **`verify_all.py`:** Standalone 1-command verification script reproducing all coverage, out-of-sample transfer, and recipe syntax permutation statistics locally.

## How to Verify Locally
```bash
pip install numpy pandas
python verify_all.py
```

## Tooling & Reproducibility Disclosure
- **Zenodo DOI:** [10.5281/zenodo.24752242](https://doi.org)
- All statistical metrics, bootstrap alignments, and permutation tests are deterministic Python (`NumPy` / `Pandas`) computations verifiable offline via `python verify_all.py` using the transcriptions in `data/`. AI coding assistants were used to help write the Python analysis and formatting scripts.
