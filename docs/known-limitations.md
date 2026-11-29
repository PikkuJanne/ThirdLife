# ThirdLife Setup Core known limitations

This page describes engineering evidence for the current standalone
Windows 11 client, native x64 candidate. It applies to the named builds
and environments. Candidate freeze, controlled pilot and stable
distribution have separate records.
[Product contract](product-contract.md) · [Release interface](../RELEASE_INTERFACE.md)

| Operation | Observed scope and remaining limit |
| --- | --- |
| Windows Update | The existing guest offered one update revision with an unsupported handler. Prepare saved the reason and reopened it with zero approvals and zero dispatches. Native download, installation and independent verification still require an eligible exact offer. [Guest update evidence](../artifacts/evidence/TL-0504/single-guest-inventory.md) |
| Recipient settings | Assisted Toggle Keys has exact review and reversal controls. Unelevated native state reads and the controlled route were verified. Actual recipient-approved setting mutation and reversal remain separate. [Toggle Keys evidence](../artifacts/evidence/TL-0701/toggle-keys.md) |
| Backup and restore | Assisted File History checks the selected local drive and can prepare, reopen and compare a protected sample after recipient review. A matching copy leaves backup pending until an actual File History backup and an attributable Windows restore of that sample can be verified. The recipient controls the destination and recovery material. [Sample continuity](../artifacts/evidence/TL-0702/reopen-sample.md) · [Restore attribution](../artifacts/evidence/TL-0702/restore-attribution-review.md) |
| Standalone MSI | The private 0.3.8 and 1.0.0 installed windows reopened the same saved job. The earlier private 0.3.6-to-0.3.8 lifecycle covered migration to schema 22. Canceled removal required exact reinstall to recover registration in both private versions. Production and adopted pilot artifact qualification remain open. [Installed windows](../artifacts/evidence/TL-0704/installed-private-windows.md) · [Earlier migration and recovery](../artifacts/evidence/TL-0704/schema-22-private-lifecycle.md) |
| Technical accessibility | The external Windows run observed keyboard continuity, UI Automation events and fractional wheel scrolling at the reported 240 DPI. Separate fixtures exercised scaled layouts and high contrast. Audible announcements, physical display usability and a broader assistive-technology matrix remain unobserved for the candidate. [External audit](../artifacts/audits/v0.1-accessibility.md) · [Accessibility requirements](../ACCESSIBILITY.md) |
| Hardware and resource measurements | The active reference machine completed the hashed in-memory assessment and the controlled slow-destination recovery check. Stable peak memory, temporary storage and cache growth budgets remain open. Minimum hardware, external lab and cross-hardware or peripheral certification remain outside this scope. [Resource measurements and constraints](../LOW_SPEC.md#5-resource-evidence) |
| Integration | Core operates within the B1 standalone boundary. Sibling integration and B4 compatibility remain outside this work. [Project boundary](../PROJECT_BOUNDARY.md) |
