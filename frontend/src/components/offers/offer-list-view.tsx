"use client"

import { useState } from "react"
import { Plus } from "lucide-react"
import { Button } from "@/components/ui/button"
import { t } from "@/lib/i18n"
import type { Offer, OfferStatus } from "@/lib/types/offer"
import { OfferFilterChips } from "./offer-filter-chips"
import { OfferListTable } from "./offer-list-table"
import { OfferListEmpty } from "./offer-list-empty"
import { OfferListError } from "./offer-list-error"
import { OfferListSkeleton } from "./offer-list-skeleton"

type FilterValue = OfferStatus | "ALL"

interface OfferListViewProps {
  offers: Offer[]
  isLoading: boolean
  isError: boolean
  onRetry: () => void
  onCreateOffer: () => void
  onSelectOffer: (offer: Offer) => void
}

export function OfferListView({
  offers,
  isLoading,
  isError,
  onRetry,
  onCreateOffer,
  onSelectOffer,
}: OfferListViewProps) {
  const [activeFilter, setActiveFilter] = useState<FilterValue>("ALL")
  const [sortBy, setSortBy] = useState<keyof Offer | null>("updatedAt")
  const [sortOrder, setSortOrder] = useState<"asc" | "desc">("desc")

  const handleSort = (column: keyof Offer) => {
    if (sortBy === column) {
      setSortOrder(sortOrder === "asc" ? "desc" : "asc")
    } else {
      setSortBy(column)
      setSortOrder("asc")
    }
  }

  const filteredOffers = offers.filter((offer) => {
    if (activeFilter === "ALL") return true
    return offer.status === activeFilter
  })

  // Loading state
  if (isLoading) {
    return (
      <div className="space-y-6">
        <div className="flex items-center justify-between">
          <h1 className="text-2xl font-semibold tracking-tight">{t("offer.offer.title")}</h1>
        </div>
        <OfferListSkeleton rows={5} />
      </div>
    )
  }

  // Error state
  if (isError) {
    return (
      <div className="space-y-6">
        <div className="flex items-center justify-between">
          <h1 className="text-2xl font-semibold tracking-tight">{t("offer.offer.title")}</h1>
          <Button onClick={onCreateOffer}>
            <Plus className="size-4" />
            {t("offer.actions.create")}
          </Button>
        </div>
        <OfferListError onRetry={onRetry} />
      </div>
    )
  }

  // Empty state
  if (offers.length === 0) {
    return (
      <div className="space-y-6">
        <div className="flex items-center justify-between">
          <h1 className="text-2xl font-semibold tracking-tight">{t("offer.offer.title")}</h1>
        </div>
        <OfferListEmpty onCreateOffer={onCreateOffer} />
      </div>
    )
  }

  // Success state with data
  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <h1 className="text-2xl font-semibold tracking-tight">{t("offer.offer.title")}</h1>
        <Button onClick={onCreateOffer}>
          <Plus className="size-4" />
          {t("offer.actions.create")}
        </Button>
      </div>

      <div className="space-y-4">
        <OfferFilterChips
          activeFilter={activeFilter}
          onFilterChange={setActiveFilter}
        />

        <OfferListTable
          offers={filteredOffers}
          sortBy={sortBy}
          sortOrder={sortOrder}
          onSort={handleSort}
          onSelectOffer={onSelectOffer}
        />
      </div>
    </div>
  )
}
