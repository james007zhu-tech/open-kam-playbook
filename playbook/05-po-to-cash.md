# 05. PO-to-Cash Hard Closure & Month/Year-End Clearance

> **Core Conclusion**: Small and large orders alike die in the gap between approved quote and collected cash. Enforce a 24-hour PO chain, a 5-point invoice-readiness check, signed-document closure standards, a proactive AR clock, and a T-10d month/year-end clearance sprint.

## 1. End-to-End PO-to-Cash Operating Table

| Stage | Mandatory Standard |
|---|---|
| **Quote → PO** | Dispatch only after human partner approval; phone follow-up on **Day `QUOTE_FOLLOWUP_DAY` (Day 3)**; on **Day 7**, run **UB + PB dual-track follow-up** to obtain a written status and force a binary outcome: **Issue PO, Return, or Close**. |
| **PO → System Chain** | Within **24 hours** of receiving a signed PO, build the full `Quote → Order → Delivery` chain in the system of record, verify lead times and duplicate lines, and lock subcontractor return dates. |
| **PO Day-0 Check** | Run the **5-Point Invoice-Readiness Check** immediately (see Section 2). |
| **Pickup / Intake** | Before collecting assets on site, verify approved gate passes match physical items 1-to-1; log intake, receive asset, and start sourcing on the same day. |
| **Workshop Visibility** | Never let an asset go silent after intake. Provide the UB a visible next step (diagnostic result, start date, or return-as-is) with two clear options and a decision deadline. |
| **Before Leaving Site** | Confirm the "Next Repair Watchlist" on site with the workshop user (failure cause, proposed standard, requester, revisit date). |
| **Delivery → Acceptance** | Bring the formal acceptance form on delivery day **alongside the diagnostic/repair process report** (serial number, test readings, acceptance evidence). Close only on a **signed/stamped document**. |
| **Acceptance → Invoice** | Issue the formal invoice within **`INVOICE_SLA_DAYS` (3 days)** of signed acceptance and lock the customer's payment batch date on the same day. |
| **Invoice → Cash** | Record the payment batch date and invoice cutoff date in the system on invoice day; obtain a confirmed payment date within 7 days. Request year-end payment calendars 30 days before holiday shutdowns. |

## 2. Five-Point Invoice-Readiness Check (On PO Receipt Day)

Verify all five items the day a PO arrives—never discover a mismatch after delivery:
1. **Billing Legal Entity**: Confirm company name, tax ID, PO prefix, official stamp, and warehouse receipt all point to the exact same legal entity (when in doubt, align with official stamp and warehouse receipt).
2. **Payment Terms**: Verify PO payment days match the account master file and historical terms.
3. **Accepted Proof of Delivery**: Confirm which exact signed document this customer's finance team requires to book an invoice.
4. **Unit Price & Line Audit**: Check every line against the approved quote and eliminate duplicates.
5. **Payment Batch & Cutoff Calendar**: Log the customer's monthly invoice cutoff, receiving blackout dates, and payment run dates.

## 3. Written Closure Standard & Commitment Rule

Every commercial commitment must contain **three elements**: `Action + Date + Written Proof`. Missing any one means it is not a commitment.

- **Messaging Apps (Chat/IM)**: A customer's explicit confirmation in chat counts as a trace record only when screenshotted into the system of record on the same day. After an in-person agreement, send a same-day recap message; it remains verbal until the customer replies in confirmation.
- **Hard Closure Documents**: **POs, Delivery Acceptance Forms, and Payment Commitments close strictly on signed/stamped documents.** Chat is for expediting and audit trail only.
- **Clean Closure of Non-Wins**: Log loss reason and date for lost deals; issue written diagnostic conclusions and alternatives for unrepairable assets (with written customer approval to return/scrap); notify unsuccessful suppliers in writing without disclosing customer identity or competing bids.

## 4. Proactive AR Collection Clock

- **Never ask "Did you receive it?"** on delivered orders—ask only for the specific next step still undone by the customer.
- **Find the Batch Scheduler**: Your operational contact can hand over paperwork, but may not control payment runs. Work through your contact to reach Accounts Payable directly; escalate to the Executive Sponsor with a recommended script only if blocked.
- **Collection Cadence**:
  - **Invoice Day**: Send invoice + agreed payment date together.
  - **`T - AR_PRE_REMINDER_DAYS` (14 days before confirmed payment date)**: Primary proactive reminder.
  - **T - 3 Business Days**: Pre-due reminder.
  - **Due Date**: Written notice + phone call to secure a firm payment date.
  - **Overdue +7 Days**: Engage customer procurement & finance; first self-audit that POD, acceptance form, and PO number are 100% complete.
  - **Overdue +30 / +60 Days**: Formal executive collection letter; credit hold or prepayment switch requires Executive Sponsor approval.

## 5. Month/Year-End Zero-Carryover & Contact Turnover Plays

### T-10d 4-in-1 Clearance Table
Ten days before month-end or year-end close, lock the customer's acceptance cutoff, invoice cutoff, shutdown dates, and final payment run on the Gold Sheet, and pull one unified clearance table:
1. **Delivered-Unsigned**: 48-hour sprint to collect signed/stamped acceptance forms.
2. **PO-Uninvoiced**: Resolve missing paperwork and issue invoices before cutoff.
3. **Nearing-AR**: Verify inclusion in the pre-holiday payment batch; lock gate passes and delivery notes 2 weeks ahead of shutdowns.
4. **Stale Quotes**: Force a written decision—convert to PO or close cleanly for next-cycle re-quoting.

Front-load reconciliation to delivery day: deliver **Goods + Acceptance Form + Service Evidence** as one complete bundle so monthly reconciliation only verifies totals—never scrambles for missing paperwork.

### Contact Turnover: The 1-Page Annual Equipment Handover Sheet
When a key customer contact changes, never open with a cold collection call or hard pitch. Prepare a **1-Page Annual Equipment Handover Sheet** from your asset registry showing:
- Annual service/repair summary
- Active warranty expiration dates
- Upcoming high-risk assets & planned shutdown recommendations

Request a 15-minute handover alignment with the incoming contact. This helps them master their inherited estate, lets you map the new Deal and Cash chain faces immediately, and pulls upcoming planned-shutdown work into your pipeline.
