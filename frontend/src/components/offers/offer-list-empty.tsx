import { Plus } from "lucide-react"
import { Button } from "@/components/ui/button"
import {
  Empty,
  EmptyHeader,
  EmptyMedia,
  EmptyTitle,
  EmptyDescription,
  EmptyContent,
} from "@/components/ui/empty"
import { IllustrationPlaceholder } from "@/components/ui/illustration-placeholder"
import { t } from "@/lib/i18n"

interface OfferListEmptyProps {
  onCreateOffer: () => void
}

export function OfferListEmpty({ onCreateOffer }: OfferListEmptyProps) {
  return (
    <Empty className="min-h-[400px] border">
      <EmptyHeader>
        <EmptyMedia>
          <IllustrationPlaceholder type="empty-list" className="size-32" />
        </EmptyMedia>
        <EmptyTitle>{t("offer.offer.empty.headline")}</EmptyTitle>
        <EmptyDescription>
          {t("offer.offer.empty.description")}
        </EmptyDescription>
      </EmptyHeader>
      <EmptyContent>
        <Button onClick={onCreateOffer} size="lg">
          <Plus className="size-4" />
          {t("offer.offer.empty.cta")}
        </Button>
      </EmptyContent>
    </Empty>
  )
}
