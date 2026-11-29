# TL-0705 stable support and reporting proposal

This is preparation for the accountable TL-0710 decision. The repository
and existing private packages retain their current status. Use the exact
frozen candidate and the pilot evidence when completing the decision.
[Release requirements](../../../TASKS.yaml) · [Current support guidance](../../../docs/support.md) · [Release interface](../../../RELEASE_INTERFACE.md)

## Current reporting availability

On 29 November 2026 the active Windows 11 native x64 host ran:

```powershell
gh repo view PikkuJanne/ThirdLife --json nameWithOwner,visibility,defaultBranchRef,hasIssuesEnabled
gh api repos/PikkuJanne/ThirdLife/private-vulnerability-reporting --jq .enabled
```

The intended repository reported `PUBLIC`, default branch `main`, and
`hasIssuesEnabled: true`. Private vulnerability reporting returned
`false`. Both read-only queries completed in 18.099 s. Earlier observations
are retained in the claim index. The checks changed no setting, sent no
report and read no report contents. The public issue tracker is visible
to others. Continue keeping vulnerabilities, diagnostic files and
workshop or recipient data in local custody pending an authorized route.
[Reporting history](claim-evidence.md#reporting-and-release-status) · [Current security policy](../../../SECURITY.md#2-supported-reporting-path)

## Proposed stable terms

| Decision | Draft for TL-0710 |
| --- | --- |
| Supported versions | The exact Core 1.0 stable distribution approved at TL-0710, on eligible Windows 11 client native x64. Record the release tag, application and MSI version, installer SHA-256, and supported Windows scope from the freeze record. Identify any subsequently supported patch separately before distribution. Private 0.3.x artifacts and the controlled pilot retain their existing terms. |
| Maintenance window | Propose 90 calendar days of initial maintenance from the first approved public distribution. Publish the actual start and end dates after the support owner accepts the window and staffing. Review any extension, successor version or end-of-support notice with that owner. Triage would be best effort during the maintenance window. |
| Ordinary support | Use the PikkuJanne/ThirdLife issue tracker only for non-sensitive questions and synthetic reproductions, subject to support-owner approval and monitored triage. Keep diagnostic archives local until a separately approved case channel and recipient are recorded. Keep partner cases on the contact and transfer route recorded for their pilot. |
| Confidential vulnerability reporting | Propose GitHub Private Vulnerability Reporting in the PikkuJanne/ThirdLife repository, reached through **Security and quality** and **Advisories**. An authorized administrator would enable it after the channel and staff scope are approved. Verify availability and the named handler's notification settings before publishing the route. |
| Responsible roles | Record the maintenance owner and the named security/privacy handler who can receive and manage reports. Accountable owners confirm coverage, capacity and the disclosure procedure before those commitments appear in release documentation. |

The duration is a proposal for an initial maintenance period. The
authorized release date, exact artifacts, assigned owners, case transfer
route and approval of any response terms remain open. GitHub documents
the proposed report intake and maintainer notification behavior.
[GitHub configuration guidance](https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/configure-vulnerability-reporting/configure-for-a-repository) · [GitHub report handling](https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/fix-reported-vulnerabilities/manage-vulnerability-reports) · [Pilot incident procedure](../../../docs/pilot/support-and-incident.md)

## Proposed handling procedure

1. Stop the affected operation after a possible trust or data incident.
   Preserve the current job and its unresolved state in workshop custody.
   Start the case with the affected application version, package hash
   where relevant, safe observed symptoms and a synthetic reproduction
   when available.
2. The named handler reviews the case in the approved private channel,
   confirms which release or exposure is affected and records the
   minimum sanitized facts needed to investigate. Request more details
   only when required. Keep workshop reports, full device identifiers,
   credentials, recovery materials and personal files in existing custody.
3. Where a separately approved case needs diagnostics, review and verify
   the exact sanitized archive locally before forwarding to the authorized
   recipient. Restrict access to assigned handlers. Follow the approved
   handling guidance for exported copies, including deletion at case
   closure and within 30 days absent a documented need. The operator and
   support recipient control copies beyond the application.
4. Coordinate remediation and disclosure with the assigned security and
   release authorities. Advise users of the safe affected-version scope,
   available mitigation, and exact verified replacement when available.
   Publish an advisory only after the applicable disclosure decision.

[Stop-work and export procedure](../../../docs/support.md) · [Approved privacy and retention guidance](../../../docs/privacy/privacy-model.md#proposed-default-retention-guidance) · [Public advisory guidance](https://docs.github.com/en/code-security/concepts/vulnerability-reporting-and-management/coordinated-disclosure)

## Evidence still needed for the affected claims

| Claim | Evidence or decision that reopens it |
| --- | --- |
| Recipient Toggle Keys native change and reversal | TL-0701 exact recipient-approved operation and independent native readback after apply and reversal. Keep the earlier native read and controlled results in their own scope. |
| File History configured and restore verified | TL-0702 authorized destination, real backup, and attributable Windows restore of the harmless sample. Reopening and byte equality remain useful findings for the sample workflow. |
| Stable installer operation and data preservation | TL-0704 applicable installed-window, upgrade, repair, removal and recovery results against exact artifacts, and TL-0708 frozen candidate identity. Reuse private MSI observations for their recorded version and operations. |
| Stable resource budgets | Run the applicable candidate workload and measure the named resource. Use the active reference-machine profile and workload identity. |
| Broader accessibility observations | The current technical results cover the tested controls and conditions. Audible perception and unexercised assistive technology remain explicit evidence limits. |
| Confidential reporting available and maintained | Approved staffed scope, authorized activation of the named route, and observable intake availability. The current disabled setting limits the channel availability claim. |
| Pilot exposure and stable release | TL-0611 exact pilot artifact, named contact and permitted transfer, and actual pilot exposure decision. TL-0710 exact stable candidate, accountable dispositions and distribution decision. Candidate construction, technical qualification and evidence preparation proceed under existing engineering authority. |

[Evidence and original limits](claim-evidence.md) · [Stable verification matrix](../../matrices/core-1.0-stable.md)

## Documentation verification

On 29 November 2026 the active Windows 11 native x64 host reviewed this
documentation from base `c5df5d9d3dc54ed2581364a864f503dabbb21863`.
The comparison against the private 0.3.8 archive source
`11d2b792fbaefd23ebd374e4e67d1cd2777f50d2` found no changes under
`src` or `eng`, or in `global.json` or `NuGet.Config`.
The claim review retained the different workload, artifact identity
and environment for each referenced observation.

`python tools/validate_bundle.py` passed in 4.337 s with 97 tasks
and eight milestones, using its custom structural validation.
The focused `PrivacyDocumentContractTests`, `SecurityDocumentContractTests`
and `TestingDocumentContractTests` document cases passed in 1.232 s.
A local Markdown path and fragment check resolved 63 references in
four changed documents, including 13 heading anchors, in 0.054 s.
The reading-order review follows repository status, proposal,
handling, reopening conditions and verification. These are
documentation checks and reuse of cited runtime results.
