# Research Findings

_Phase 1 — Sales Configurator App_
_Owner: 08_DOCS · Updated: 2026-04-29_
_Sources: see `research/sources.md`_

---

## F1 — Current Workflow (Excel Baseline)

**[F1.1]** The current tool is a 3-sheet Excel workbook (`Workplan Configuratore Interno per offerte.xlsx` `[SRC-1]`). Sheet 1 = LISTINO WORKPLAN (main product price list), Sheet 2 = LISTINO INTERCONNESSIONE (CNC machine connectors), Sheet 3 = RIEPILOGO ORDINE (customer header + computed totals).

**[F1.2]** The rep's workflow: fill in customer header on Sheet 3 (ragione sociale, indirizzo, città, riferimento, telefono, mail, note, data installazione, tipologia mercato), then enter `NUMERO LICENZE` = 0 or N on each row of Sheets 1 and 2. Excel formulas compute `TOTALE CLIENTE` per row and aggregate totals. `[SRC-1]`

**[F1.3]** There is no cross-dependency validation in the workbook. Rules exist only as free-text `NOTE COMMERCIALI` (e.g. "Da vendere sempre agli stampisti" for WPL-BOM; "da aggiungere per ogni macchina da collegare" for QM-INTMA). `[SRC-1]`

**[F1.4]** There is no automated PDF generation or manager notification. The rep must manually export or print the workbook and email it separately. `[SRC-1]`

**[F1.5]** Maintenance is a separate line item calculated as 18 % of the total list-price value, pro-rated from the month after installation to 31 December of the same year. `[SRC-1]`

**[F1.6]** Synonym map observed in sources:
| Canonical term | Synonyms seen in sources |
|---|---|
| Offer | Offerta · Preventivo (`[SRC-2]`: "Creazione Preventivi") · Proposta |
| Order | Ordine · Riepilogo Ordine · Commessa (`[SRC-2]`: "preparazione della commessa") |
| Module | Modulo · Soluzione (Excel column header `[SRC-1]`) · Opzione |
| Seat / Workstation | Posto di lavoro · Licenza (used interchangeably `[SRC-1]`) · Client |
| Sales rep | Commerciale · Agente |
| Market type | Tipologia mercato · Vertical · Segmento |

---

## F2 — Product & Pricing Model

**[F2.1]** Three product families sold via the configurator: (a) **WORKPLAN Solutions** — manufacturing ERP core; (b) **Workxplore 3D** — standalone CAD viewer add-on; (c) **Quick Monitor** — CNC machine interconnection layer. `[SRC-1]`

**[F2.2]** WORKPLAN Solutions structure `[SRC-1]` `[SRC-2]`:

| Group | Code | Description | List price (€) |
|---|---|---|---|
| Base license | WPL-ESS | Server + MySQL DB + 1 seat | 6 050 |
| Additional seats | WPL-USER | Per client license (from seat 2) | 1 720 |
| Time collection | WPL-TTR | Touchscreen real-time | 1 150 |
| Time collection | WPL-MTM | Manual / deferred | 550 |
| Add-on module | WPL-SM | Warehouse management | 2 600 |
| Add-on module | WPL-SCH | Scheduler / Gantt planner | 3 750 |
| Add-on module | WPL-QLY | Quality management | 2 350 |
| Add-on module | WPL-BOM | Advanced BOM (CAD import) | 2 850 |
| Add-on module | WPL-MS | Multi-site production | 2 500 |
| Add-on module | WPL-MSP | Small-series production (MRP) | 2 650 |
| Add-on module | WPL-XML | XML Agent (machine/ERP sync) | 2 200 |
| Add-on module | WPL-XMA | My Acquisition (badge readers) | 2 650 |
| Interface | WPL-INTERF | Hexagon interface | 1 500 |
| Interface | WPL-RADINTERF | RADAN interface (sheet metal) | 4 200 |
| Service | VP-GESTINTERF | Standard ERP integration | 3 800 |
| Service | VP-CONS-CLI | On-site consulting (per day) | 950 |
| Service | VP-CONS-SITE | Consulting at VP office (per day) | 600 |
| Service | VP-REPBASE | Basic print reports (initial) | 1 200 |
| Service | VP-REPAVITA | Advanced print reports (initial) | 1 800 |
| Service | VP-REPAVESTERO | Advanced reports + foreign languages | 2 500 |
| Service | VP-REPWORD | Additional Word reports | 400 |
| Service | VP-REPWINDEV | Additional Excel/WinDev reports | 900 |
| Service | VP-REALQUA | Real-time quality reporting | 5 000 |
| License transfer | WPL00-LT | Change of license ownership | 4 000 |

**[F2.3]** Workxplore 3D structure `[SRC-1]`:

| Code | Description | List price (€) |
|---|---|---|
| WPL-PXP | Workxplore 3D standalone | 1 190 |
| WPL-3DR | 2D/3D import module | 490 |
| WPL-EXP | 2D/3D export module | 490 |
| WXP-FLO | Floating license option | TBD |

**[F2.4]** Quick Monitor structure `[SRC-1]`:

| Code | Description | List price (€) | Note |
|---|---|---|---|
| QM-FAN | CNC Fanuc with Fokas | 2 500 | |
| QM-TNC | CNC Heidenhain ≥ 530 | 2 500 | |
| QM-SEL | CNC Selca 4000 | 2 500 | |
| QM-MIT | CNC Mitsubishi milling | 2 500 | |
| QM-FID | CNC Fidia | 2 500 | |
| QM-FAG | CNC Fagor | 2 500 | Always add Fagor-specific installation cost |
| QM-ECS | ECS | 2 500 | |
| QM-ROD | Rodhers | 2 500 | |
| QM-MTC | MT Connect | 2 500 | Covers Okuma, Haas, Mazak, DMG MORI (non-Siemens) |
| QM-Z32 | CNC Z32 (Bielectron) | 2 500 | |
| QM-ONA | CNC ONA (EDM erosion) | 2 500 | |
| QM-SPEC | Special machine (Siemens 840/828) | 3 000 | |
| OPCUA | OPC-UA protocol | 2 500 | |
| QM-INTMA | Machine configuration | 1 000/machine | Added per connected machine |
| VP-SELK | Sellink for Selca 4000 | 890 | Add if not present on CNC |
| VP-OP18 | Option 18 TNC | 890 | |
| VP-INSELK | Sellink installation | 1 000 | Once, regardless of machine count |
| VP-INFAG | Fagor connection installation | 2 750 | Per CNC |
| VP-INSOP | OPCUA installation (Siemens) | 2 500 | Per CNC |
| VP-DTBX | Siemens Databox (IoT) | 1 500 | |

**[F2.5]** Implicit dependency rules extracted from `NOTE COMMERCIALI` `[SRC-1]`:
- WPL-BOM: must always be proposed to mold-maker customers (stampisti).
- WPL-MSP: must always be proposed to series-production companies.
- QM-INTMA: must be added once per connected machine (multiplicative quantity).
- QM-FAG: always requires adding the Fagor-specific installation line (VP-INFAG).
- WPL-XML: required to synchronize external ERPs or Industry-4.0 machines.

**[F2.6]** Pricing formula for an offer line: `TOTALE CLIENTE = LISTINO ITALIA × NUMERO LICENZE`. Maintenance line: `MANUTENZIONE = LISTINO_TOTAL × 0.18 × (months / 12)`. Optional final discount reduces `valore enduser`. `[SRC-1]`

---

## F3 — Domain & Bounded Contexts

**[F3.1]** Target vertical: mold & die manufacturing (costruzione stampi). Vero Project explicitly positions WORKPLAN against generic ERPs as too costly and not specific enough for mold shops. Typical customer: small-medium mold shop with 1–20 workstations. `[SRC-2]`

**[F3.2]** The offer output document follows the template in `pagina di apertura.docx` `[SRC-3]`: Vero Project letterhead, customer name and address, offer code (`{PREFIX}-{YYYY}-WP-{NNN}`), date, and a formal commercial greeting. The PDF sent to the manager mirrors this format.

**[F3.3]** Three bounded contexts emerge from the workflow `[SRC-1]` `[SRC-2]` `[SRC-3]`:
1. **Catalogue** — what can be sold: product families, modules, codes, list prices, dependency rules.
2. **Offer** — building a quote for a specific customer: configuration choices, quantities, discount, customer header, price computation.
3. **Delivery** — producing and distributing the output: PDF generation, email to manager, optional ERP confirmation.

**[F3.4]** External systems that interact with bounded contexts `[SRC-1]` `[SRC-2]`:
- **CAD systems** (Hexagon, RADAN, other) → feed BOM data into the Catalogue (WPL-BOM, WPL-INTERF, WPL-RADINTERF).
- **Email gateway** → used by the Delivery context to send the PDF to the sales manager.
- **Vero Project ERP** (internal) → receives confirmed order data from the Delivery context.

**[F3.5]** Open questions that findings cannot answer from existing sources (interviews pending `[SRC-4]`):
- Connectivity assumption on-site — online-only vs. offline-capable.
- Authentication model for reps and managers.
- Discount logic and authorisation (who can apply a discount, and up to what %).
- Market Type: fixed enumeration or free text.
- Offer code: app-generated or manually entered.

**[F3.6]** _(Resolved 2026-04-29)_ Target devices: **laptop and mobile**. The 5-minute success criterion must be met on both form factors. Responsive design is required; tablet-only assumption is dropped.

**[F3.7]** _(Resolved 2026-04-29)_ ERP integration is **deferred** to a future phase. Manager Notification is email + PDF only; no Order data flows to any external system in the current scope. The approval-gate question is closed for Phase 1 — the Offer lifecycle has no pending-approval state.

**[F3.8]** _(Resolved 2026-04-29)_ **Discount threshold:** discounts strictly below **5%** (threshold is configurable by admin) are applied immediately and do not block Order confirmation. Discounts at or above the threshold require manager authorisation before the Order can be confirmed. No multi-level approval chain is needed.

**[F3.9]** _(Resolved 2026-04-29)_ **Market Type** is a **fixed enumeration**, not free text. Dependency Rules may therefore be keyed to Market Type automatically (e.g. auto-flag WPL-BOM when Market Type = stampista). Exact enum values to be confirmed during backlog refinement.

**[F3.10]** _(Resolved 2026-04-29)_ **Offer code** is **automatically generated** by the app (e.g. `AP-2025-WP-042`). No manual entry by the rep; the app owns the sequence counter.
