// Types derived 1:1 from specs/openapi.yaml — do not invent fields

export type OfferStatus = "DRAFT" | "PENDING_APPROVAL" | "CONFIRMED"

export type MarketType = "STAMPISTA" | "PRODUZIONE_SERIE" | "LAMIERA" | "OTHER"

export interface CustomerHeader {
  companyName: string
  address: string
  city: string
  contactName: string
  phone?: string
  email: string
  installationDate: string // ISO date: YYYY-MM-DD
  marketType: MarketType
  notes?: string
}

export interface LineItem {
  id: string
  moduleId: string
  moduleCode: string
  moduleName: string
  quantity: number
  listPrice: number
  lineTotal: number
}

export interface ValidationViolation {
  code: string
  message: string
  ruleId?: string
  affectedModuleIds?: string[]
}

export interface Offer {
  id: string
  offerCode: string
  status: OfferStatus
  customerHeader: CustomerHeader
  lineItems: LineItem[]
  discountPct: number
  endUserPrice: number
  maintenanceAmount: number
  maintenanceMonths: number
  validationViolations: ValidationViolation[]
  createdAt: string // ISO date-time
  updatedAt: string // ISO date-time
}

// Payload for PATCH /offers/{offerId} — Scenario 9 (edit DRAFT Offer)
export interface UpdateOfferPayload {
  customerHeader?: Partial<CustomerHeader>
  discountPct?: number
}
