"use client"

import { AlertCircle, CheckCircle2 } from "lucide-react"
import { Alert, AlertDescription, AlertTitle } from "@/components/ui/alert"
import { t } from "@/lib/i18n"
import type { ValidationViolation } from "@/lib/types/offer"

interface OfferValidationSectionProps {
  violations: ValidationViolation[]
}

export function OfferValidationSection({ violations }: OfferValidationSectionProps) {
  return (
    <div className="space-y-2">
      <h3 className="text-sm font-medium">{t("offer.detail.section.validation")}</h3>
      
      {violations.length === 0 ? (
        <Alert>
          <CheckCircle2 className="size-4 text-green-600" />
          <AlertTitle>{t("offer.validation.noViolations")}</AlertTitle>
        </Alert>
      ) : (
        <div className="space-y-2">
          {violations.map((violation, index) => (
            <Alert key={index} variant="destructive">
              <AlertCircle className="size-4" />
              <AlertTitle>{violation.code}</AlertTitle>
              <AlertDescription>{violation.message}</AlertDescription>
            </Alert>
          ))}
        </div>
      )}
    </div>
  )
}
