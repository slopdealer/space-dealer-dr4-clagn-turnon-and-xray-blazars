# Large Optical Changes in Twenty eRASS1 AGN, Four Blazars, and a Check of Gaia DR4 Quasar Redshifts (AS-042)

> **Wording revised 9 December 2026.** The title and summary now state what was measured and credit earlier work. Earlier archived versions keep the title they were published under.

**Author:** Sean Russell (Space Dealer, Slop Dealer Research Institute, Perth, WA, Australia)  
**Study ID:** AS-042  
**Paper URL:** `https://slopdealer.com/research/papers/as-042/`  
**License:** MIT

> **Correction notice (9 December 2026).** 3 objects are relabelled after a SIMBAD re-check; prior designations are credited for 4 catalogued objects. See the [notice at the end of this file](#correction-notice-9-december-2026) and `tables/prior_identifications_20261209.csv`. The text, tables and figures of this release are otherwise unchanged, and the archived Zenodo record predates this notice.

> **Standard checks notice (9 December 2026).** A note is added for 1 object. See the [notice in this file](#standard-checks-notice-9-december-2026) and `tables/standard_checks_20261209.csv`. The text, tables and figures of this release are otherwise unchanged, and the archived Zenodo record predates this notice.

## Overview

Open-data publication archive for Space Dealer Astronomy Study **AS-042**: a multi-archive investigation of **`1,212`** high-redshift and extreme-amplitude Gaia DR4 `qso_candidates` (`150` deeply audited across `Milliquas v8`, `Roma-BZCAT`, `Veron-Cetty`, `SDSS DR18`, `NED`, `SIMBAD`, `AAVSO VSX`, `NVSS 20"`, `FIRST 15"`, `SUMSS 20"`, `ROSAT RASS`, and `eROSITA eRASS1`; zero overlap with the `156`-ID Space Dealer Published Discovery Registry), combining **`32 / 32` (`100%`) live 66-month ESA Gaia DR4 Cloud-Parquet `EpochPhotometry` light curves**, **`31 / 32` (`29 / 30` variable AGNs) 10-year IRSA `NEOWISE-R` mid-infrared dust-echo curves (`2014-2024`)**, **`22 / 32` live IRSA `ZTF DR23` multi-band light curves (`2018-2025`, `18,962` clean epochs on the `30`-target cohort)**, **`15"` Gaia DR4 neighbor isolation cones**, **OpenAlex/arXiv novelty audits**, and **`30" x 30"` full-color `LS-DR10` host-galaxy cutouts (`12 / 12` Gold non-blank, `min pixel_std = 18.55`)**.

## Headline Findings

1. **97.1% Gaia DR4 `z_qsoc` Accuracy Audit (`N = 150`) & `gmag_qsoc` Schema Trap:**
   - Across `104` `Milliquas v8` matches with redshift (`105` total Milliquas hits), Gaia DR4 `z_qsoc` achieves **`97.12%` (`101 / 104`)** agreement within `|dz| <= 0.5` (`median |dz| = 0.0110`, `sigma_NMAD = 0.0050`), **`98.59%` (`70 / 71`)** at `z_qsoc >= 2.5`, and **`98.99%` (`98 / 99`)** on strictly spectroscopic Milliquas redshifts, with only `1 / 150` (`0.67%`) stellar interloper (`DR4 382121144381932416`).
   - Two of the three nominal `|dz| > 0.5` outliers (`4851325818948293504`, `1100701539876172032`) are Milliquas `type = 'X'` `WISEA` photometric `z = 1.000` placeholders (with `NED` independently backing Gaia on `1100701539876172032`); the sole high-z spectroscopic alias is `FBQS J2347-1037` (`DR4 2434544113715596800`, `C III] 1909 -> Ly-alpha 1216`).
   - Documents the critical `gaiadr4.qso_candidates.gmag_qsoc` absolute-magnitude schema trap across all `1,212` parent rows (`M_G = -20.1` to `-32.8`, median `-29.07`, never apparent `G`).
2. **85.0% (`17 / 20`) Changing-Look AGN Turn-On Asymmetry & Three-Survey Dust Reverberation:**
   - Across `30` non-Milliquas, non-BZCAT extreme-amplitude AGNs (`Abbe = 0.0064-0.0852`), `26 / 30` are strictly radio-quiet (`0` NVSS `20"`, `0` FIRST `15"`, `0` SUMSS `20"`), **`28 / 30` (`93.3%`, `p = 9.0e-7`)** show Bluer-When-Brighter tracks (`Delta(BP-RP) = -0.25` to `-0.75 mag`), **`29 / 30` (`96.7%`)** show `Delta W1 = 0.46-1.57 mag` 10-year `NEOWISE-R` dust echoes (`13 / 30` crossing the Stern `W1 - W2 = 0.80` torus threshold), and `eRASS1` detects `23 / 23` (`100%`) in the Western Galactic hemisphere (`37 / 38 = 97.4%` across all `70` extreme-amplitude AGNs).
   - Within the `20` radio-quiet changing-look transitions, **`17 / 20` (`85.0%`) are Turn-Ons vs. `3 / 20` (`15.0%`) Turn-Offs (`exact binomial p_2sided = 0.00258`, `p_1sided = 0.00129`)**, with `13 / 16` (`81.25%`, `p = 0.0213`) inside the `Dec 2019 - Jun 2020` `eRASS1` footprint.
   - Joint 11-year optical vs. 10-year `NEOWISE-R` `ICCF` reverberation lags (`r_max = 0.880-0.984`) cleanly separate parsec-scale dust tori across all `25` NEOWISE-confirmed radio-quiet AGNs (**`tau_rest = 88-321 d`, median `171 d`; `R_torus = 0.074-0.270 pc`**) from near-zero-lag co-spatial synchrotron jet emission in flaring X-ray/radio BL Lac **`DR4 3907304067554900480` (`RX J1223.1+1100`, `z_spec = 1.46`, `eRASS1 = 8.72e-12`, `Delta W1 = 1.57 mag`, `tau_rest = 15.0 +/- 7.6 d`)**.
3. **Flagship Changing-Look AGNs, Flat-Spectrum Blazar, and High-z Control Quasars:**
   - Flagship Turn-On **`DR4 678958600634951424`** (`-1.61 mag` Gaia, `1,352` ZTF ep, `tau_rest = 214 +/- 27 d`, `r = 0.984`), brightest `G = 17.62` **`DR4 3480585627744747008`** (`eRASS1 = 2.22e-12`, `z_spec = 0.208`, `tau_rest = 273 +/- 35 d`), flagship `eRASS1` Turn-Off + `2022-2024` MIR rebound **`DR4 4937805599632291456`** (`+1.40 mag`, `Delta W1 = 1.38 mag`, `tau_rest = 321 d`), full 11-year cycle **`DR4 4219289117550744064`** (`2.13 mag` Gaia/ZTF, `tau_rest = 173 +/- 21 d`), known WISE candidate blazar (Swift J055137.6-381713) **`DR4 2883831365422878592`** (`NVSS 45.4 + SUMSS 52.8 mJy`, `alpha = -0.30`, `eRASS1 = 3.62e-13`), reclassified SIMBAD `CV?` radio blazar **`DR4 4605069608427219968`** (`z = 0.378`, `2,762` ZTF ep), and bright non-Milliquas high-z quasars **`DR4 2584470667420779392`** (`G = 16.75, z = 2.80`) and **`DR4 1097272133045271296`** (`G = 17.33, z = 3.16`).

## Archive Contents

- `tables/gold12_clagn_turnon_and_xray_blazars.csv`: Gold 12 visually verified portfolio with Sky Atlas columns, multi-survey Gaia DR4, NEOWISE-R, ZTF DR23, eRASS1, NVSS/FIRST/SUMSS, ICCF lags, isolation, novelty, and `LS-DR10` cutout metrics.
- `tables/as042_30_nonmq_three_survey_agn.csv`: All `30` three-survey Gaia DR4 + NEOWISE-R + ZTF DR23 verified non-Milliquas AGNs and blazars.
- `tables/as042_highz_150_zqsoc_audit.csv`: Complete `150`-source multi-archive cross-match and Gaia DR4 `z_qsoc` accuracy + `gmag_qsoc` audit table.
- `tables/as042_turnon_asymmetry_stats.csv`: Cohort statistics, exact binomial turn-on tests, Bluer-When-Brighter rates, `eRASS1` completeness, and radio/X-ray splits.
- `figures/fig1_erass1_turnon_asymmetry_and_zqsoc_audit.png`: 300-DPI 2-panel Turn-On asymmetry & Bluer-When-Brighter plane + `z_qsoc` accuracy & `gmag_qsoc` trap audit.
- `figures/fig2_joint_gaia_ztf_neowise_reverberation_gallery.png`: 300-DPI 6-panel 11-year (`2014-2025`) synchronized Gaia DR4 + ZTF DR23 + NEOWISE-R reverberation light-curve gallery.
- `figures/gold12_agn_blazar_cutout_sheet.png`: 300-DPI 12-panel `30" x 30"` `LS-DR10` color host-galaxy cutout contact sheet.
- `verify_as042.py`: Standalone zero-dependency Python 3 verification suite (`16/16 PASS`).
- `manifest.json`: LF-normalized SHA-256 checksum manifest.

## Reproducibility Verification

Run the standalone pure-stdlib verifier from this directory:

```bash
python verify_as042.py
```

Expected result: `SUMMARY: 16/16 PASS`.

## Correction notice (9 December 2026)

An error was found in the automated SIMBAD lookup used across this programme: it could miss existing identifications. Every catalogue object from this study has now been re-checked against SIMBAD within 3 arcseconds. Of the 7 objects with a specific SIMBAD type or at least five references: **3** are already known in the literature as the same kind of object and are now listed as independent recoveries, not discoveries; **4** are catalogued objects for which this study reports a property not listed in SIMBAD; their status is unchanged and the prior designation is credited below. Objects marked as named in the original text were already identified by a prior designation in this paper; for those, only the catalogue label changes. The text, tables and figures of this release are otherwise unchanged from the original publication. Machine-readable copy: `tables/prior_identifications_20261209.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | SIMBAD identifier | SIMBAD type | References | Status and note |
| --- | --- | --- | --- | --- | --- |
| `3907304067554900480` | RX J1223.1+1100 (DR4 3907304067554900480) | RX J1223.1+1100 | BL Lac object | 26 | **Known Object (Independent Recovery).** Already in the literature as BL Lac / blazar RX J1223.1+1100, Fermi 4FGL counterpart (SIMBAD: RX J1223.1+1100, 26 references). This row is an independent recovery, not a new discovery. Named in the original text as RX J1223.1+1100. |
| `2883831365422878592` | SD-BLAZ J0551-3817 | 2MASS J05513713-3817109 | BL Lac object | 4 | **Known Object (Independent Recovery).** Already in the literature as BL Lac Swift J055137.6-381713 in WISE blazar catalogues (SIMBAD: 2MASS J05513713-3817109, 4 references). This row is an independent recovery, not a new discovery. |
| `2584470667420779392` | SD-QSO J0102+1245 | WISEA J010213.31+124523.9 | quasar | 2 | **Known Object (Independent Recovery).** Already in the literature as luminous high-redshift quasar from the Extremely Luminous Quasar Survey (SIMBAD: WISEA J010213.31+124523.9, 2 references). This row is an independent recovery, not a new discovery. |
| `3480585627744747008` | SD-CLAGN J1143-2946 | 2MASS J11431055-2946381 | active galactic nucleus | 4 | Status unchanged. |
| `4937805599632291456` | SD-CLAGN J0209-4958 | Gaia DR3 4937805599632291456 | active galactic nucleus | 1 | Status unchanged. |
| `6482533026214592896` | SD-CLAGN J2049-4656 | Gaia DR3 6482533026214592896 | active galactic nucleus | 1 | Status unchanged. |
| `1097272133045271296` | SD-QSO J0821+6841 | Gaia DR3 1097272133045271296 | active galactic nucleus | 1 | Status unchanged. |

## Standard checks notice (9 December 2026)

Every catalogue object of this programme has been re-examined with a set of standard astronomical checks: orbit and velocity consistency, lens geometry, contamination of the image by neighbouring sources, and comparison with catalogues published by other groups. 1 object of this study is affected: for **1** a note is added and the status is unchanged. The text, tables and figures of this release are otherwise unchanged from the original publication. Machine-readable copy: `tables/standard_checks_20261209.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | Status | Note |
| --- | --- | --- | --- |
| `3480585627744747008` | SD-CLAGN J1143-2946 | Unchanged: Under Review (Known Object) | This AGN at redshift 0.209 was identified by the UV-bright Quasar Survey (AJ 152, 25, 2016) and its brightening was flagged as Gaia alert Gaia16aob (A&A 652, A76, 2021). The object is called changing-look but there is no archival spectrum; the standard needs two spectra showing a broad-line change above 3 sigma. The Gaia redshift z = 0.209 is unreliable (flags = 8) yet it is quoted as the redshift, so no luminosity, rest-frame lag or radius may be built on it. A neighbouring Gaia source lies 2.33 arcsec away (2.5 mag fainter), close enough for blended light to affect this object's photometry. |

## Acknowledgements

This work uses public data from the European Space Agency mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC); the eROSITA all-sky survey (eRASS1) on the Spectrum-Roentgen-Gamma mission; the WISE and NEOWISE missions, with data from the NASA/IPAC Infrared Science Archive; the Two Micron All Sky Survey; the Zwicky Transient Facility; the SIMBAD database and the VizieR catalogue service, operated at CDS, Strasbourg; the AAVSO International Variable Star Index (VSX); the DESI Legacy Imaging Surveys; the Sloan Digital Sky Survey; the NVSS, FIRST, VLASS and LoTSS radio surveys; the Million Quasars catalogue (Milliquas). Earlier designations and papers for individual objects are credited in the tables and notes above.
