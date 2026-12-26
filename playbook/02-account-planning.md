# 02. Account Planning, Dual-Chain Power Maps & LAMP 3→4 Upgrade

> **Core Conclusion**: Manage every key account through three structured sheets (Blue, Green, Gold) and a **Dual-Chain Power Map** covering both how orders are approved and how invoices get paid. Win share by shaping technical standards with User Buyers *before* procurement issues an RFQ.

## 1. The Three Structured Sheets

All three sheets live in Markdown/YAML so both human Account Owners and AI agents can read, audit, and update them weekly (recommended cadence: every Friday evening).

- **Blue Sheet (Single Opportunity)** (`templates/blue-sheet.yaml`):
  - Required customer decision + target date
  - **Expiry Fallback Action**: if the target date passes without a decision, who executes which alternate path
  - **Ball-in-Court** ownership and red-flag triggers
- **Green Sheet (Single Visit / Call)** (`templates/green-sheet.md`):
  - Exactly **1 must-win commitment** per visit
  - Backup route if the primary contact is unavailable
  - Exclude anything resolvable by email/courier from the meeting agenda
  - **Aging Clocks**: unsent customer items, supplier quote wait days, unquoted POs, and days remaining on active price lists/contracts
- **Gold Sheet (Account Portfolio & Calendar)** (`templates/gold-sheet.yaml`):
  - Every open AR or uninvoiced PO tagged with Legal Entity, PO Prefix, payment-term start date, and overdue flag
  - Unified **Account Calendar**: customer receiving cutoffs, plant shutdowns, holidays, and payment batch cycles
  - Expiry triggers at **T-30, T-14, and T-7 days**; initiate renewals at `RENEWAL_LEAD_DAYS` (T-30)

## 2. Dual-Chain Power Map & MEM

Most B2B teams map only the buying chain and get blindsided at collection time. Map **two independent chains** (`templates/power-map.yaml`):

1. **Deal Chain**: Need Initiator → Technical Evaluator → PO Approver
2. **Cash Chain**: Invoice Receiver → Payment Batch Scheduler → Payment Signer

Ensure at least one verified contact exists at every gate in both chains.

### Role Classification Rules
- Tag **EB** (Economic Buyer), **UB** (User Buyer), **TB** (Technical Buyer), and **PB** (Procurement Buyer) strictly by **verified value reception and validation**, never automatically by job title.
- Never score support for someone you have never met; never label an unverified contact as EB.
- Classify working contacts into three practical buckets: **Guides** (can introduce you upward), **Gatekeepers** (enforce process rules—follow their rules, never attack head-on or bypass them; log true blockers separately from process gatekeepers), and **Unmet Decision Makers**.
- When a decision maker changes, preserve legacy relationships at the workshop/engineering level and bring them along when meeting new leadership—never assume legacy support transfers automatically.

### MEM & SPIN Discipline
- **MEM**: Log each stakeholder's **Expectations** (stated wants), **Needs** (business goals & obstacles), and **Motivations** (personal drivers). Mark any inference `[TBD]` until verified.
- **SPIN**: Ask Situation and Problem questions first, then Implication questions (hourly downtime cost, new-part lead time, spare availability, who absorbs the next outage), letting the customer articulate the Need-Payoff before presenting your solution.

## 3. Setting Standards Before Price Competition

1. **An incoming RFQ is a pull-back window, not a price-exposure window.** Do not dump your full technical solution and floor price on the first response.
2. **With User Buyers**: Embed technical standards into the requirement *before* it reaches procurement—root-cause diagnosis, failure history, downtime impact, warranty terms, and mandatory test reports.
3. **With Procurement**: Never present a bare lump-sum total. Itemize diagnostics, replacement components, lead time, warranty, diagnostic report, and quote validity.
4. **Institutionalize good habits**: Build your quality and reporting criteria into the customer's requisition and acceptance templates so the standard survives contact turnover.

## 4. LAMP Level 3→4 Upgrade Play ("Three Numbers on Acceptance")

To move from transactional vendor (Level 3) to strategic partner (Level 4), capture quantified business impact directly during operational delivery:

1. **Ask 3 Numbers at Every Delivery Acceptance (or 7-Day Post-Service Check)** and log them into the Gold Sheet:
   - **Downtime cost**: How much output/revenue is lost per hour or day when this asset stops, and is there a hot spare?
   - **Installed base & failure frequency**: How many identical units run in the plant, how many failed in the last 12 months, and are any running degraded?
   - **Wait-time & shutdown window**: How many total days were lost waiting on approvals/new parts, and when is the next planned maintenance shutdown?
2. **2nd Repeat Repair Triggers a Downtime Ledger**: Whenever the same asset or component returns for a 2nd repair/order within 12 months, calculate the hidden downtime + lead-time cost at acceptance so the conversation exits pure unit-price comparison.
3. **Book the Executive Buyer After 3 Quantified Cases**: Collect verbatim customer quotes and downtime figures from Day 1. Once you accumulate **3 verified cases** (or a 5–10 item high-frequency wear list), book a structured review with the EB / Plant Director using *their own numbers* to propose preventive diagnostics, local consignment/buffer spares, or an annual service program.
