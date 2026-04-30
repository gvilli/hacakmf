"use client"

import { useState } from "react"
import { useRouter } from "next/navigation"

import { useOffers, useUpdateOffer } from "@/hooks/use-offers"
import { OfferListView } from "@/components/offers/offer-list-view"
import { OfferDetailDrawer } from "@/components/offers/offer-detail-drawer"
import type { Offer, UpdateOfferPayload } from "@/lib/types/offer"

export default function OffersPage() {
  const router = useRouter()
  const [selectedOffer, setSelectedOffer] = useState<Offer | null>(null)
  const [drawerOpen, setDrawerOpen] = useState(false)

  const { data: offers = [], isLoading, isError, refetch } = useOffers({})
  const updateOffer = useUpdateOffer()

  const handleSelectOffer = (offer: Offer) => {
    setSelectedOffer(offer)
    setDrawerOpen(true)
  }

  const handleSubmit = (offerId: string, payload: UpdateOfferPayload) => {
    updateOffer.mutate({ offerId, payload })
  }

  return (
    <>
      <div className="p-6">
        <OfferListView
          offers={offers}
          isLoading={isLoading}
          isError={isError}
          onRetry={() => refetch()}
          onCreateOffer={() => router.push("/offers/new")}
          onSelectOffer={handleSelectOffer}
        />
      </div>

      <OfferDetailDrawer
        offer={selectedOffer}
        open={drawerOpen}
        onOpenChange={setDrawerOpen}
        onSubmit={handleSubmit}
        isSubmitting={updateOffer.isPending}
        onOfferDeleted={() => setDrawerOpen(false)}
      />
    </>
  )
}
