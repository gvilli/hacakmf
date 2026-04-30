import {
  Empty,
  EmptyHeader,
  EmptyMedia,
  EmptyTitle,
  EmptyDescription,
} from "@/components/ui/empty"
import { IllustrationPlaceholder } from "@/components/ui/illustration-placeholder"
import { t } from "@/lib/i18n"

export function PlaceholderContent() {
  return (
    <div className="flex flex-1 items-center justify-center p-6">
      <Empty className="border-none">
        <EmptyHeader>
          <EmptyMedia>
            <IllustrationPlaceholder type="empty-inbox" className="size-28" />
          </EmptyMedia>
          <EmptyTitle>{t("common.empty.headline")}</EmptyTitle>
          <EmptyDescription>
            {t("common.empty.description")}
          </EmptyDescription>
        </EmptyHeader>
      </Empty>
    </div>
  )
}
