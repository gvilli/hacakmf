"use client"

import { useState } from "react"
import { useForm } from "react-hook-form"
import { zodResolver } from "@hookform/resolvers/zod"
import * as z from "zod"
import { CalendarIcon } from "lucide-react"
import { format } from "date-fns"
import { it } from "date-fns/locale"

import { Button } from "@/components/ui/button"
import { Input } from "@/components/ui/input"
import { Calendar } from "@/components/ui/calendar"
import {
  Form,
  FormControl,
  FormField,
  FormItem,
  FormLabel,
  FormMessage,
} from "@/components/ui/form"
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from "@/components/ui/select"
import {
  Popover,
  PopoverContent,
  PopoverTrigger,
} from "@/components/ui/popover"
import { Textarea } from "@/components/ui/textarea"
import { ConfirmDialog } from "@/components/ui/confirm-dialog"
import { cn } from "@/lib/utils"
import { t } from "@/lib/i18n"
import type { Offer, MarketType, UpdateOfferPayload } from "@/lib/types/offer"

const offerEditSchema = z.object({
  companyName: z.string().min(1, { message: t("offer.form.required") }),
  address: z.string().min(1, { message: t("offer.form.required") }),
  city: z.string().min(1, { message: t("offer.form.required") }),
  contactName: z.string().min(1, { message: t("offer.form.required") }),
  phone: z.string().optional(),
  email: z.string().email({ message: t("offer.form.invalidEmail") }),
  installationDate: z.date({ required_error: t("offer.form.required") }),
  marketType: z.enum(["STAMPISTA", "PRODUZIONE_SERIE", "LAMIERA", "OTHER"] as const),
  notes: z.string().optional(),
  discountPct: z
    .number()
    .min(0, { message: t("offer.form.discountRange") })
    .max(100, { message: t("offer.form.discountRange") }),
})

type OfferEditFormValues = z.infer<typeof offerEditSchema>

interface OfferEditFormProps {
  offer: Offer
  onSubmit: (payload: UpdateOfferPayload) => void
  onCancel: () => void
  isSubmitting?: boolean
}

const MARKET_TYPES: MarketType[] = ["STAMPISTA", "PRODUZIONE_SERIE", "LAMIERA", "OTHER"]

export function OfferEditForm({
  offer,
  onSubmit,
  onCancel,
  isSubmitting = false,
}: OfferEditFormProps) {
  const [showDiscardDialog, setShowDiscardDialog] = useState(false)

  const form = useForm<OfferEditFormValues>({
    resolver: zodResolver(offerEditSchema),
    defaultValues: {
      companyName: offer.customerHeader.companyName,
      address: offer.customerHeader.address,
      city: offer.customerHeader.city,
      contactName: offer.customerHeader.contactName,
      phone: offer.customerHeader.phone || "",
      email: offer.customerHeader.email,
      installationDate: new Date(offer.customerHeader.installationDate),
      marketType: offer.customerHeader.marketType,
      notes: offer.customerHeader.notes || "",
      discountPct: offer.discountPct,
    },
  })

  const handleCancel = () => {
    if (form.formState.isDirty) {
      setShowDiscardDialog(true)
    } else {
      onCancel()
    }
  }

  const handleFormSubmit = (values: OfferEditFormValues) => {
    const payload: UpdateOfferPayload = {
      customerHeader: {
        companyName: values.companyName,
        address: values.address,
        city: values.city,
        contactName: values.contactName,
        phone: values.phone,
        email: values.email,
        installationDate: format(values.installationDate, "yyyy-MM-dd"),
        marketType: values.marketType,
        notes: values.notes,
      },
      discountPct: values.discountPct,
    }
    onSubmit(payload)
  }

  return (
    <Form {...form}>
      <form onSubmit={form.handleSubmit(handleFormSubmit)} className="space-y-6">
        <div className="space-y-4">
          <h3 className="text-sm font-medium">{t("offer.detail.section.customer")}</h3>

          <div className="grid grid-cols-2 gap-4">
            <FormField
              control={form.control}
              name="companyName"
              render={({ field }) => (
                <FormItem className="col-span-2">
                  <FormLabel>{t("offer.customerHeader.companyName")}</FormLabel>
                  <FormControl>
                    <Input {...field} />
                  </FormControl>
                  <FormMessage />
                </FormItem>
              )}
            />

            <FormField
              control={form.control}
              name="marketType"
              render={({ field }) => (
                <FormItem>
                  <FormLabel>{t("offer.customerHeader.marketType")}</FormLabel>
                  <Select onValueChange={field.onChange} defaultValue={field.value}>
                    <FormControl>
                      <SelectTrigger className="w-full">
                        <SelectValue />
                      </SelectTrigger>
                    </FormControl>
                    <SelectContent>
                      {MARKET_TYPES.map((type) => (
                        <SelectItem key={type} value={type}>
                          {t(`offer.marketType.values.${type}`)}
                        </SelectItem>
                      ))}
                    </SelectContent>
                  </Select>
                  <FormMessage />
                </FormItem>
              )}
            />

            <FormField
              control={form.control}
              name="installationDate"
              render={({ field }) => (
                <FormItem>
                  <FormLabel>{t("offer.customerHeader.installationDate")}</FormLabel>
                  <Popover>
                    <PopoverTrigger asChild>
                      <FormControl>
                        <Button
                          variant="outline"
                          className={cn(
                            "w-full pl-3 text-left font-normal",
                            !field.value && "text-muted-foreground"
                          )}
                        >
                          {field.value ? (
                            format(field.value, "PPP", { locale: it })
                          ) : (
                            <span>{t("offer.form.required")}</span>
                          )}
                          <CalendarIcon className="ml-auto size-4 opacity-50" />
                        </Button>
                      </FormControl>
                    </PopoverTrigger>
                    <PopoverContent className="w-auto p-0" align="start">
                      <Calendar
                        mode="single"
                        selected={field.value}
                        onSelect={field.onChange}
                        disabled={(date) => date < new Date()}
                        initialFocus
                      />
                    </PopoverContent>
                  </Popover>
                  <FormMessage />
                </FormItem>
              )}
            />

            <FormField
              control={form.control}
              name="address"
              render={({ field }) => (
                <FormItem>
                  <FormLabel>{t("offer.customerHeader.address")}</FormLabel>
                  <FormControl>
                    <Input {...field} />
                  </FormControl>
                  <FormMessage />
                </FormItem>
              )}
            />

            <FormField
              control={form.control}
              name="city"
              render={({ field }) => (
                <FormItem>
                  <FormLabel>{t("offer.customerHeader.city")}</FormLabel>
                  <FormControl>
                    <Input {...field} />
                  </FormControl>
                  <FormMessage />
                </FormItem>
              )}
            />

            <FormField
              control={form.control}
              name="contactName"
              render={({ field }) => (
                <FormItem>
                  <FormLabel>{t("offer.customerHeader.contactName")}</FormLabel>
                  <FormControl>
                    <Input {...field} />
                  </FormControl>
                  <FormMessage />
                </FormItem>
              )}
            />

            <FormField
              control={form.control}
              name="phone"
              render={({ field }) => (
                <FormItem>
                  <FormLabel>{t("offer.customerHeader.phone")}</FormLabel>
                  <FormControl>
                    <Input {...field} type="tel" />
                  </FormControl>
                  <FormMessage />
                </FormItem>
              )}
            />

            <FormField
              control={form.control}
              name="email"
              render={({ field }) => (
                <FormItem className="col-span-2">
                  <FormLabel>{t("offer.customerHeader.email")}</FormLabel>
                  <FormControl>
                    <Input {...field} type="email" />
                  </FormControl>
                  <FormMessage />
                </FormItem>
              )}
            />

            <FormField
              control={form.control}
              name="notes"
              render={({ field }) => (
                <FormItem className="col-span-2">
                  <FormLabel>{t("offer.customerHeader.notes")}</FormLabel>
                  <FormControl>
                    <Textarea {...field} rows={2} />
                  </FormControl>
                  <FormMessage />
                </FormItem>
              )}
            />
          </div>
        </div>

        <div className="space-y-4">
          <h3 className="text-sm font-medium">{t("offer.detail.section.pricing")}</h3>

          <FormField
            control={form.control}
            name="discountPct"
            render={({ field }) => (
              <FormItem>
                <FormLabel>{t("offer.pricing.discountPct")}</FormLabel>
                <FormControl>
                  <div className="relative">
                    <Input
                      {...field}
                      type="number"
                      min={0}
                      max={100}
                      step={0.1}
                      className="pr-8"
                      onChange={(e) => field.onChange(parseFloat(e.target.value) || 0)}
                    />
                    <span className="absolute right-3 top-1/2 -translate-y-1/2 text-sm text-muted-foreground">
                      %
                    </span>
                  </div>
                </FormControl>
                <FormMessage />
              </FormItem>
            )}
          />
        </div>

        <div className="flex justify-end gap-3 pt-4 border-t">
          <Button type="button" variant="outline" onClick={handleCancel}>
            {t("offer.actions.cancel")}
          </Button>
          <Button type="submit" disabled={isSubmitting}>
            {t("offer.actions.save")}
          </Button>
        </div>
      </form>

      <ConfirmDialog
        open={showDiscardDialog}
        onOpenChange={setShowDiscardDialog}
        title={t("common.dialog.discard.title")}
        description={t("common.dialog.discard.description")}
        confirmLabel={t("common.dialog.discard.confirm")}
        variant="destructive"
        onConfirm={() => {
          setShowDiscardDialog(false)
          onCancel()
        }}
      />
    </Form>
  )
}
