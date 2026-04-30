import { Badge } from "@/components/ui/badge"
import { t } from "@/lib/i18n"
import type { OfferStatus } from "@/lib/types/offer"
import { cn } from "@/lib/utils"

interface OfferStatusBadgeProps {
  status: OfferStatus
}

const statusStyles: Record<OfferStatus, string> = {
  DRAFT: "bg-zinc-100 text-zinc-700 border-zinc-200",
  PENDING_APPROVAL: "bg-amber-50 text-amber-700 border-amber-200",
  CONFIRMED: "bg-green-50 text-green-700 border-green-200",
}

export function OfferStatusBadge({ status }: OfferStatusBadgeProps) {
  return (
    <Badge variant="outline" className={cn(statusStyles[status])}>
      {t(`offer.offer.status.${status}`)}
    </Badge>
  )
}
