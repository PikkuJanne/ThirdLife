# ThirdLife Setup Core support

ThirdLife Setup Core is in active development. Current packages are private
engineering artifacts. Stable version coverage, the maintenance window and
an approved recipient contact are pending the stable-release decision.
Use the release interface to check the package's status before sharing it.
[Release interface](../RELEASE_INTERFACE.md) · [Known limitations](known-limitations.md)

## When to stop work

Stop the affected operation if the reported package or publisher changes,
an unexpected privileged action appears, an independent check fails,
or data may have been exposed. Keep the current job and its saved
disposition. Reopen the same job after interruption and read the Verify
or Handover state before retrying. Leave the device in workshop custody
while a required handover check remains unresolved.
[Operator runbook](pilot/operator-runbook.md)

## Prepare a support record

1. Open the affected job. In **Handover**, choose **Preview support
   archive** and review both files, the ZIP size and the digest.
2. Enter your workshop operator code and approve the exact preview.
   Select **Choose folder and export** and choose a local location for
   the protected `ThirdLifeSupport` folder.
3. Check the publication status before sharing. If the job shows an
   unconfirmed archive, follow the recovery procedure below.
4. Share the confirmed, reviewed copy only through the route authorized
   for that workshop or recipient. Keep passwords, recovery material,
   device identifiers, full workshop reports and personal files in
   their existing custody.

## Recover an interrupted export

If the current window offers **Retry saving the export record**, use it
to finish recording the publication. After reopening the job, select its
code under **Unconfirmed support archive**, enter your workshop operator
code, and select **Choose original folder and verify archive**. Choose
the same local parent folder you selected for the export. ThirdLife checks
the existing ZIP against the saved digest and records who verified it.
An inaccessible, missing or changed copy keeps the export unconfirmed.
Keep any related copy in local custody while its result is unconfirmed.
[Verified recovery](../artifacts/evidence/TL-0606/reopened-support-recovery.md)

## Contact and reporting

For an authorized pilot, use the contact and transfer channel in the
pilot exposure record. For a suspected vulnerability, keep the report
private and follow the security reporting guidance. ThirdLife saves the
archive locally. The workshop controls who receives a copy and keeps it
in local custody until a permitted channel is available.
[Security reporting](../SECURITY.md#2-supported-reporting-path) · [Pilot incident procedure](pilot/support-and-incident.md) · [Data preservation](uninstall-and-data-preservation.md)

The resource evidence lists the reference machine, hashed assessment
workload, and simulated destination delay alongside their measured results.
[Measured resource behavior](../LOW_SPEC.md#5-resource-evidence)
