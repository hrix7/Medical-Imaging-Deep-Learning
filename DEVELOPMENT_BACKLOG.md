# Chest X-ray development backlog

## Completed — 2026-11-19

- Local image manifest/provenance audit with explicit label states, patient/study split leakage checks, file and decoded-pixel duplicates, image decoding/size/range checks and privacy-conscious reports.
- Original geometric fixture generator, full tests and read-only pinned-action daily/push/PR CI with repeat-audit verification.
- Repository/dataset inventory and official-source candidate review in docs/DATASET_AUDIT.md. No real-data acquisition or disease-performance claims.

## Completed — 2026-11-20

- Study-level definitive-label conflict review gate, seven additional boundary tests and refreshed six-repository dataset inventory. Unknown states preserved; different studies may differ.

## Ordered next work

1. Select an authorized chest X-ray release, complete terms/access/checksum/label review and implement a tested dataset-specific manifest adapter preserving official patient splits and uncertainty/missing states.
2. Review dataset-specific patient-ID mappings and annotation granularity; add image near-duplicate candidate review without leaking held-out labels into fitting. Optional canonical alias validation and study-label consistency are implemented; actual source mappings remain unverified.
3. Predeclare one finding and a small training-only baseline; use validation for thresholds and keep test data untouched.
4. Add measured per-label confusion, AUROC/AUPRC degeneracy rules and patient-level uncertainty before expanding disease labels.
5. Add verified, permission-cleared chest X-ray data-quality/evaluation views to the existing portfolio website. Generic synthetic score demos are not disease detection.

Keep the other four active labs developing. No paid compute, dataset agreements, restricted images or clinical deployment are authorized by this roadmap alone.

## Completed — 2026-11-24

Optional exact release-checksum inventory validation and row-only mismatch reporting (50 full-suite tests). Actual release access/terms/version/patient/label mapping remains the next prerequisite; supplied digests do not establish official origin.


## Completed — 2026-11-27

Optional exact canonical patient mapping detects aliases hidden behind different declared IDs; rejects ambiguous chains/cycles, invalid IDs, incomplete coverage and duplicate keys. Daily synthetic audits now exercise mapped identities. Refreshed six-repository data inventory and NIH source/access evidence. Next acquisition prerequisite is an exact accessible release, metadata/patient/split/label mapping and source checksums; no real images or disease metrics added.


## Completed — 2026-12-01

Official NIH folder/README/downloader inventory reviewed in the supported browser; metadata/native partition preflight added with original synthetic fixtures. Study IDs are not inferred from follow-up counters. Exact acquired v2020 bytes/schema, official checksums, release-log/label semantics and study mapping remain unresolved before the actual image adapter.

## 2026-12-02

Metadata preflight rejects truncated optional columns as malformed rows, while permitting explicitly empty optional cells. Reports only row numbers; no identifier disclosure.

Next: retain predeclared comparisons; verify public release provenance before data integration.
