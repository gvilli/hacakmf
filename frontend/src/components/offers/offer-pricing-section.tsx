"use client"

import { t } from "@/lib/i18n"
import type { Offer } from "@/lib/types/offer"

interface OfferPricingSectionProps {
  offer: Offer
}

function formatCurrency(value: number): string {
  return new Intl.NumberFormat("it-IT", {
    style: "currency",
    currency: "EUR",
  }).format(value)
}

function formatPercent(value: number): string {
  return new Intl.NumberFormat("it-IT", {
    style: "percent",
    minimumFractionDigits: 1,
    maximumFractionDigits: 1,
  }).format(value / 100)
}

interface PricingRowProps {
  label: string
  value: string
  highlight?: boolean
}

function PricingRow({ label, value, highlight }: PricingRowProps) {
  return (
    <div className="flex items-center justify-between py-2">
      <span className={`text-sm ${highlight ? "font-medium" : "text-muted-foreground"}`}>
        {label}
      </span>
      <span className={`text-sm tabular-nums ${highlight ? "font-semibold" : ""}`}>
        {value}
      </span>
    </div>
  )
}

export function OfferPricingSection({ offer }: OfferPricingSectionProps) {
  // Calculate list price total from line items
  const listPriceTotal = offer.lineItems.reduce((sum, item) => sum + item.lineTotal, 0)

  return (
    <div className="space-y-2">
      <h3 className="text-sm font-medium">{t("offer.detail.section.pricing")}</h3>
      <div className="rounded-lg border p-4">
        <PricingRow
          label={t("offer.pricing.listPrice")}
          value={formatCurrency(listPriceTotal)}
        />
        <PricingRow
          label={t("offer.pricing.discountPct")}
          value={formatPercent(offer.discountPct)}
        />
        <div className="my-2 border-t" />
        <PricingRow
          label={t("offer.pricing.endUserPrice")}
          value={formatCurrency(offer.endUserPrice)}
          highlight
        />
        <div className="my-2 border-t" />
        <PricingRow
          label={`${t("offer.pricing.maintenanceAmount")} (${offer.maintenanceMonths} ${t("offer.pricing.maintenanceMonths")})`}
          value={formatCurrency(offer.maintenanceAmount)}
        />
      </div>
    </div>
  )
}
