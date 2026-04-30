"use client"

import { ArrowUpDown } from "lucide-react"
import { Button } from "@/components/ui/button"
import {
  Table,
  TableBody,
  TableCell,
  TableHead,
  TableHeader,
  TableRow,
} from "@/components/ui/table"
import { t } from "@/lib/i18n"
import type { Offer } from "@/lib/types/offer"
import { OfferStatusBadge } from "./offer-status-badge"

interface OfferListTableProps {
  offers: Offer[]
  sortBy: keyof Offer | null
  sortOrder: "asc" | "desc"
  onSort: (column: keyof Offer) => void
  onSelectOffer: (offer: Offer) => void
}

function formatCurrency(value: number): string {
  return new Intl.NumberFormat("it-IT", {
    style: "currency",
    currency: "EUR",
  }).format(value)
}

function formatDate(dateString: string): string {
  return new Intl.DateTimeFormat("it-IT", {
    day: "2-digit",
    month: "short",
    year: "numeric",
  }).format(new Date(dateString))
}

interface SortableHeaderProps {
  column: keyof Offer
  labelKey: string
  currentSort: keyof Offer | null
  sortOrder: "asc" | "desc"
  onSort: (column: keyof Offer) => void
  className?: string
}

function SortableHeader({ column, labelKey, currentSort, sortOrder, onSort, className }: SortableHeaderProps) {
  const isActive = currentSort === column
  
  return (
    <TableHead className={className}>
      <Button
        variant="ghost"
        size="sm"
        onClick={() => onSort(column)}
        className="-ml-3 h-8 data-[state=active]:font-semibold"
        data-state={isActive ? "active" : undefined}
      >
        {t(labelKey)}
        <ArrowUpDown className={`size-3.5 ${isActive ? "opacity-100" : "opacity-50"}`} />
      </Button>
    </TableHead>
  )
}

export function OfferListTable({
  offers,
  sortBy,
  sortOrder,
  onSort,
  onSelectOffer,
}: OfferListTableProps) {
  return (
    <div className="rounded-lg border">
      <Table>
        <TableHeader>
          <TableRow>
            <SortableHeader
              column="offerCode"
              labelKey="offer.offer.table.offerCode"
              currentSort={sortBy}
              sortOrder={sortOrder}
              onSort={onSort}
            />
            <TableHead>{t("offer.offer.table.customer")}</TableHead>
            <SortableHeader
              column="status"
              labelKey="offer.offer.table.status"
              currentSort={sortBy}
              sortOrder={sortOrder}
              onSort={onSort}
            />
            <SortableHeader
              column="endUserPrice"
              labelKey="offer.offer.table.endUserPrice"
              currentSort={sortBy}
              sortOrder={sortOrder}
              onSort={onSort}
              className="text-right"
            />
            <SortableHeader
              column="updatedAt"
              labelKey="offer.offer.table.updatedAt"
              currentSort={sortBy}
              sortOrder={sortOrder}
              onSort={onSort}
              className="text-right"
            />
          </TableRow>
        </TableHeader>
        <TableBody>
          {offers.map((offer) => (
            <TableRow
              key={offer.id}
              className="cursor-pointer"
              onClick={() => onSelectOffer(offer)}
            >
              <TableCell className="font-medium">{offer.offerCode}</TableCell>
              <TableCell>
                <div className="flex flex-col gap-0.5">
                  <span className="font-medium">{offer.customerHeader.companyName}</span>
                  <span className="text-sm text-muted-foreground">{offer.customerHeader.city}</span>
                </div>
              </TableCell>
              <TableCell>
                <OfferStatusBadge status={offer.status} />
              </TableCell>
              <TableCell className="text-right font-medium tabular-nums">
                {formatCurrency(offer.endUserPrice)}
              </TableCell>
              <TableCell className="text-right text-muted-foreground">
                {formatDate(offer.updatedAt)}
              </TableCell>
            </TableRow>
          ))}
        </TableBody>
      </Table>
    </div>
  )
}
