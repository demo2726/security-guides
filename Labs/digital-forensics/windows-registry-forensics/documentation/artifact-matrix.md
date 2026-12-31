# Registry artifact interpretation matrix

| Record | Evidence semantics | Corroboration to seek |
| --- | --- | --- |
| SAM and ProfileList | Account identity within system and profile-mapping metadata | Security log and process ownership |
| UserAssist | Windows shell-associated activity | BAM, prefetch, application logs |
| BAM | SID-associated executable activity and recorded time | Process or event telemetry; may include background activity |
| Uninstall key | Configuration/installation information | Installer and executable activity |
| Run key | Configured startup mechanism | Actual runtime or launch evidence |
| RecentDocs and LNK | File references and metadata | Filesystem identity, actual content and access context |

The companion timeline records selected UTC values transcribed from the source Project 2 report. It deliberately removes account identifiers, file paths and case-specific application content. Compare timestamps only after identifying their semantics and time basis.
