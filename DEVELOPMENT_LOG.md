# Development log

## 2026-11-19 — Chest X-ray manifest and leakage-checking foundation

Implemented a local, one-finding CSV/provenance audit with explicit positive/negative/uncertain/missing states; patient/study cross-split rejection; study ownership/image identity checks; exact byte and canonical decoded-pixel duplicates; safe root-relative paths; grayscale PNG/JPEG decode/dimension/raw-range checks and resource bounds. Reports omit patient/study IDs and image paths, preserving row-number evidence and source/data/code hashes. Constant images are warnings. Audit success is not training readiness, legal clearance, anonymization or disease performance.

Added original geometric synthetic fixtures, setup/schema/privacy documentation, ordered backlog, dependency declarations (including previously undeclared pandas used by the existing classification CLI), and daily/push/PR read-only GitHub validation with SHA-pinned actions. No patient images, restricted manifests, trained models or hand-entered performance metrics are included. Full tests, independent repeat-fixture audit, syntax and diff checks run before publication; hosted CI is followed after pushing.

Reviewed the four active labs plus signal-processing and tissue repository trees/provenance at exact commits recorded in docs/DATASET_AUDIT.md. They contain generated/illustrative examples or utilities, not a reusable chest X-ray dataset. Reviewed official CheXpert, its linked GitHub test-label release, MIMIC-CXR-JPG and candidate EEG/ECG/gait sources. Documented unresolved access/terms, label semantics, mismatched modalities and missing checksum/adapter work rather than downloading unreviewed data. Other repositories were not modified.

Pre-push validation: 35 tests passed with `python -m pytest -q`; two independently generated synthetic directories produced byte-identical audit JSON; compileall and diff checks passed. actionlint was unavailable; workflow pin/permission/trigger policy tests passed. No real-data download or clinical accuracy evaluation was run.

## 2026-11-20 — Study-label consistency and refreshed dataset inventory

Added a conservative one-finding study-label review gate for simultaneous positive/negative rows, with row-only evidence. Unknown states remain explicit and different studies may differ. Documented legitimate view-specific disagreements and the need to review official annotation granularity rather than automatically reconcile labels. Added six state-pair tests and a longitudinal-study boundary case. Existing tests continue to cover file/pixel duplicates, patient/study leakage, schema/path/decoder failures and deterministic synthetic audits.

Rechecked six current GitHub trees and the four labs' provenance files; updated exact reviewed commits in docs/DATASET_AUDIT.md. Found synthetic/illustrative data and utilities, no reusable chest X-ray images. External access/terms findings remain dated November 19; no acquisition, agreement acceptance, training or clinical metrics. Existing daily read-only workflow and active daily portfolio development already include this track.

Pre-push: full suite 42 passed; independently generated fixtures produce identical audit JSON; Python compilation and git diff checks passed. Workflow trigger/permission/action-pin tests passed. No website interaction changed in this increment.

## 2026-11-24 — Optional exact release-checksum gate

Added a caller-supplied SHA-256 inventory with exact manifest-path coverage, strict schema/algorithm/digest and duplicate-key validation; row-only mismatch findings and an inventory hash (explicitly null when omitted). Existing decoding/leakage/label checks remain independent. This is post-decode integrity checking, not official-origin proof or license/access approval. No real data acquired, no agreement accepted and no disease results generated. Public-release mapping/access review remains pending.

Validation: full suite 50 passed; correct inventories, lossless re-encoding mismatch, missing/extra/malformed/duplicate/unsupported inventories, optional-null behavior and CLI failure exit tested. Independent fixture audit reproduction, compilation and diff checks passed before publication. Existing read-only daily workflow and pin/permission tests retained. Hosted validation followed after pushing.


## 2026-11-27 — Canonical patient aliases and refreshed dataset evidence

Added optional exact declared-to-canonical patient mapping before patient-split and study-ownership checks. Multiple aliases for one patient now expose cross-split leakage; same-patient aliases can share a study within one split. Explicit one-level mappings reject chains/cycles, duplicate keys, missing/extra coverage and invalid identifiers. Reports retain row-only evidence, identity mode and mapping SHA-256, and do not claim identity proof or training readiness. Existing labels and splits are not rewritten.

Added 20 boundary/CLI/privacy tests; original fixture generation now emits a synthetic identity map and both daily independent audits exercise it. Refreshed the six current repository trees and provenance inventory, rechecked three PhysioNet candidate access sections and documented NIH hosting terms and remaining release/checksum/mapping prerequisites. No real image or model acquisition, agreement acceptance, paid access or disease metrics.

Pre-push validation: full suite 70 passed; independently regenerated mapped audits were byte-identical; compilation and git diff checks passed. Workflow policy tests verify daily/push/PR triggers, read-only permissions and pinned actions. actionlint is not installed, so no actionlint run is claimed. Hosted validation is followed after publication. Existing active 6 a.m. Phoenix portfolio automation includes this track; the repository's read-only synthetic check runs daily at 14:17 UTC.


## 2026-12-01 — NIH metadata/split preflight and official source review

Added strict documented-column-subset metadata/native-partition checks: exact scope coverage, duplicate images/list entries, declared numeric patient-ID normalization/leakage, native finding vocabulary and No Finding conflicts, explicit missing labels and AP/PA views. Aggregate/row-only reports retain local hashes and explicit not-assessed training readiness/no image adapter. No follow-up-to-study inference or negative-label conversion. Ten new tests plus updated workflow checks; original fixture generator and twice-repeated metadata audit now run in read-only scheduled CI.

Reviewed official NIH folder, README pages with metadata/split definitions, twelve-archive inventory and downloader source without executing it. Actual v2020 metadata bytes, release history/checksums and study mapping remain unverified. FAQ preview failed; initial download-listener misuse stalled and no successful download is claimed. No raw patient metadata, images, model fitting, agreement, paid access or clinical metric introduced. Source evidence and exact unresolved contract are recorded in docs/DATASET_AUDIT.md. Full pre-push suite 80 passed; independent fixture/audit repetition, compilation and diff checks recorded before publication. Existing action pin/read-only policy retained; hosted validation followed after publication.

## 2026-12-02

Metadata preflight rejects truncated optional columns as malformed rows, while permitting explicitly empty optional cells. Reports only row numbers; no identifier disclosure.

Next: retain predeclared comparisons; verify public release provenance before data integration.

Validation: 81 full-suite tests passed before publication; repeated independently generated NIH-shaped metadata audits and repeated synthetic image audits matched. Scoped diff and whitespace checks passed. Workflows unchanged; existing workflow policy tests passed. No real patient data, holdout tuning or clinical claims.
