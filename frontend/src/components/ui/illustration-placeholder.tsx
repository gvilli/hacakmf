"use client"

import { cn } from "@/lib/utils"

type IllustrationType =
  | "empty-list"
  | "empty-search"
  | "empty-inbox"
  | "error"
  | "success"
  | "loading"

interface IllustrationPlaceholderProps {
  type: IllustrationType
  className?: string
}

/**
 * Decorative illustration placeholder using abstract shapes.
 * In production, replace with actual SVG illustrations.
 */
export function IllustrationPlaceholder({
  type,
  className,
}: IllustrationPlaceholderProps) {
  const getShapes = () => {
    switch (type) {
      case "empty-list":
        return (
          <>
            {/* Stack of document shapes */}
            <rect
              x="20"
              y="30"
              width="60"
              height="50"
              rx="4"
              className="fill-muted stroke-border"
              strokeWidth="1.5"
            />
            <rect
              x="26"
              y="24"
              width="60"
              height="50"
              rx="4"
              className="fill-muted stroke-border"
              strokeWidth="1.5"
            />
            <rect
              x="32"
              y="18"
              width="60"
              height="50"
              rx="4"
              className="fill-background stroke-border"
              strokeWidth="1.5"
            />
            {/* Lines representing text */}
            <rect x="40" y="30" width="36" height="3" rx="1.5" className="fill-muted" />
            <rect x="40" y="38" width="44" height="3" rx="1.5" className="fill-muted" />
            <rect x="40" y="46" width="28" height="3" rx="1.5" className="fill-muted" />
          </>
        )
      case "empty-search":
        return (
          <>
            {/* Magnifying glass */}
            <circle
              cx="45"
              cy="40"
              r="22"
              className="fill-background stroke-border"
              strokeWidth="2"
            />
            <line
              x1="62"
              y1="57"
              x2="80"
              y2="75"
              className="stroke-muted-foreground"
              strokeWidth="4"
              strokeLinecap="round"
            />
            {/* Question mark inside */}
            <text
              x="45"
              y="47"
              textAnchor="middle"
              className="fill-muted-foreground text-2xl font-medium"
            >
              ?
            </text>
          </>
        )
      case "empty-inbox":
        return (
          <>
            {/* Inbox tray shape */}
            <path
              d="M15 50 L15 70 Q15 75 20 75 L80 75 Q85 75 85 70 L85 50 L70 50 L65 60 L35 60 L30 50 Z"
              className="fill-muted stroke-border"
              strokeWidth="1.5"
            />
            {/* Top opening */}
            <path
              d="M20 35 L30 50 L70 50 L80 35"
              className="stroke-border fill-none"
              strokeWidth="1.5"
            />
            {/* Arrow pointing down */}
            <path
              d="M50 15 L50 40 M40 30 L50 40 L60 30"
              className="stroke-muted-foreground"
              strokeWidth="2"
              strokeLinecap="round"
              strokeLinejoin="round"
            />
          </>
        )
      case "error":
        return (
          <>
            {/* Warning triangle */}
            <path
              d="M50 15 L85 75 L15 75 Z"
              className="fill-destructive/10 stroke-destructive"
              strokeWidth="2"
              strokeLinejoin="round"
            />
            {/* Exclamation mark */}
            <line
              x1="50"
              y1="35"
              x2="50"
              y2="52"
              className="stroke-destructive"
              strokeWidth="3"
              strokeLinecap="round"
            />
            <circle cx="50" cy="62" r="2.5" className="fill-destructive" />
          </>
        )
      case "success":
        return (
          <>
            {/* Checkmark circle */}
            <circle
              cx="50"
              cy="45"
              r="30"
              className="fill-emerald-500/10 stroke-emerald-500"
              strokeWidth="2"
            />
            {/* Checkmark */}
            <path
              d="M35 45 L45 55 L65 35"
              className="stroke-emerald-500"
              strokeWidth="3"
              strokeLinecap="round"
              strokeLinejoin="round"
              fill="none"
            />
          </>
        )
      case "loading":
        return (
          <>
            {/* Circular loading indicator */}
            <circle
              cx="50"
              cy="45"
              r="25"
              className="stroke-muted"
              strokeWidth="4"
              fill="none"
            />
            <path
              d="M50 20 A25 25 0 0 1 75 45"
              className="stroke-primary"
              strokeWidth="4"
              strokeLinecap="round"
              fill="none"
            />
          </>
        )
      default:
        return null
    }
  }

  return (
    <svg
      viewBox="0 0 100 90"
      className={cn("size-24 text-muted-foreground", className)}
      aria-hidden="true"
    >
      {getShapes()}
    </svg>
  )
}
