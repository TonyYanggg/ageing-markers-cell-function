# Screening flow and reconciliation

Counts describe review progress. All source records remain available.

```mermaid
flowchart TD
    A["Archived database query hits: 33,428"] --> B["Citations after initial identifier matching: 19,648"]
    B --> S1["Duplicate resolution pending: 5"]
    B --> S2["Identifier alias: 55"]
    B --> S3["Record assessed abstract: 8,064"]
    B --> S4["Record assessed full text: 946"]
    B --> S5["Record assessed review metadata: 603"]
    B --> S6["Record assessed species metadata: 266"]
    B --> S7["Record assessed title: 433"]
    B --> S8["Record assessed title only: 9,276"]
```

Working citation count after exact identifier aliases: 19,593.
Study-family reconciliation and final human decisions are still open.

CORD focus after ITER-323: 113 abstract-log rows (108 unique PMIDs; 5 DOI-only rows); 44 scope suggestions remain pending; all 156 human sign-offs remain pending. Full-text wait queue: 281. Evidence table: 179 studies/reviews, 239 contrasts, 569 measurements and 257 link assessments (L0=150, L1=104, L2=3, L3=0).
