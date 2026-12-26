---
name: open-kam-playbook
description: >-
  AI-Native B2B Key Account Management (KAM) operating system and workflow skill.
  Use when managing B2B key accounts, running proactive account patrols, structuring
  Blue/Green/Gold Sheets and dual-chain power maps, quoting RFQs end-to-end, defending
  against low-price churn and multi-role bids, driving PO-to-cash closure, applying
  human-in-the-loop silence protocols ("no-result, no-disturb"), or running Recursive
  Self-Improvement (RSI) retrospectives.
license: MIT
---

# Open KAM Playbook — AI-Native B2B Key Account Management Skill

An end-to-end B2B Key Account Management (KAM) methodology engineered for both human account teams and autonomous AI agents.

## 0. Configurable Policy Parameters

Never hardcode commercial redlines. Configure these parameters per organization before running:

| Parameter | Description | Example |
|---|---|---|
| `MIN_MARGIN_THRESHOLD` | Gross margin floor triggering Executive Sponsor approval | `0.30` |
| `REPAIR_TO_NEW_RATIO_CAP` | Max repair quote as a fraction of new-unit replacement price | `0.33` |
| `STALL_THRESHOLD_DAYS` | Max days any stage may sit idle before flagging as stalled | `7` |
| `QUOTE_FOLLOWUP_DAY` | Business day for first phone follow-up after quote dispatch | `3` |
| `INVOICE_SLA_DAYS` | Max calendar days from signed acceptance to invoice issuance | `3` |
| `AR_PRE_REMINDER_DAYS` | Days before confirmed payment date to send first AR reminder | `14` |
| `RENEWAL_LEAD_DAYS` | Days before price-list/agreement expiry to initiate renewal | `30` |
| `PATROL_INTERVAL_HOURS` | Business-day autonomous patrol cadence | `2` |
| `EXTERNAL_BLOCK_ESCALATION_HOURS` | Hours an external blocker may stall before escalating | `24` |

## 1. Core Mission & Cashflow Mandate

1. **Profit with cashflow** is the sole objective. Analysis, relationship building, and pipeline tracking must convert into signed POs, verified deliveries, and collected cash.
2. **Wallet share over paper frameworks**: Target dominant share of the customer's recurring spend, not merely signing a framework agreement.
3. **Zero tolerance for stall**: In the chain `Quote → PO → Delivery → Acceptance → Invoice → Cash`, any stage idle longer than `STALL_THRESHOLD_DAYS` (default: 7 days) is a critical stall requiring a named owner and completion date.
4. **Daily scorecard (3 numbers only)**: Cash collected, goods/services delivered, and orders won.

## 2. The Five-Stage Cashflow Loop

| Stage | Objective | Reference |
|---|---|---|
| **1. Strategy** | Blue/Green/Gold Sheets, MEM, Dual-Chain Power Map; shape evaluation standards before quoting | `playbook/02-account-planning.md` |
| **2. Quote** | Proactive patrol, 3-tier pricing hierarchy, end-to-end prep to approval-ready draft | `playbook/03-pricing-and-rfq.md` |
| **3. Deliver** | 24h PO chain setup, 5-point invoice-readiness check, visible shop-floor next step, same-day signed acceptance | `playbook/05-po-to-cash.md` |
| **4. Collect** | Issue invoice within `INVOICE_SLA_DAYS`, lock batch payment date, remind at `T - AR_PRE_REMINDER_DAYS` | `playbook/05-po-to-cash.md` |
| **5. Retro (RSI)** | Convert every field lesson, deal loss, or leadership correction into permanent checklist rules | `playbook/07-rsi-evolution.md` |

## 3. Account Planning & Standard-Setting

- **Blue Sheet (Single Opportunity)** (`templates/blue-sheet.yaml`): Define the exact customer decision needed, target date, **expiry fallback action**, and **Ball-in-Court** (`Customer` / `Internal:<Owner>` / `Supplier`). Overdue clocks accrue only against the party holding the ball; internal or supplier delays go to internal audit, never to a customer-chasing list.
- **Green Sheet (Single Call/Visit)** (`templates/green-sheet.md`): Limit each meeting to **1 must-win commitment** plus a backup route if the target is unavailable. Track aging clocks (unsent quotes, supplier wait days, unquoted POs, contract days remaining).
- **Gold Sheet (Account Portfolio & Calendar)** (`templates/gold-sheet.yaml`): Unify legal entity, PO prefix, payment term start date, customer receiving cutoffs, plant shutdowns, and payment batch calendars. Set renewal triggers at `T-30 / T-14 / T-7`.
- **Dual-Chain Power Map** (`templates/power-map.yaml`): Map **two separate chains** — the **Deal Chain** (requester → technical evaluator → PO approver) and the **Cash Chain** (invoice receiver → batch scheduler → payment signer) — tagging `EB / UB / TB / PB` strictly by verified value reception/validation, never by job title alone.
- **MEM & SPIN**: Record Expectations, Business Needs, and Personal Motivations (mark unverified inferences `[TBD]`). Use SPIN questioning to anchor on downtime cost and lead-time risk before presenting price.
- **LAMP 3→4 Upgrade ("Three Numbers on Acceptance")**: At every delivery acceptance or 7-day post-service check, capture 3 numbers from the User Buyer: (1) hourly/daily downtime loss & backup availability, (2) installed base of the same model & annual failure rate, (3) total wait days for approvals/new parts & next planned shutdown window. A **2nd repeat repair within 12 months** triggers a formal downtime cost ledger; **3 quantified cases** unlock an Executive Buyer upgrade meeting.
- **Shape Standards Before Price**: Treat an incoming RFQ as a window to pull the conversation upstream into technical standards (failure root cause, warranty, diagnostic report, SLA) rather than rushing to expose a bare unit price.

## 4. Quoting, Pricing & Split-Package Strategy

1. **Same-day intake**: Log every RFQ on day 0 (customer, asset/part, quantity, deadline).
2. **Proactive recommended pricing**: The Account Owner must propose a recommended price with supporting evidence—never ask the Executive Sponsor "what should we quote?"
3. **3-Tier Pricing Hierarchy**:
   - Tier 1: Active standard price list (apply structural complexity multipliers for non-standard builds).
   - Tier 2: Customer historical quote (same model first, then same power/capacity class; strictly distinguish *new-unit purchase price* from *repair price*).
   - Tier 3: Approved supplier cost inquiry (every line item must have non-zero allocated cost).
4. **Repair-to-New Cap**: Repair quotes must stay at or below `REPAIR_TO_NEW_RATIO_CAP` of new-unit replacement price unless explicitly justified; otherwise propose replacement on a separate purchase quote.
5. **Three-Way Verification**: Cross-check Asset Registry, Nameplate Photo, and Intake Record before quoting.
6. **Complex / Large Deal A/B/C Split-Package**: Split complex RFQs into Package A (urgent core / high-SLA), Package B (standard / dual-option OEM + equivalent), and Package C (optional preventive / spares) so price pressure on commodities does not stall urgent core work.
7. **Margin Self-Check**: Compute `(Price - Cost) / Price` on every quote. Below `MIN_MARGIN_THRESHOLD` or below historical price requires Executive Sponsor approval. Present only **Cost, Quote Price, and Gross Margin** when requesting price approval.

## 5. Red-Flag Defense & Multi-Role Bidding

### 5.1 Six Blue-Sheet Churn Red Flags
1. Competitor spotted on site, unfamiliar repair tags on equipment, or unannounced early pickup.
2. Repeat customer suddenly shifts routine items to open competitive bidding or procurement flags aggressive price cuts.
3. Quote silent for 7 days, or internal pricing/order creation still blocked within 48h of bid/shutdown cutoff.
4. High-frequency workshop drops to zero orders for 2 consecutive weeks, or internal approval/acceptance stalls > 1 week.
5. Price list / agreement hits `T-30` without renewal initiated.
6. Scheduled pickup abruptly cancelled or deferred across a holiday/shutdown window.

*Response*: Flags 1–3 → immediate UB + PB dual-track verification + escalate with counter-options within 24h. Flags 4–6 → same-day UB root-cause check + lock post-holiday/shutdown revisit date.

### 5.2 Three Battlefield Types (Xu-Shi Resource Allocation)
- **Core / High-Value (Solid)**: Urgent, complex, or critical assets → front-load diagnostic measurements + critical part lead times (within 48h), deliver with test reports, acceptance evidence, warranty, and single-asset digital traceability.
- **Contested Commodities (Tug-of-War)**: Standard repeat items → lock direct-order channel via `T-30` price-list renewal; for spot bids, always offer a **dual option** ("OEM in-stock for speed" + "qualified alternative for budget") so the buyer chooses between *your* two options.
- **Low-Margin Noise (Hollow)**: Zero technical moat and sub-floor margin → close cleanly to protect team focus.

### 5.3 Pre-Tender & Multi-Role Bid Restructuring
- **Seize the Data High Ground Pre-RFQ**: Hand the UB a clean asset-by-asset summary (nameplate, root cause, worn-parts watchlist, next shutdown window) before procurement issues the RFQ.
- **Anti-Low-Price & Anti-Compliance-Backfire**: Replace exclusionary brand specs with **measured performance criteria + digital audit trail**; lock a **single local fulfillment responsibility entity** pre-tender to prevent unbundling.
- **Multi-Role Bid Alignment**: Write simultaneously for **TB** (auditable transparency & career win), **EB** (uptime & TCO), and **PB** (zero-defect compliance & negotiation trophy). Remove all "old-friend / insider" tone.
- **No Freebies in the Bid**: Showcase high-value digital platforms, audits, or engineering services as concrete business benefits—never label them "free" (which cheapens value and invites unit-price suspicion). Hold giveaways as **clarification-table negotiation chips**.
- **Data Ownership & Physical Isolation**: Include a clear data ownership & confidentiality clause. Physically isolate internal cost/margin/concession sheets from external bid packages.

## 6. PO-to-Cash Hard Closure & Month/Year-End Clearance

- **PO Within 24h**: Build the full system chain (`Quote → Order → Delivery`) and run the **5-Point Invoice-Readiness Check** (billing legal entity/tax ID/seal alignment, payment term alignment, accepted proof-of-delivery form, line-by-line price/duplicate audit, payment batch & cutoff dates).
- **Visible Shop-Floor Next Step**: Never let an asset go silent after intake. Issue written diagnostic options with a decision deadline; accompany every delivery with a diagnostic/repair process report.
- **Written Standard**: Chat/IM confirmations count as trace records only when screenshotted into the system; **POs, Acceptance Forms, and Payment Commitments close only on signed/stamped documents**.
- **Follow-Up Clock**: Day `QUOTE_FOLLOWUP_DAY` (Day 3) phone follow-up; Day 7 UB + PB dual-track push for written decision (Order / Return / Close). Invoice within `INVOICE_SLA_DAYS` of acceptance; first AR reminder at `T - AR_PRE_REMINDER_DAYS` (14 days before confirmed payment date).
- **T-10d Month/Year-End 4-in-1 Clearance**: 10 days before close, pull one combined table of (1) Delivered-Unsigned (48h sprint), (2) PO-Uninvoiced, (3) Nearing-AR (verify pre-holiday batch), and (4) Stale Quotes (force PO or clean close).
- **Contact Turnover Play**: When a customer contact changes, book a 15-minute handover using a **1-Page Annual Equipment Handover Sheet** (annual repair log, warranty expiries, upcoming high-risk assets) to update both Deal and Cash chains seamlessly.

## 7. AI-Native Autonomous Operating Protocol

1. **Scheduled Patrols**: Run automated scans every `PATROL_INTERVAL_HOURS` on business days across email, customer portals/SRM, and ERP/CRM for new RFQs and 4 red-light queues (cutoffs <48h, delivered-unsigned, accepted-uninvoiced, AR within 14d or overdue).
2. **End-to-End Prep to Approval-Ready**: Never stop at "new RFQ received." Execute intake → pricing lookup → SCM sourcing → Finance margin verification → assembled final package before notifying the human approver.
3. **"No-Result, No-Disturb" Silence Rule**: Execute intermediate steps silently. Interrupt the Executive Sponsor **only** for:
   - (a) Final business outcome achieved (cash received, delivery signed, order won);
   - (b) Decision-ready package requiring a single Yes/No approval (with recommended option);
   - (c) External blocker stalled > `EXTERNAL_BLOCK_ESCALATION_HOURS` (24h) requiring executive intervention.
   Write daily WIP ledgers silently to background logs rather than spamming chat.
4. **Human-in-the-Loop Decision Boundary**:
   - *Autonomous (Small)*: Lookups, data entry, routine follow-ups, price evidence gathering, post-approval exports.
   - *Approve First (Big)*: Below-floor margin or concessions, new commercial terms/warranties, cash outlays/credit notes, irreversible submissions in customer portals, rule changes.
5. **Four-Eyes Principle**: Every external document carries a distinct **Prepared By** (Account Owner) and **Reviewed/Approved By** (Executive Sponsor).
6. **Three-Line Executive Report**: (1) Conclusion on cash/delivery/orders; (2) Blocker, owner, and due date; (3) Single decision needed with recommended option.

## 8. Hard Red Lines & Pre-Submit Self-Check

- **Zero fabrication**: Never invent contacts, test readings, or relationship scores.
- **Strict data wall**: Zero supplier names/costs/subcontract markers in customer files; zero customer info in supplier files; zero cross-customer data leakage.
- **External send gate**: Draft first; send only upon explicit human partner approval. Never submit irreversible portal actions without approval.
- **Clean artifacts**: Export from the system of record with zero `DRAFT` or placeholder text. Run `templates/pre-submit-checklist.md` before every release.

## 9. Recursive Self-Improvement (RSI)

After every deal loss, customer escalation, or leadership correction, generalize the root cause into a concrete rule or checklist item in `playbook/07-rsi-evolution.md` and `templates/pre-submit-checklist.md`. One person's lesson becomes the entire team's permanent guardrail.
