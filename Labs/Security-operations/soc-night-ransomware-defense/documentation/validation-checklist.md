# Response validation checklist

Historical results and recommended follow-up are intentionally separated.

## Observed during the exercise

- [x] Inspected changed web content and located a pre-incident backup.
- [x] Copied original defaced content before replacement.
- [x] Verified restored file and backup digest equality and local HTTP content.
- [x] Reviewed Wazuh key-file events.
- [x] Preserved an SSH key file and recorded a digest before truncating the active file.
- [x] Verified zero-length active file and effective scoped SSH denial.
- [x] Recorded password rotation and reviewed privilege membership.
- [x] Reviewed endpoint protection and relevant Windows event records.

## Follow-up in an independently authorized lab only

- [ ] Recheck final key-file ownership and restrictive permissions, and required service-account privileges with the owner.
- [ ] Confirm denied account authentication fails and an approved administrator can sign in.
- [ ] Verify essential services and backup jobs remain operational.
- [ ] Confirm changes persist after restart and check for reappearance of suspicious keys.
- [ ] Investigate the original access vector and scope related accounts using authorized records.
- [ ] Compare Defender policy against an approved baseline; address disabled tamper protection according to organizational policy.
- [ ] Document any approved rollback, retest results, and handoff to the team.

Use read-only status checks first, retain evidence in restricted storage, and coordinate account or service changes before acting. This is a retrospective learning checklist, not a claim that these follow-up tests were performed.
