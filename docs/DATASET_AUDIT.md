# Repository and dataset audit

Rechecked November 27, 2026 (six repository trees; four synthetic provenance documents). Read-only inspection of the listed default-branch trees and provenance/README files. This is a scoped inventory, not proof that every repository or historical file has been reviewed. No third-party data downloaded or license agreement accepted.

## Existing portfolio repositories

| Repository | Exact reviewed commit | Dataset finding |
|---|---|---|
| [AutoEEG-Research-Lab](https://github.com/hrix7/AutoEEG-Research-Lab) | `2ef50e1490fa64de244b11f58200f61857583ddd` | Generated EEG-like CSV; provenance explicitly says no public/patient data. |
| [CardioAI-Continuous-Benchmark](https://github.com/hrix7/CardioAI-Continuous-Benchmark) | `c12a00baf7aa4072eb1172910f8e1a85eaa67c72` | Generated subject RR CSV; not a real ECG dataset. |
| [Biomedical-Digital-Twin](https://github.com/hrix7/Biomedical-Digital-Twin) | `1084b3293c533710eeec90cfd5fe148d4c804bcd` | Generated Windkessel flow/pressure CSV; not patient measurements. |
| [Wearable-Gait-Fall-Risk-System](https://github.com/hrix7/Wearable-Gait-Fall-Risk-System) | `3a253c90079d6348ddd94d2b82924e948c6e237c` | Synthetic acceleration benchmark and teaching examples; not participant recordings. |
| [Biomedical-Signal-Processing](https://github.com/hrix7/Biomedical-Signal-Processing) | `778f359cf2d4a9a6348c3a77e6df7a79e44c7b54` | Signal utilities/input-format documentation; no reusable recording dataset found in current tree. |
| [3D-Pressure-Sore-Tissue-Model](https://github.com/hrix7/3D-Pressure-Sore-Tissue-Model) | `c9210b7a44e82fe03fd55f9f21e87485df088747` | Sanitized example CSV mixing one documented case and illustrative values; not chest X-ray data or a complete FEA export. |

The Medical-Imaging-Deep-Learning repository was inspected before this increment at commit `bea56012628afd1801a6593eb95e939c73e3a7eb`. It includes the local manifest audit alongside metric utilities, tests and an HPC template; no published dataset-specific training notebooks, patient images or model weights were found in the reviewed tree. Public README historical training numbers are not newly verified results. Other non-BME repositories were listed to locate relevant projects but not exhaustively searched or modified.

CheXpert and MIMIC findings below retain their November 19 review date. The NIH hosting documentation and three PhysioNet candidate release access/license sections were freshly checked November 27. No data were acquired.

## Official chest X-ray sources checked

- **CheXpert:** [official Stanford description](https://stanfordmlgroup.github.io/competitions/chexpert/) documents report-derived observations and blank/0/-1/1 label states. It links the current [Stanford AIMI/Redivis distribution](https://stanford.redivis.com/datasets/5yyj-1a9f6ap0x). That distribution page did not expose readable terms to this session; access agreement, precise release and redistribution rights remain unresolved. Do not infer license from a public GitHub README, leaderboard or paper.
- **Official GitHub test-label release:** [rajpurkarlab/cheXpert-test-set-labels](https://github.com/rajpurkarlab/cheXpert-test-set-labels) was reached through Stanford's official page. It describes a released test-set annotation collection and links images separately. This is held-out evaluation material, not a convenient training dataset. No test annotations/images were imported, no thresholds were tuned on them and no license clearance is implied.
- **MIMIC-CXR-JPG 2.1.0:** [official release](https://physionet.org/content/mimic-cxr-jpg/2.1.0/) and [license](https://physionet.org/content/mimic-cxr-jpg/view-license/2.1.0/). The release lists credentialed access, signed DUA, required CITI training and PhysioNet Credentialed Health Data License 1.5.0. Access is not available merely because associated code is public on GitHub. No credentials, agreement acceptance or data acquisition was attempted. Its mapping and official patient/study splits must be reviewed before writing an adapter.

### NIH candidate — November 27 review

The [official Google Cloud NIH Chest X-ray documentation](https://docs.cloud.google.com/healthcare-api/docs/resources/public-datasets/nih-chest) identifies NIH-provided PNGs and Google-provided DICOM conversions. It describes unrestricted image use with attribution: link the [NIH download site](https://nihcc.app.box.com/v/ChestXray-NIHCC), credit NIH Clinical Center, and cite Wang et al., *ChestX-ray8: Hospital-scale Chest X-ray Database and Benchmarks on Weakly-Supervised Classification and Localization of Common Thorax Diseases*, CVPR 2017, pp. 3462–3471. This is stronger image-terms evidence than an unofficial GitHub mirror.

The Cloud Storage route is requester-pays; no billing project or paid access was used. The NIH Box endpoint did not expose a readable file inventory in this session. Exact release/version, metadata files, patient/study/split mapping and official source checksum inventory remain unverified. Google also describes separate expert-label subsets with their own validation/test composition and citations; these must not be conflated with original report-derived labels or used for training/tuning. No forms, agreements, image downloads or label imports were completed. Prefer reviewing the original PNG distribution next; this gate does not handle DICOM.

NIH is a candidate for the next metadata review, not an integrated dataset. No chest X-ray dataset is selected or cleared for integration yet. No file-level source data checksums have been verified because no real images were acquired. The new tool computes file/pixel checksums for authorized local inputs; this does not substitute for checking an official release checksum manifest. The immediate next step is choosing an accessible release and documenting its precise terms/version/mapping, then implementing a tested adapter without changing uncertainty into negative labels.

## Candidates for the other active projects

These are **candidate extensions**, not integrated datasets or completed real-data benchmarks. Release pages were rechecked November 27, including their displayed access/license sections; linked license text retains the original November 19 review. Each listed PhysioNet release displays open access under Open Data Commons Attribution License v1.0; attribution and other license obligations still apply. Check source files/checksums and subject mappings before ingestion; keep real data and synthetic reports separate.

| Project | Candidate official release | Suitability and remaining work |
|---|---|---|
| EEG | [EEG Motor Movement/Imagery 1.0.0](https://physionet.org/content/eegmmidb/1.0.0/) · [license](https://physionet.org/content/eegmmidb/view-license/1.0.0/) | EEG/subject-grouped recording format requires channel, unit, task and split review. It does not provide the synthetic benchmark's independently known injected-artifact truth or seizure labels. |
| CardioAI | [MIT-BIH Arrhythmia Database 1.0.0](https://physionet.org/content/mitdb/1.0.0/) · [license](https://physionet.org/content/mitdb/view-license/1.0.0/) | Requires a reviewed WFDB/R-peak/annotation-to-RR adapter and patient grouping. Record IDs must not automatically be treated as unique patients. Generator regular/irregular labels are not clinical annotation mappings. |
| Gait | [Gait in Neurodegenerative Disease 1.0.0](https://physionet.org/content/gaitndd/1.0.0/) · [license](https://physionet.org/content/gaitndd/view-license/1.0.0/) | Force-sensitive-resistor signals and derived stride time series, not acceleration magnitude. Useful for a separate stride-analysis extension after subject/units/event mapping review; not direct validation of the synthetic acceleration detector or fall prediction. |
| Digital Twin | No directly suitable paired flow/pressure calibration dataset established in this review | Do not substitute an arbitrary ECG/pressure dataset for the model's required flow/pressure channels, aligned units, initial conditions and consent/access review. Continue synthetic analytic checks until a suitable source is verified. |

The public pages are source evidence; their literature/model scores are not this portfolio's measured performance. No other upstream repository was changed just to record a dataset suggestion. This audit is kept with the chest X-ray foundation so the daily portfolio schedule can follow up coherently.


## Scope of November 27 GitHub refresh

Resolved all six table entries through connected GitHub default-branch trees. Read the four labs' current `DATA_PROVENANCE.md` at matching local commits, the signal examples policy and tissue example CSV. The four lab CSVs remain generated; gait also has teaching examples. Signal processing still has no recording dataset in its current tree, and the tissue CSV is not a radiograph dataset. This inspection does not establish absence of data in all Git history, releases, LFS objects, external links or other repositories. No data from another project were repurposed as chest X-rays. Unrelated repositories were not modified.

The EEG, MIT-BIH and gait candidate release pages still show open access under ODC Attribution v1.0. No files or source checksum inventories were downloaded or verified; adapters, modality suitability and participant mappings remain prerequisites. The optional canonical patient map now provides an engineering gate for reviewed record aliases, but does not supply those source identities or certify any release.


## December 1 — Official NIH inventory and metadata/split contract

The official [NIH Box folder](https://nihcc.app.box.com/v/ChestXray-NIHCC) is readable through the supported browser, overcoming the JavaScript-only text-reader limit. The root visibly lists [Data_Entry_2017_v2020.csv](https://nihcc.app.box.com/v/ChestXray-NIHCC/file/219760887468), [train_val_list.txt](https://nihcc.app.box.com/v/ChestXray-NIHCC/file/256056636701), [test_list.txt](https://nihcc.app.box.com/v/ChestXray-NIHCC/file/256055473534), README, FAQ and release-log PDFs. A visible folder inventory is not an immutable release or content checksum.

The [official README](https://nihcc.app.box.com/v/ChestXray-NIHCC/file/220660789610), displayed as updated November 5, 2018, was read in the browser. It describes 112,120 frontal PNG images, 30,805 unique patients, report-mined multilabel findings and patient-level separation of train/validation versus test. Its metadata description includes image/finding/patient/view and follow-up fields; it does not document a study-ID field. Do not turn a follow-up counter into a verified study identity. The README refers to Data_Entry_2017.csv while the current folder lists the v2020 filename updated in 2025: actual bytes/version/schema still require acquisition and release-log review. Its historical annotation-quality estimates are not portfolio model performance.

The [images folder](https://nihcc.app.box.com/v/ChestXray-NIHCC/folder/37178474737) showed twelve archives and a [download script](https://nihcc.app.box.com/v/ChestXray-NIHCC/file/371647823217). The script was read, not run. It lists twelve URLs and asks the reader to check checksums, but contains no expected digest values in the viewed source. No checksum inventory was visible in that folder listing; that does not establish absence elsewhere. FAQ preview failed, and a download-listener attempt stalled before any download action; no successful PDF, metadata, split or image download is claimed. No agreement, login, paid cloud project or broad downloader execution occurred. Google Cloud image-use/attribution guidance was rechecked; its requester-pays route remains unused.

Added a local NIH-shaped metadata preflight against the documented column subset, with synthetic fixtures only. It checks exact supplied split-list coverage, duplicates, declared patient leakage (numeric IDs normalize leading zeros), native finding-token vocabulary/conflicts and frontal views. Missing findings stay missing; labels are not converted into negatives or clinical truth. Reports contain aggregate counts and row-number findings, not image/patient IDs. Local input hashes record reproducibility, not official authenticity. This is not an image manifest adapter, image audit or training-readiness clearance. Exact release/checksums, updated label semantics, study mapping and patient-disjoint train/validation subdivision remain prerequisites.
