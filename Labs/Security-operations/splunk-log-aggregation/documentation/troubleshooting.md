# Validation and troubleshooting

## Build verification

- Checked Ubuntu network identity, default route, storage and available memory before installing Splunk Enterprise.
- Corrected DNS to point to the domain controller and verified internal and external resolution.
- Verified receiver port TCP 9997 and the Windows forwarder's service state.
- Configured seven Windows event channels and Linux file monitoring; verified the destination through indexed data rather than relying on running service status alone.
- Configured pfSense UDP syslog on port 5514 and retrieved filterlog messages.
- Verified Splunk and the Linux forwarder were enabled and active through systemd. A separate reboot test was not captured.

## Case 1 - Historical ingestion worked, but recent Windows activity was missing

**Symptom:** DC01 returned historical events but no expected recent Windows activity.

**Reasoning:** Historical events plus working TCP connectivity suggested the collection path was functional. The time picker and event timestamps became the next area to investigate.

**Cause:** The DC01 clock differed by approximately 28,799 seconds from its upstream time source (roughly eight hours). The PDC emulator was following a policy-controlled NT5DS configuration and reporting Local CMOS Clock.

**Resolution:** Identified the winning Group Policy and PDC role. Created a targeted external NTP policy for DC01, refreshed Group Policy, restarted Windows Time and resynchronized. The course report documents sub-millisecond offset samples after correction.

**Validation:** [A controlled Windows Application event](../screenshots/03-windows-test-event.png) appeared within the last 15 minutes. The later [three-source search](../screenshots/02-recent-three-source-activity.png) also returned fresh DC01 activity.

**Lesson:** Time synchronization affects search visibility and event correlation. Correcting a clock does not rewrite previously indexed event timestamps. The DC-specific policy would need revision if the PDC role moved.

## Case 2 - Linux authentication log missing

**Symptom:** A controlled syslog message appeared, but auth.log was missing from historical results.

**Reasoning:** Syslog arrival implied that the transport worked. The forwarder service account could read auth.log; the monitor list contained only the syslog input.

**Resolution:** Corrected the missing auth.log monitor configuration with sourcetype linux_secure. The service account retained log-read permissions through the existing adm group.

**Validation:** Both Linux sources appeared in the [historical inventory](../screenshots/01-historical-source-inventory.png) and [recent search](../screenshots/02-recent-three-source-activity.png).

**Lesson:** Check file existence, readability, input configuration, forwarding destination and indexed data separately before changing permissions or network policy.

## Case 3 - DNS and installation issues

- A working gateway did not prove DNS was correct. Verified resolution through the domain DNS server and persisted the corrected NetworkManager setting.
- Avoided installing the full Windows Enterprise server on DC01 by selecting the appropriate Universal Forwarder package.
- Installed the missing curl dependency after package-script warnings, then checked executable presence and service startup.
- Corrected command syntax for the forwarding destination and monitor path.
- The Windows forwarder's local CLI login failed. No credentials were published or reset; indexed DC01 events and service status established operational forwarding independently.

## Reusable verification sequence

1. Verify the expected data source exists and the collector can read it.
2. Inspect input configuration and service state.
3. Verify the receiving endpoint and transport.
4. Compare an all-time source inventory with a recent search.
5. Confirm source timestamps and time synchronization.
6. Generate a uniquely identifiable benign marker and search within the correct window.
7. Document evidence and distinguish missing data from absent activity.

## Observed counts

The [CSV](observed-source-counts.csv) transcribes the 10 rows in the December 6 inventory, replacing the original Ubuntu hostname with a descriptive role. It contains aggregate counts only, not raw logs. The count sum is 243,096. The separate 15-minute screenshot shows 232 events; the December 22 all-time view shows 639,348. These are different snapshots and search scopes.

## Future hardening

Encrypted transport, protected web interface, granular access roles, log retention, backup/recovery, source freshness alerting and validated detections would all be appropriate follow-up work. They were not established by the recorded lab.
