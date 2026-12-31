[Overview](../README.md) / Code samples · [Historical validation](../docs/verification.md)

# Two small checks you can inspect

I wrote these illustrations for the portfolio using invented inputs. They are separate from the private application. Neither example needs an account, a network connection, a dataset or a running service.

## Python · Find a gap without sorting away a problem

[Read observations.py](observations.py)

A five-minute sensor feed delivers readings at minutes 0, 5, 15 and 20. The function returns **1** because minute 10 is missing. It uses a single pass, normalizes aware timestamps to UTC and rejects duplicates, reversals and off-grid samples. Sorting first would conceal an ordering failure.

```console
python observations.py
1
```

The caller must choose a continuous sampling window. Planned downtime needs a calendar-aware policy. A single observation alone cannot establish completeness outside the observed range.

## PowerShell · Explain why an inventory differs

[Read Compare-Inventory.ps1](Compare-Inventory.ps1)

Two in-memory maps have equal counts. Comparing their lengths would miss a changed version, a missing entry and an unexpected one. The function returns a Boolean and a sorted list of discrepancies.

| Field | Expected sample result |
|---|---|
| Matches | False |
| Issues | changed catalog, missing summary, unexpected notes |

The example uses ordinary PowerShell hashtable key matching and case-sensitive string values. A real artifact verifier would also need trusted digests, file identity checks and a policy for changing files.
