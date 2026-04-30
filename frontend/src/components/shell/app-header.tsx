"use client"

import Image from "next/image"

import { t } from "@/lib/i18n"
import { SidebarTrigger, useSidebar } from "@/components/ui/sidebar"
import { Separator } from "@/components/ui/separator"

export function AppHeader() {
  const { state } = useSidebar()
  const isCollapsed = state === "collapsed"

  return (
    <header className="flex h-14 shrink-0 items-center gap-4 border-b bg-background px-4">
      <SidebarTrigger className="-ml-1" />
      <Separator orientation="vertical" className="h-6" />
      {isCollapsed && (
        <Image
          src="/images/vero-project-logo.webp"
          alt="Vero Project"
          width={100}
          height={34}
          className="h-7 w-auto"
        />
      )}
      <h1 className="text-sm font-medium text-foreground">
        {t("app.name")}
      </h1>
    </header>
  )
}
