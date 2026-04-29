# Glossary — Sales Configurator App

_Phase 1 · Owner: 00_ARCHITECT · Updated: 2026-04-29_
_Anchors reference `research/findings.md`. No statement here may contradict that file._

---

## Part 1 — Bounded Context Map

```mermaid
graph LR
    subgraph CAT ["Catalogue Context"]
        ProductFamily["Product Family"]
        Module["Module"]
        DepRule["Dependency Rule"]
        ListPrice["List Price"]
    end

    subgraph OFFER ["Offer Context"]
        Configuration["Configuration"]
        LineItem["Line Item"]
        CustomerHeader["Customer Header"]
        EndUserPrice["End-user Price"]
    end

    subgraph DELIV ["Delivery Context"]
        PDFDoc["PDF Document"]
        ManagerNotif["Manager Notification"]
    end

    CAD(["CAD Systems\n(Hexagon · RADAN)"]):::ext
    EmailGW(["Email Gateway"]):::ext
    ERP(["Vero Project ERP"]):::ext

    CAT -->|selected into| OFFER
    OFFER -->|triggers| DELIV
    DELIV -->|sends PDF via| EmailGW
    DELIV -->|confirms order to| ERP
    CAD -.->|BOM data feeds| CAT

    classDef ext fill:#f5f5f5,stroke:#aaa,stroke-dasharray:5 5,color:#555
```

_External systems are drawn dashed. They are not owned by this application._

---

## Part 2 — Core Terms

---

### Offer

**Definition:** A mutable, in-progress quote being assembled by a sales rep for a specific customer. Combines a Customer Header, a Configuration (module selections + quantities), computed pricing, and an optional discount. The Offer becomes an Order when the rep confirms it.

**Owning context:** Offer

**Synonyms from findings:** Offerta · Preventivo · Proposta `[F1.6]`

**Boundary:** Not the same as a confirmed Order. An Offer is still editable; an Order is locked and triggers Delivery. Do not use "Ordine" and "Preventivo" interchangeably in UI copy — they mark distinct lifecycle states.

---

### Order

**Definition:** The immutable, confirmed snapshot of an Offer. Created when the rep submits the configuration. Triggers the Delivery context (PDF generation + Manager Notification).

**Owning context:** Delivery (as input)

**Synonyms from findings:** Ordine · Riepilogo Ordine · Commessa `[F1.6]`

**Boundary:** Not a Line Item and not an Offer. An Order is the finalized whole; it cannot be modified after confirmation. The term "Commessa" in manufacturing refers to a production job — in this app it is used only in the sales sense (the confirmed quote), never in the production-tracking sense.

---

### Product Family

**Definition:** A top-level grouping of sellable software. Three families exist: **WORKPLAN Solutions** (manufacturing ERP), **Workxplore 3D** (CAD viewer), **Quick Monitor** (CNC interconnection). Each family has its own price list and maintenance calculation. `[F2.1]`

**Owning context:** Catalogue

**Synonyms from findings:** Soluzione (Excel column header `[F1.6]` `[SRC-1]`)

**Boundary:** Not a Module. A Product Family is the container; Modules are optional add-ons within it. Selecting a Product Family does not automatically activate any Module — it only makes the Base License available.

---

### Module

**Definition:** An optional, activatable feature sold as an add-on within a Product Family. Each Module has a unique product code, a list price, and may carry Dependency Rules. `[F2.2]` `[F2.4]`

**Owning context:** Catalogue (where it is defined with code, price, rules) · Offer (where it is activated or deactivated for a specific customer)

_Context variance:_ In the **Catalogue context**, a Module is a catalogue entry — static, with a fixed list price. In the **Offer context**, a Module becomes a Line Item — it acquires a quantity and a computed end-user price.

**Synonyms from findings:** Modulo · Opzione · Soluzione (overloaded — also used for Product Family in the Excel header `[F1.6]`)

**Boundary:** Not a Seat and not a Base License. A Module is a feature extension; a Seat is a concurrent-user access unit; the Base License is the mandatory prerequisite that is never deactivated.

---

### Base License

**Definition:** The mandatory starting unit for any WORKPLAN Solutions offer. Code `WPL-ESS`. Includes the server, MySQL database, and exactly one Seat. Must be present before any Module or additional Seat can be added. `[F2.2]`

**Owning context:** Catalogue

**Synonyms from findings:** Licenza Server · WPL-ESS `[F1.6]`

**Boundary:** Not a Module. The Base License cannot be deactivated or removed from an Offer — it is the non-optional foundation. Workxplore 3D and Quick Monitor have their own independent base units and do not share `WPL-ESS`.

---

### Seat

**Definition:** A unit of concurrent user access to WORKPLAN. The Base License includes one Seat. Each additional Seat is sold as `WPL-USER` at €1 720. `[F2.2]`

**Owning context:** Catalogue (unit definition) · Offer (quantity selected)

**Synonyms from findings:** Posto di lavoro · Licenza (informal, in "Licenze Aggiuntive") · Client `[F1.6]`

**Boundary:** Not a Module. A Seat governs how many users can work simultaneously; it adds no functional capability. Do not conflate Seat count with Module activation — a customer can buy 10 Seats and zero add-on Modules.

---

### Dependency Rule

**Definition:** A constraint that mandates, recommends, or forbids the co-selection of Modules or Product Families. Currently encoded as free-text notes in the Excel (`NOTE COMMERCIALI`). The app must enforce these programmatically. `[F1.3]` `[F2.5]`

**Owning context:** Catalogue

**Synonyms from findings:** Regola · NOTE COMMERCIALI (informal Excel term) `[F1.6]`

**Boundary:** Not a Discount and not a Seat rule. A Dependency Rule is about functional compatibility or sales obligation between catalogue items — it never directly modifies a price. Examples: WPL-BOM must always be proposed to stampisti; QM-INTMA must be added once per connected machine.

---

### Configuration

**Definition:** The act — and its result — of selecting which Modules to activate, in which quantities, within a specific Offer. Configuration is the core interactive step the sales rep performs on-site. `[F1.2]` `[F3.3]`

**Owning context:** Offer

**Synonyms from findings:** Selezione · Configurazione `[F1.6]`

**Boundary:** Not the full Offer. Configuration refers specifically to the module-selection and quantity-entry step. The Customer Header (company data, install date, market type) and the Discount are separate Offer fields — they are not part of Configuration.

---

### Line Item

**Definition:** A single catalogue entry (Module, Seat, or service) as it appears inside a specific Offer, with a resolved quantity and a computed end-user price (`LISTINO ITALIA × NUMERO LICENZE`). `[F1.2]` `[F2.6]`

**Owning context:** Offer

**Synonyms from findings:** Riga · Voce `[F1.6]`

**Boundary:** Not a Module. A Line Item is a Module _instance_ inside one Offer. The same Module can appear as different Line Items in different Offers (different quantities, different prices after discount). A Line Item without a quantity of zero is considered inactive and should not appear on the PDF.

---

### List Price

**Definition:** The internal reference price of a catalogue entry, expressed in euros, before any customer-specific discount. Used as the basis for maintenance calculation. Never shown on the customer-facing PDF. `[F2.6]` `[SRC-1]`

**Owning context:** Catalogue

**Synonyms from findings:** Listino · Listino Italia · Prezzo di Listino `[F1.6]`

**Boundary:** Not the End-user Price. List Price is internal; the End-user Price is what the customer sees. Do not expose List Price in the rep-facing PDF or the manager notification.

---

### End-user Price

**Definition:** The final price presented to the customer, computed as `List Price × quantity`, summed across all active Line Items, then reduced by the optional Discount. This is the value that appears on the offer PDF. `[F2.6]` `[F3.2]`

**Owning context:** Offer (computed) · Delivery (printed on PDF)

**Synonyms from findings:** Valore Enduser · Prezzo Finale `[F1.6]`

**Boundary:** Not the List Price and not the Maintenance fee. End-user Price covers only the one-time software licence total. Maintenance is computed separately on top of the List Price total (not on the discounted End-user Price).

---

### Maintenance

**Definition:** An annual support fee computed as 18 % of the total List Price of selected modules, pro-rated from the month after installation to 31 December of the same year. Appears as a separate Line Item on the PDF. `[F1.5]` `[F2.6]`

**Owning context:** Offer (computed line) · Delivery (shown on PDF)

**Synonyms from findings:** Manutenzione · Canone · SMA (code prefix) `[F1.6]`

**Boundary:** Not a Module and not a Discount. Maintenance is a computed obligation that applies to the whole configured set — it cannot be enabled or disabled per individual Module. The 18 % base is calculated on List Price, not on the discounted End-user Price.

---

### Market Type

**Definition:** A classification label for the customer's industry vertical, captured in the Customer Header field `Tipologia Mercato`. Known values include stampista (mold/die maker) and produzione serie (small-series production). Used by the rep to guide module recommendations. `[F1.2]` `[F3.1]`

**Owning context:** Offer (Customer Header field)

**Synonyms from findings:** Tipologia Mercato · Vertical · Segmento `[F1.6]`

**Boundary:** Not a Dependency Rule. Market Type is a descriptive label for the customer, not a rule itself. However, because it is a fixed enumeration `[F3.9]`, Dependency Rules are keyed to it automatically (e.g. WPL-BOM is flagged when Market Type = stampista `[F2.5]`). Do not conflate selecting a Market Type with activating a Module — the rule engine fires a recommendation or warning, not an automatic activation.

---

### PDF Document

**Definition:** The immutable output artifact produced at Order confirmation. Formatted on the Vero Project letterhead template (offer code `{PREFIX}-{YYYY}-WP-{NNN}`, customer name, date, line items, End-user Price, Maintenance). Delivered to the rep and emailed to the manager. `[F3.2]`

**Owning context:** Delivery

**Synonyms from findings:** PDF · Stampa Offerta · Report `[F1.6]`

**Boundary:** Not the Offer itself. The PDF is the read-only, formatted snapshot of a confirmed Order — it cannot be edited after generation. The Offer remains the editable source of truth until confirmation; after confirmation only the PDF exists as the customer-facing document.

---

### Manager Notification

**Definition:** The event fired by the Delivery context when an Order is confirmed: the PDF is automatically emailed to the sales manager assigned to the rep. `[F3.3]` `[F3.4]`

**Owning context:** Delivery

**Synonyms from findings:** Notifica · Email Responsabile `[F1.6]`

**Boundary:** Not the approval itself. Manager Notification is the act of sending the PDF. Whether it gates submission to the Vero Project ERP (hard approval) or is purely informational remains an open question `[F3.5]`. Do not design the Delivery flow assuming either until this is answered.

---

### Quick Monitor

**Definition:** The CNC machine interconnection product family, sold as a separate product line alongside WORKPLAN. It connects shop-floor machines (via CNC-specific connectors such as QM-FAN, QM-TNC, etc.) and requires one `QM-INTMA` configuration unit per connected machine. `[F2.4]`

**Owning context:** Catalogue (as a distinct Product Family)

**Synonyms from findings:** Interconnessione · LISTINO INTERCONNESSIONE (Excel sheet name) `[F1.6]`

**Boundary:** Not a WORKPLAN Module. Quick Monitor is a separate Product Family with its own price list, its own maintenance calculation, and its own Dependency Rules (e.g. Fagor always requires VP-INFAG). A Quick Monitor offer can be sold independently of WORKPLAN or bundled with it — treat it as a sibling Product Family, not a child Module.
