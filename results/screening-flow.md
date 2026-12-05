# Screening flow and reconciliation

Counts describe review progress. All source records remain available.

```mermaid
flowchart TD
    A["Archived database query hits: 33,428"] --> B["Citations after initial identifier matching: 19,648"]
    B --> S1["Identifier alias: 55"]
    B --> S2["Record assessed abstract: 8,141"]
    B --> S3["Record assessed full text: 968"]
    B --> S4["Record assessed review metadata: 606"]
    B --> S5["Record assessed species metadata: 266"]
    B --> S6["Record assessed title: 423"]
    B --> S7["Record assessed title only: 9,184"]
    B --> S8["Study family canonical: 2"]
    B --> S9["Study family linked: 3"]
```

Working citation count after exact identifier aliases: 19,593.
Study-family reconciliation and final human decisions are still open.
