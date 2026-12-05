# Exclusions — raised and out of scope

### X-01 — Photo for badges
- **Status:** excluded (deferred to next year)
- **Proof:** S3-012 (T-20, T-21): "Let's not do that now. Forget the photo for the moment, we'll talk about it next year." / "Okay, no photo."
  Supersedes the request S3-011 (C-07).

### X-02 — Laptops and IT equipment
- **Status:** excluded
- **Proof:** S3-026 (T-42): "IT does laptops, they have their own process, keep them out of this, please."

### X-03 — Replacement income (Ersatzeinkünfte) branch of the calculator
- **Status:** excluded
- **Proof:** onboarding concerns new employees paid a salary (S3-003, S3-006); the calculator's Ersatzeinkünfte branch, its tariffs G/Q
  and the question wordings "während oder vor Bezug der Ersatzeinkünfte" (S1-004, S1-069, S1-077, S1-081, S1-085, S1-089, S1-093,
  S1-103, S1-115) are not reached because `tax_income_type` is fixed to "Erwerbseinkommen" (D-12). Note: the spouse's replacement income
  is still covered by `spouse_has_income` (S1-014).

### X-04 — Source-tax systems of other cantons
- **Status:** excluded
- **Proof:** S3-007 (T-12, T-13): "For everybody I use Zurich ... that's what we do for now." — "We'll keep that for now." The brief also
  says to assume one source-tax system, Zurich's. Consequence: no canton is asked for source tax (the fund's `canton` is separate).

### X-05 — Social insurance (AHV)
- **Status:** excluded
- **Proof:** challenge brief (`docs/challenge-brief.pdf`): "We leave social insurance out." No source claim asks for AHV data.
