# AI-assisted preparation trajectory (redacted)

Contributor: Xiarui Zhan | Peking University | proposer. AI assistance: OpenAI Codex.

This is a compact, dated and ordered work log, not a complete raw Codex session export. The live Codex conversation remains in the user's session. No API tokens, private email, local home path, or non-public personal data are included here.

## 2026-12-16, Asia/Shanghai

1. Resumed the pre-existing hot-carrier literature draft and confirmed this must be a separate proposal workspace; inspected the draft, checker specification, reference sources, and the already-submitted AA issue to align fields and contributor formatting.
2. Read the current OpenRSI Physics Commons `submit-problem.yml`, `CONTRIBUTING.md`, and `join.txt`. Confirmed the `[New problem]` workflow, required issue fields, source/open-problem expectation, license terms, and the requirement to obtain human authorization before public posting. The proposer had already explicitly authorized the submission in this conversation.
3. Rechecked issue search for `hot carrier`, `carrier cooling`, and `perovskite`; no exact duplicate appeared in the current Physics Commons issue search. Retained nearby PC-511 as an explicitly distinguished, partially resolved neighboring problem.
4. Compared the literature boundary: Fu et al. (2023) and Zhang et al. (2025) reviews state that slow-cooling mechanisms and high-density electron/hole hot-phonon responses remain unsettled; Hedley et al. (2018) already observed low-injection electron/hole asymmetry, so the proposed novelty was narrowed to its density/pump-energy dependence and predictive cross-observable theory.
5. Checked the Zenodo record metadata for DOI 10.5281/zenodo.4620859 (CC BY 4.0) and the St Andrews/DataCite record for DOI 10.17630/6f533425-f4b6-49c9-aa69-ea02692c6af0 (CC BY 4.0). Confirmed the mobility observable is not itself a temperature measurement.
6. Queried the NTU Dataverse API for DOI 10.21979/N9/VJGWT3; confirmed dataset license CC BY-NC 4.0 and located “Figure 3.rar.” Downloaded the archive, inspected its metadata, and extracted the deposited MAPbI3 TA CSV without modifying it. The local matrix parser found 512 wavelength rows, 677 time columns and 235,589 finite values. Recorded its third-party license separately.
7. Built the proposed answer schema and Python checker: strict grids, required provenance and mechanism fields, Hedley low-injection sanity range, separate nonnegative e/h/LO traces, and one global-calibration spectral score with an explicit wavelength holdout. Designed a calibration case and red-team cases for wrong time units, negative carrier energy, out-of-range known-limit times, and missing data.
8. Published the materials repository under `xiaruizhan` at https://github.com/xiaruizhan/mapi-hot-carrier-cooling. Opened Physics Commons issue [#1354](https://github.com/OpenRSI-Foundation/physics-commons/issues/1354) using the requested proposer line. Verified the public issue body, materials link, title, author, and open state through GitHub's API. GitHub returned 403 when applying the official `new-problem` label because this account lacks repository-administrator permission; the issue therefore remains without a label. The public issue has no comments yet and has not received an acceptance decision.

## Search and source notes

- Official materials read: `https://github.com/OpenRSI-Foundation/physics-commons/blob/main/.github/ISSUE_TEMPLATE/submit-problem.yml`, `.../CONTRIBUTING.md`, and `https://openrsi.foundation/openrsi-physics/join.txt`.
- Dataset metadata/API opened: `https://api.datacite.org/dois/10.17630/6f533425-f4b6-49c9-aa69-ea02692c6af0`, `https://zenodo.org/api/records/4620859`, and NTU dataset API `https://researchdata.ntu.edu.sg/api/datasets/:persistentId?persistentId=doi:10.21979/N9/VJGWT3`.
- Direct paper and survey links are enumerated in `sources.md`; only opened sources are cited in the proposal.
