// English translations — keys match v0/i18n_seed.json exactly
const en: Record<string, string> = {
  // App
  "app.name": "Sales Configurator",

  // Navigation
  "nav.offers": "Offers",
  "nav.newOffer": "New Offer",
  "nav.catalogue": "Catalogue",
  "nav.orders": "Orders",
  "nav.productFamilies": "Product Families",
  "nav.modules": "Modules",
  "nav.dependencyRules": "Dependency Rules",
  "nav.settings": "Settings",

  // Common
  "common.empty.headline": "Nothing here yet",
  "common.empty.description": "Create your first item to get started.",
  "common.error.headline": "Something went wrong",
  "common.error.description": "An unexpected error occurred. Please try again.",
  "common.error.retry": "Retry",
  "common.error.network.headline": "Cannot reach the server",
  "common.error.network.description": "Check your connection and try again.",
  "common.error.validation.headline": "Validation error",
  "common.error.validation.description": "One or more fields are invalid.",
  "common.loading": "Loading…",

  // Dialog
  "common.dialog.confirm": "Confirm",
  "common.dialog.cancel": "Cancel",
  "common.dialog.delete.title": "Delete this item?",
  "common.dialog.delete.description": "This action cannot be undone.",
  "common.dialog.delete.confirm": "Delete",
  "common.dialog.discard.title": "Discard changes?",
  "common.dialog.discard.description": "Your unsaved changes will be lost.",
  "common.dialog.discard.confirm": "Discard",

  // Offer list
  "offer.offer.title": "Offers",
  "offer.offer.empty.headline": "No Offers yet",
  "offer.offer.empty.description": "Create your first Offer to start quoting.",
  "offer.offer.empty.cta": "New Offer",
  "offer.offer.error.headline": "Could not load Offers",
  "offer.offer.error.description": "Check your connection and try again.",

  // Offer status
  "offer.offer.status.DRAFT": "Draft",
  "offer.offer.status.PENDING_APPROVAL": "Pending Approval",
  "offer.offer.status.CONFIRMED": "Confirmed",

  // Offer table columns
  "offer.offer.table.offerCode": "Offer Code",
  "offer.offer.table.customer": "Customer",
  "offer.offer.table.status": "Status",
  "offer.offer.table.endUserPrice": "End-user Price",
  "offer.offer.table.updatedAt": "Updated",

  // Offer filters
  "offer.offer.filter.all": "All",
  "offer.offer.filter.draft": "Draft",
  "offer.offer.filter.pendingApproval": "Pending Approval",
  "offer.offer.filter.confirmed": "Confirmed",

  // Offer actions
  "offer.actions.create": "New Offer",
  "offer.actions.confirm": "Confirm Offer",
  "offer.actions.edit": "Edit",
  "offer.actions.save": "Save",
  "offer.actions.cancel": "Cancel",
  "offer.actions.delete": "Delete",
  "offer.actions.delete.title": "Delete Offer?",
  "offer.actions.delete.description": "This Offer and its Configuration will be permanently removed.",
  "offer.actions.delete.confirm": "Delete Offer",

  // Offer detail drawer
  "offer.detail.title": "Offer details",
  "offer.detail.section.customer": "Customer",
  "offer.detail.section.pricing": "Pricing",
  "offer.detail.section.lineItems": "Line Items",
  "offer.detail.section.validation": "Validation",

  // Customer Header fields
  "offer.customerHeader.companyName": "Company Name",
  "offer.customerHeader.address": "Address",
  "offer.customerHeader.city": "City",
  "offer.customerHeader.contactName": "Contact Name",
  "offer.customerHeader.phone": "Phone",
  "offer.customerHeader.email": "Email",
  "offer.customerHeader.installationDate": "Installation Date",
  "offer.customerHeader.marketType": "Market Type",
  "offer.customerHeader.notes": "Notes",

  // Market Types (spec-aligned)
  "offer.marketType.values.STAMPISTA": "Stampista (Mold & Die)",
  "offer.marketType.values.PRODUZIONE_SERIE": "Produzione Serie (Small-Batch Production)",
  "offer.marketType.values.LAMIERA": "Lamiera (Sheet Metal)",
  "offer.marketType.values.OTHER": "Other",

  // Pricing fields
  "offer.pricing.discountPct": "Discount (%)",
  "offer.pricing.endUserPrice": "End-user Price",
  "offer.pricing.maintenanceAmount": "Maintenance",
  "offer.pricing.maintenanceMonths": "months",
  "offer.pricing.listPrice": "List Price",

  // Line Item fields
  "offer.lineItem.moduleCode": "Code",
  "offer.lineItem.moduleName": "Module",
  "offer.lineItem.quantity": "Qty",
  "offer.lineItem.listPrice": "List Price",
  "offer.lineItem.lineTotal": "Line Total",
  "offer.lineItem.empty": "No Line Items yet. Activate at least one Module to continue.",

  // Validation
  "offer.validation.noViolations": "No rule violations",
  "offer.validation.violationsCount": "{{count}} violation(s) found",

  // Form messages
  "offer.form.required": "Required",
  "offer.form.invalidEmail": "Enter a valid email address",
  "offer.form.invalidDate": "Enter a valid date",
  "offer.form.discountRange": "Discount must be between 0 and 100",

  // Toasts
  "offer.toast.updateSuccess": "Offer updated",
  "offer.toast.updateError": "Could not save changes. Please try again.",
  "offer.toast.deleteSuccess": "Offer deleted",
}

export default en
