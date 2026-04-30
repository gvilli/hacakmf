"use client"

import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query"
import { fetchOffers, updateOffer, type FetchOffersParams } from "@/lib/api/offers"
import type { UpdateOfferPayload } from "@/lib/types/offer"

export function useOffers(params: FetchOffersParams = {}) {
  return useQuery({
    queryKey: ["offers", params],
    queryFn: () => fetchOffers(params),
  })
}

export function useUpdateOffer() {
  const queryClient = useQueryClient()
  return useMutation({
    mutationFn: ({
      offerId,
      payload,
    }: {
      offerId: string
      payload: UpdateOfferPayload
    }) => updateOffer(offerId, payload),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["offers"] })
    },
  })
}
