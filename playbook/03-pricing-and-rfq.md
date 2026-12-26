# 03. Pricing, RFQ Workflow & Split-Package Quoting

> **Core Conclusion**: Every RFQ is logged on Day 0, priced via a strict 3-tier evidence hierarchy, checked against parameterized margin and repair-to-new floors, and presented to the approver with **Cost, Quote Price, and Gross Margin** only.

## 1. Day-0 Intake & Proactive Pricing Ownership

1. Log every incoming RFQ on the same day: customer, asset/part specification, quantity, and submission deadline.
2. **Own the recommended price**: The Account Owner must research and propose a recommended quote price backed by historical data—never escalate an empty RFQ asking the Executive Sponsor what to charge.
3. Exhaust internal data sources first (price list, historical quotes, ERP/CRM asset records, supplier cost library). Escalate only with the verified search scope and a concrete recommendation.

## 2. Three-Tier Pricing Hierarchy

Work strictly in order and record the source reference ID at each tier:

| Tier | Source | Rules |
|---|---|---|
| **Tier 1** | Active Standard Price List | Apply structural complexity multipliers for non-standard builds (e.g., explosion-proof, dual-speed, vertical mount, high-voltage). |
| **Tier 2** | Customer Historical Quotes | Match exact model first, then equivalent power/capacity class. Strictly separate **new-unit purchase price** from **repair price**. |
| **Tier 3** | Approved Supplier Cost Inquiry | Obtain written supplier quotes; break out cost per line item (no zero-cost lines allowed); archive original vendor quotes internally. |

- **External wording rule**: Customer-facing quotes state price, scope, lead time, and validity only—never mention internal cost, supplier names, or "TBD/quote later" excuses.
- **Unseen models**: Never guess a repair price for an unfamiliar model. Quote an explicit **Diagnostic Fee** first, then issue a written repair proposal and price within 3 business days after inspection.

## 3. Configurable Commercial Guardrails

Parameterize thresholds in your organization's policy config rather than hardcoding magic numbers:

- **Repair-to-New Cap (`REPAIR_TO_NEW_RATIO_CAP`, e.g., `0.33`)**: Repair quotes should normally not exceed `REPAIR_TO_NEW_RATIO_CAP` of new-unit replacement cost. Exceeding the cap requires written justification (e.g., obsolete model, long OEM lead time) or recommending a new replacement on a **separate purchase quote** (never mix new replacement into a repair order).
- **Gross Margin Floor (`MIN_MARGIN_THRESHOLD`, e.g., `0.30`)**: Self-verify `Gross Margin = (Quote Price - Cost) / Quote Price` and log it in internal system notes. Any quote below `MIN_MARGIN_THRESHOLD`, below historical price, or offering a concession requires Executive Sponsor approval.
- **Three-Number Approval Ask**: When requesting price approval, submit only **Cost, Quote Price, and Gross Margin** (plus risk note and recommended option). Execute all mechanical post-approval steps (saving, exporting, filing) autonomously.

## 4. Three-Way Pre-Quote Verification

Before issuing any quote on an existing asset, verify consistency across three records:
1. **Asset Registry** (model, serial number, service history)
2. **Nameplate Photo** (physical rating, voltage, frame)
3. **Intake / Receiving Record** (accessories, condition on arrival)

Resolve any mismatch in the system record before quoting.

## 5. Complex & Large Deal A/B/C Split-Package Strategy

When facing a large or mixed-complexity RFQ, avoid bundling everything into one monolithic table where low-margin commodities stall urgent engineering work. Split the proposal into three clean packages:

- **Package A (Urgent Core / High-SLA)**: Critical production assets requiring rapid turnaround, diagnostics, warranty, and traceable test reports. Anchor on uptime and lead time.
- **Package B (Standard / Repeat Items)**: High-frequency components structured with **dual options** (OEM in-stock for speed vs. qualified alternative for budget control).
- **Package C (Optional Preventive / Spares)**: Recommended wear parts, preventive inspections, or buffer stock—clearly separated so procurement can approve A+B immediately without delaying for C's budget cycle.

## 6. Post-Quote Discipline

- **Buffer all commitments**: External promised quote dates and delivery lead times must always be later than internal completion targets.
- **Remove already-fulfilled items**: Strip any item already delivered or covered by an existing PO out of new RFQs and route it directly to invoicing.
- **Proactive change notice**: If price or lead time changes after quote release, notify the customer in writing after Executive Sponsor approval—within **1 business day** whenever lead time worsens.
