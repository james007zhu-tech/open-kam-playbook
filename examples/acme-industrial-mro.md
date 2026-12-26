# End-to-End Example: Acme Manufacturing (Fictional B2B Industrial MRO)

> All entities, figures, and order numbers below are 100% fictional illustrations of the **Open KAM Playbook** in action.

## Scenario Overview
- **Customer**: `Acme Manufacturing` (multi-line industrial plant)
- **Service Provider**: `Northstar Industrial` (industrial automation service & spares supplier)
- **Policy Config**: `MIN_MARGIN_THRESHOLD = 0.30`, `REPAIR_TO_NEW_RATIO_CAP = 0.33`, `STALL_THRESHOLD_DAYS = 7`

## Stage 1: Strategy & Pre-RFQ Data High Ground
- During a routine emergency repair handover on Line 2, the Account Owner captures the **LAMP 3→4 Three Numbers** from the Maintenance Manager (UB):
  1. Line 2 downtime costs **$4,500/hour** with no hot spare.
  2. The plant runs **14 identical 110kW drives**; 2 failed in the last 12 months.
  3. Waiting for OEM approval and shipping cost **6 days** of reduced throughput; the next planned shutdown is **January 15**.
- Because this is the **2nd repeat repair** on the same model in 12 months, the Account Owner logs a quantified downtime ledger in `templates/gold-sheet.yaml` and hands the UB a 1-page asset health brief before procurement issues the Q1 RFQ.

## Stage 2: Autonomous Patrol & A/B/C Split-Package Quoting
- At `10:30`, the Account Owner's scheduled 2-hour patrol detects a new RFQ from Procurement (PB) covering 1 urgent drive overhaul, 6 standard cooling fans, and 2 optional preventive kits—with a 48-hour deadline.
- The agent executes the internal relay **silently**:
  1. Logs Asset + Quote record (`QT-2026-4102`) and performs **Three-Way Verification** (Asset Registry, Nameplate Photo, Intake Record).
  2. Runs the **3-Tier Pricing Hierarchy**: Tier 1 price list for standard fans, Tier 2 historical quote for drive overhaul, Tier 3 SCM supplier cost for power modules (every line item has non-zero cost).
  3. Splits the proposal into **A/B/C Packages**:
     - **Package A (Core)**: Urgent 110kW drive overhaul ($9,200; 28% of new-unit price, within `REPAIR_TO_NEW_RATIO_CAP`), 48h diagnostic report, 6-month warranty.
     - **Package B (Contested Commodity)**: Dual options for cooling fans—*Option 1: OEM in-stock (2-day delivery)* vs. *Option 2: Qualified equivalent (-22% budget)*.
     - **Package C (Optional)**: Preventive inspection kit for the Jan 15 shutdown.
  4. Finance verifies gross margin at **35.0%** (above `MIN_MARGIN_THRESHOLD = 0.30`).
- Under **"No-Result, No-Disturb"**, the agent interrupts the Executive Sponsor **once** with a 3-line approval package: **Cost / Quote Price / Gross Margin + Risks + Recommended Option**.

## Stage 3: Multi-Role Alignment & Clean Release
- Because Procurement flagged a competitive re-bid (**Red Flag #2**), the Account Owner ensures the proposal speaks to TB (bench test report + serial traceability), EB (uptime protection), and PB (dual-option compliance).
- **No Freebies in Bid**: Northstar's digital asset-tracking portal is presented as a concrete operational benefit for TB—not labeled "free." A complimentary 1-day thermal scan is held in reserve as a **clarification-table chip**.
- After running the **10-Point Pre-Submit Checklist** (Four-Eyes signatures verified, zero supplier names, zero `DRAFT` text), the human partner approves dispatch.

## Stage 4: PO-to-Cash Closure & T-10d Clearance
- **Day 3**: Phone follow-up confirms TB approved Package A + Package B (Option 1).
- **Day 5**: Signed PO `ACM-PO-2026-0901` arrives. Within **24 hours**, the system chain is built and the **5-Point Invoice-Readiness Check** verifies legal entity, Net-30 terms, required stamped POD, line totals, and the 25th invoice cutoff.
- **Delivery Day**: Goods arrive with the formal **Diagnostic & Repair Process Report** and acceptance form; UB signs and stamps on the spot.
- **Day +2**: Invoice issued (within `INVOICE_SLA_DAYS = 3`) and AP Supervisor confirms inclusion in the next payment batch.
- **T - 14 Days**: Proactive AR reminder sent; cash lands on schedule.

## Stage 5: RSI Write-Back
- During the Friday clinic, the team notes that dual-option Package B prevented procurement from stalling urgent Package A. The A/B/C split-package rule is confirmed as standard practice in `playbook/03-pricing-and-rfq.md`.
