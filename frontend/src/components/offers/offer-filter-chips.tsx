"use client"

import { Button } from "@/components/ui/button"
import { t } from "@/lib/i18n"
import type { OfferStatus } from "@/lib/types/offer"
import { cn } from "@/lib/utils"

type FilterValue = OfferStatus | "ALL"

interface OfferFilterChipsProps {
  activeFilter: FilterValue
  onFilterChange: (filter: FilterValue) => void
}

const filters: { value: FilterValue; labelKey: string }[] = [
  { value: "ALL", labelKey: "offer.offer.filter.all" },
  { value: "DRAFT", labelKey: "offer.offer.filter.draft" },
  { value: "PENDING_APPROVAL", labelKey: "offer.offer.filter.pendingApproval" },
  { value: "CONFIRMED", labelKey: "offer.offer.filter.confirmed" },
]

export function OfferFilterChips({ activeFilter, onFilterChange }: OfferFilterChipsProps) {
  return (
    <div className="flex flex-wrap gap-2">
      {filters.map((filter) => (
        <Button
          key={filter.value}
          variant={activeFilter === filter.value ? "default" : "outline"}
          size="sm"
          onClick={() => onFilterChange(filter.value)}
          className={cn(
            "h-8 rounded-full px-3 text-sm",
            activeFilter !== filter.value && "bg-background"
          )}
        >
          {t(filter.labelKey)}
        </Button>
      ))}
    </div>
  )
}
