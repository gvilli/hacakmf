"use client"

import { t } from "@/lib/i18n"
import {
  Table,
  TableBody,
  TableCell,
  TableHead,
  TableHeader,
  TableRow,
} from "@/components/ui/table"
import { Empty, EmptyHeader, EmptyMedia, EmptyDescription, EmptyTitle } from "@/components/ui/empty"
import { IllustrationPlaceholder } from "@/components/ui/illustration-placeholder"
import type { LineItem } from "@/lib/types/offer"

interface OfferLineItemsSectionProps {
  lineItems: LineItem[]
}

function formatCurrency(value: number): string {
  return new Intl.NumberFormat("it-IT", {
    style: "currency",
    currency: "EUR",
  }).format(value)
}

export function OfferLineItemsSection({ lineItems }: OfferLineItemsSectionProps) {
  return (
    <div className="space-y-2">
      <h3 className="text-sm font-medium">{t("offer.detail.section.lineItems")}</h3>
      
      {lineItems.length === 0 ? (
        <Empty className="py-8">
          <EmptyHeader>
            <EmptyMedia>
              <IllustrationPlaceholder type="empty-list" className="size-20" />
            </EmptyMedia>
            <EmptyTitle>{t("offer.lineItem.empty")}</EmptyTitle>
            <EmptyDescription>{t("common.empty.description")}</EmptyDescription>
          </EmptyHeader>
        </Empty>
      ) : (
        <div className="rounded-lg border">
          <Table>
            <TableHeader>
              <TableRow>
                <TableHead>{t("offer.lineItem.moduleCode")}</TableHead>
                <TableHead>{t("offer.lineItem.moduleName")}</TableHead>
                <TableHead className="text-center">{t("offer.lineItem.quantity")}</TableHead>
                <TableHead className="text-right">{t("offer.lineItem.listPrice")}</TableHead>
                <TableHead className="text-right">{t("offer.lineItem.lineTotal")}</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {lineItems.map((item) => (
                <TableRow key={item.id}>
                  <TableCell className="font-mono text-xs">{item.moduleCode}</TableCell>
                  <TableCell>{item.moduleName}</TableCell>
                  <TableCell className="text-center">{item.quantity}</TableCell>
                  <TableCell className="text-right tabular-nums">
                    {formatCurrency(item.listPrice)}
                  </TableCell>
                  <TableCell className="text-right tabular-nums font-medium">
                    {formatCurrency(item.lineTotal)}
                  </TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
        </div>
      )}
    </div>
  )
}
