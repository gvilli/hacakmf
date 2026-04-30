"use client"

import { useState } from "react"
import { Pencil } from "lucide-react"
import { toast } from "sonner"

import { Button } from "@/components/ui/button"
import {
  Sheet,
  SheetContent,
  SheetHeader,
  SheetTitle,
  SheetDescription,
} from "@/components/ui/sheet"
import { ScrollArea } from "@/components/ui/scroll-area"
import { Separator } from "@/components/ui/separator"
import { t } from "@/lib/i18n"
import type { Offer, UpdateOfferPayload } from "@/lib/types/offer"

import { OfferStatusBadge } from "./offer-status-badge"
import { OfferCustomerSection } from "./offer-customer-section"
import { OfferPricingSection } from "./offer-pricing-section"
import { OfferLineItemsSection } from "./offer-line-items-section"
import { OfferValidationSection } from "./offer-validation-section"
import { OfferEditForm } from "./offer-edit-form"

interface OfferDetailDrawerProps {
  offer: Offer | null
  open: boolean
  onOpenChange: (open: boolean) => void
  onSubmit: (offerId: string, payload: UpdateOfferPayload) => void
  isSubmitting?: boolean
  onOfferDeleted?: (offerId: string) => void
}

export function OfferDetailDrawer({
  offer,
  open,
  onOpenChange,
  onSubmit,
  isSubmitting = false,
  onOfferDeleted,
}: OfferDetailDrawerProps) {
  const [isEditing, setIsEditing] = useState(false)

  if (!offer) return null

  const canEdit = offer.status === "DRAFT"

  const handleSubmit = (payload: UpdateOfferPayload) => {
    onSubmit(offer.id, payload)
    setIsEditing(false)
    toast.success(t("offer.toast.updateSuccess"), { description: offer.offerCode })
  }

  const handleClose = () => {
    setIsEditing(false)
    onOpenChange(false)
  }

  return (
    <Sheet open={open} onOpenChange={handleClose}>
      <SheetContent className="w-full sm:max-w-lg">
        <SheetHeader className="space-y-1">
          <div className="flex items-center gap-3">
            <SheetTitle className="text-lg">{offer.offerCode}</SheetTitle>
            <OfferStatusBadge status={offer.status} />
          </div>
          <SheetDescription>{t("offer.detail.title")}</SheetDescription>
        </SheetHeader>

        <ScrollArea className="h-[calc(100vh-10rem)] pr-4">
          {isEditing ? (
            <div className="py-6">
              <OfferEditForm
                offer={offer}
                onSubmit={handleSubmit}
                onCancel={() => setIsEditing(false)}
                isSubmitting={isSubmitting}
              />
            </div>
          ) : (
            <div className="space-y-6 py-6">
              {canEdit && (
                <div className="flex justify-end">
                  <Button variant="outline" size="sm" onClick={() => setIsEditing(true)}>
                    <Pencil className="size-4" />
                    {t("offer.actions.edit")}
                  </Button>
                </div>
              )}

              <OfferCustomerSection customerHeader={offer.customerHeader} />
              <Separator />
              <OfferPricingSection offer={offer} />
              <Separator />
              <OfferLineItemsSection lineItems={offer.lineItems} />
              <Separator />
              <OfferValidationSection violations={offer.validationViolations} />
            </div>
          )}
        </ScrollArea>
      </SheetContent>
    </Sheet>
  )
}
