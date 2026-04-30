import { RefreshCw } from "lucide-react"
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

interface OfferListErrorProps {
  onRetry: () => void
}

export function OfferListError({ onRetry }: OfferListErrorProps) {
  return (
    <Empty className="min-h-[400px] border border-destructive/20 bg-destructive/5">
      <EmptyHeader>
        <EmptyMedia>
          <IllustrationPlaceholder type="error" className="size-32" />
        </EmptyMedia>
        <EmptyTitle className="text-destructive">
          {t("offer.offer.error.headline")}
        </EmptyTitle>
        <EmptyDescription>
          {t("offer.offer.error.description")}
        </EmptyDescription>
      </EmptyHeader>
      <EmptyContent>
        <Button variant="outline" onClick={onRetry} size="lg">
          <RefreshCw className="size-4" />
          {t("common.error.retry")}
        </Button>
      </EmptyContent>
    </Empty>
  )
}
