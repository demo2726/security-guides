# Evidence handling, recovery and limitations

## Recorded digest comparisons

| Comparison | Result |
| --- | --- |
| P2 hive starting versus ending records | 6/6 matched |
| P2 disk segment starting versus ending records | 21/21 matched |
| P4 ending disk records versus historical P2 endings | 21/21 matched |
| P4 memory start and end versus expected record | Both matched |
| P4 starting disk record | Not available |

These comparisons were recalculated from supplied records. MD5 describes the historical assignment's recorded algorithm; for new forensic acquisition and preservation, use an appropriate modern digest such as SHA-256 and maintain acquisition documentation. Matching stored records neither rehashes original evidence nor repairs a missing starting record.

## Partial recovery

The capstone documented seven incomplete candidate images and no complete one. Both original-size PNG candidates failed validation and decoding. A derived partial image was possible, but the candidate dimensions could not prove correspondence to the original attachment. No original recovered image or case-specific data is distributed.

## Negative results

An empty search output is limited to the search method and data available. A failed plugin or empty output is not evidence the relevant activity never occurred. The original investigation reported symbol-validation problems for scheduled tasks and a header-only network plugin output. Endpoint acquisition records and provider-side evidence were not independently available.

The private submission archive includes derived files and historical reports. Its evidence inventory hashes are distinct from original acquisition digests.
