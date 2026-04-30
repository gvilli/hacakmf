"use client"

import { t } from "@/lib/i18n"
import type { CustomerHeader, MarketType } from "@/lib/types/offer"

interface OfferCustomerSectionProps {
  customerHeader: CustomerHeader
}

function formatDate(dateString: string): string {
  return new Intl.DateTimeFormat("it-IT", {
    day: "2-digit",
    month: "long",
    year: "numeric",
  }).format(new Date(dateString))
}

interface FieldRowProps {
  label: string
  value: string | undefined
}

function FieldRow({ label, value }: FieldRowProps) {
  return (
    <div className="flex flex-col gap-1">
      <span className="text-xs text-muted-foreground">{label}</span>
      <span className="text-sm">{value || "-"}</span>
    </div>
  )
}

export function OfferCustomerSection({ customerHeader }: OfferCustomerSectionProps) {
  return (
    <div className="space-y-4">
      <h3 className="text-sm font-medium">{t("offer.detail.section.customer")}</h3>
      <div className="grid grid-cols-2 gap-4">
        <FieldRow 
          label={t("offer.customerHeader.companyName")} 
          value={customerHeader.companyName} 
        />
        <FieldRow 
          label={t("offer.customerHeader.marketType")} 
          value={t(`offer.marketType.${customerHeader.marketType}`)} 
        />
        <FieldRow 
          label={t("offer.customerHeader.address")} 
          value={customerHeader.address} 
        />
        <FieldRow 
          label={t("offer.customerHeader.city")} 
          value={customerHeader.city} 
        />
        <FieldRow 
          label={t("offer.customerHeader.contactName")} 
          value={customerHeader.contactName} 
        />
        <FieldRow 
          label={t("offer.customerHeader.phone")} 
          value={customerHeader.phone} 
        />
        <FieldRow 
          label={t("offer.customerHeader.email")} 
          value={customerHeader.email} 
        />
        <FieldRow 
          label={t("offer.customerHeader.installationDate")} 
          value={formatDate(customerHeader.installationDate)} 
        />
        {customerHeader.notes && (
          <div className="col-span-2">
            <FieldRow 
              label={t("offer.customerHeader.notes")} 
              value={customerHeader.notes} 
            />
          </div>
        )}
      </div>
    </div>
  )
}
