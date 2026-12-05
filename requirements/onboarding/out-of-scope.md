# Out of scope — onboarding

Raised in the sources and deliberately excluded, with proof. Do not build these.

### X-01 — Photo for badges
- **Status:** excluded (deferred to next year)
- **Context:** Anna first asked "Could the form ask for a photo?" for badges (S3:T-18), then withdrew it.
- **Reason for exclusion:** "Let's not do that now. Forget the photo for the moment, we'll talk about it next
  year." — "Okay, no photo." (S3:T-20, S3:T-21). The badge system changes next year.
- **Affects:** no item.
- **Sources:** S3:T-17, S3:T-18, S3:T-20, S3:T-21

### X-02 — Laptops and IT equipment
- **Status:** excluded
- **Reason for exclusion:** "IT does laptops, they have their own process, keep them out of this, please." (S3:T-42)
- **Affects:** no item.
- **Sources:** S3:T-41, S3:T-42

### X-03 — Replacement income (Ersatzeinkünfte) branch of the calculator
- **Status:** excluded
- **Context:** the calculator's first question splits "Erwerbseinkommen" from "Ersatzeinkünfte" (S1:incomeType).
  The Ersatzeinkünfte branch asks no personal questions and gives tariff G / Q (S1:leaf:5, S1:leaf:52); several
  cross-border questions have an "während oder vor Bezug der Ersatzeinkünfte" wording.
- **Reason for exclusion:** onboarding is about new employees paid a salary (S3:T-10, S3:T-12); `tax_income_type`
  is fixed to "Erwerbseinkommen" (D-12), so this branch and its wordings are never reached. The spouse's
  replacement income is still covered by `spouse_has_income` (S1:partnerEmployed).
- **Affects:** `tax_income_type`
- **Sources:** S1:incomeType, S1:leaf:5, S1:leaf:52, S1:partnerEmployed, D-12

### X-04 — Source-tax systems of other cantons
- **Status:** excluded
- **Reason for exclusion:** "For everybody I use Zurich, by the way. I know it's not exactly how it works, but
  that's what we do for now." — "Understood. We'll keep that for now." (S3:T-12, S3:T-13). The challenge brief also
  says to assume one source-tax system, Zurich's. Consequence: no canton is asked for source tax; the fund's
  `canton` is a separate question.
- **Affects:** `canton` (not used for source tax)
- **Sources:** S3:T-12, S3:T-13

### X-05 — Social insurance (AHV)
- **Status:** excluded
- **Reason for exclusion:** the challenge brief (`docs/challenge-brief.pdf`) says "We leave social insurance out."
  No source asks for AHV data.
- **Affects:** no item.
- **Sources:** challenge brief (`docs/challenge-brief.pdf`); no S1/S2/S3 unit asks for it.

### X-06 — The platform shell: invitation, login, save / resume, HR view, delivery and retention
- **Status:** excluded (provided by the Lonio platform, D-20)
- **Context:** the first stage-5 review found that no source says how an employee reaches the form, how they
  resume it, or how HR receives and works with the results (reports/cold-build.md, B-1). The meeting only says
  that new employees should "give us everything once" and that HR today collects by Word / Excel and types into
  the portals by hand (S3:T-03, S3:T-04).
- **Reason for exclusion:** D-20 (option A): invitation of the employee, identity / login, saving and resuming a
  draft, the HR view (list of employees, display of the consumer payloads, ticking off HR tasks), the delivery
  channel and format of the payloads, notifications, and retention / deletion of submitted cases are Lonio
  platform capabilities. This package specifies only the questionnaire, its logic and the data handed over; the
  boundary is the interface in `process.md` ("Interface with the Lonio platform"). Do not build any of these here.
- **Affects:** `process.md` (interface), `first_working_day` (pre-fill input), `outputs/hr_employer.md`,
  `outputs/pension_fund.md`, `outputs/zh_source_tax.md` (hand-over)
- **Sources:** S3:T-03, S3:T-04, D-20
