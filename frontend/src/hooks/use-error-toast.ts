"use client"

import { toast } from "sonner"
import { t } from "@/lib/i18n"

interface ErrorToastOptions {
  title?: string
  description?: string
  onRetry?: () => void
}

/**
 * Global error toast with optional retry action.
 * Uses sonner for toast notifications with consistent styling.
 */
export function useErrorToast() {
  const showError = ({
    title = t("common.error.headline"),
    description = t("common.error.description"),
    onRetry,
  }: ErrorToastOptions = {}) => {
    toast.error(title, {
      description,
      duration: 8000,
      action: onRetry
        ? {
            label: t("common.error.retry"),
            onClick: onRetry,
          }
        : undefined,
    })
  }

  const showNetworkError = (onRetry?: () => void) => {
    showError({
      title: t("common.error.network.headline"),
      description: t("common.error.network.description"),
      onRetry,
    })
  }

  const showValidationError = (message?: string) => {
    showError({
      title: t("common.error.validation.headline"),
      description: message ?? t("common.error.validation.description"),
    })
  }

  return {
    showError,
    showNetworkError,
    showValidationError,
  }
}

/**
 * Direct error toast function for use outside of React components.
 */
export function showErrorToast(options: ErrorToastOptions = {}) {
  const {
    title = t("common.error.headline"),
    description = t("common.error.description"),
    onRetry,
  } = options

  toast.error(title, {
    description,
    duration: 8000,
    action: onRetry
      ? {
          label: t("common.error.retry"),
          onClick: onRetry,
        }
      : undefined,
  })
}
