// Strangler pattern: swap fetchOffers* for real HTTP when backend is ready.
// Only this file changes — hooks, components, and pages stay untouched.
import type { Offer, UpdateOfferPayload } from "@/lib/types/offer"
import { mockOffers } from "@/lib/mock-data/offers"

const delay = (ms: number) => new Promise((r) => setTimeout(r, ms))

export interface FetchOffersParams {
  status?: Offer["status"]
  sortBy?: keyof Offer
  sortOrder?: "asc" | "desc"
}

// Mock adapter — replace body with real fetch() to connect to backend
export async function fetchOffers(params: FetchOffersParams): Promise<Offer[]> {
  await delay(600)
  let results = [...mockOffers]
  if (params.status) {
    results = results.filter((o) => o.status === params.status)
  }
  if (params.sortBy) {
    const key = params.sortBy
    const dir = params.sortOrder === "asc" ? 1 : -1
    results.sort((a, b) => {
      const av = a[key] as string | number
      const bv = b[key] as string | number
      return av < bv ? -dir : av > bv ? dir : 0
    })
  }
  return results
}

// Mock adapter — replace body with PATCH /offers/{offerId}
export async function updateOffer(
  offerId: string,
  payload: UpdateOfferPayload
): Promise<Offer> {
  await delay(400)
  const offer = mockOffers.find((o) => o.id === offerId)
  if (!offer) throw new Error(`Offer ${offerId} not found`)
  return {
    ...offer,
    customerHeader: { ...offer.customerHeader, ...payload.customerHeader },
    discountPct: payload.discountPct ?? offer.discountPct,
    updatedAt: new Date().toISOString(),
  }
}
