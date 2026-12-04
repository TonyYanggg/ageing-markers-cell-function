# Screening flow and reconciliation

Counts describe review progress. All source records remain available.

```mermaid
flowchart TD
    A["Archived database query hits: 33,428"] --> B["Citations after initial identifier matching: 19,648"]
    B --> S1["Duplicate resolution pending: 5"]
    B --> S2["Identifier alias: 55"]
    B --> S3["Record assessed abstract: 8,067"]
    B --> S4["Record assessed full text: 946"]
    B --> S5["Record assessed review metadata: 603"]
    B --> S6["Record assessed species metadata: 266"]
    B --> S7["Record assessed title: 433"]
    B --> S8["Record assessed title only: 9,273"]
```

Working citation count after exact identifier aliases: 19,593.
Study-family reconciliation and final human decisions are still open.

CORD subset after ITER-324: 156 records; 121 abstract-log rows (116 unique PMIDs, 5 DOI-only); 34 records still lack a provisional scope outcome; human sign-off remains pending for all 156. Full-text wait queue: 281.
