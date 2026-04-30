"use client"

import Image from "next/image"
import Link from "next/link"
import { usePathname } from "next/navigation"
import {
  FileText,
  FilePlus,
  Package,
  ShoppingCart,
  Layers,
  Box,
  GitBranch,
  Settings,
} from "lucide-react"

import { t } from "@/lib/i18n"
import {
  Sidebar,
  SidebarContent,
  SidebarGroup,
  SidebarGroupContent,
  SidebarHeader,
  SidebarMenu,
  SidebarMenuButton,
  SidebarMenuItem,
  SidebarSeparator,
} from "@/components/ui/sidebar"

const mainNavItems = [
  {
    labelKey: "nav.offers",
    href: "/offers",
    icon: FileText,
  },
  {
    labelKey: "nav.newOffer",
    href: "/offers/new",
    icon: FilePlus,
  },
  {
    labelKey: "nav.orders",
    href: "/orders",
    icon: ShoppingCart,
  },
]

const catalogueNavItems = [
  {
    labelKey: "nav.catalogue",
    href: "/catalogue",
    icon: Package,
  },
  {
    labelKey: "nav.productFamilies",
    href: "/catalogue/product-families",
    icon: Layers,
  },
  {
    labelKey: "nav.modules",
    href: "/catalogue/modules",
    icon: Box,
  },
  {
    labelKey: "nav.dependencyRules",
    href: "/catalogue/dependency-rules",
    icon: GitBranch,
  },
]

const settingsNavItems = [
  {
    labelKey: "nav.settings",
    href: "/settings",
    icon: Settings,
  },
]

export function AppSidebar() {
  const pathname = usePathname()

  return (
    <Sidebar>
      <SidebarHeader className="px-4 py-4">
        <Link href="/offers" className="flex items-center gap-2">
          <Image
            src="/images/vero-project-logo.webp"
            alt="Vero Project"
            width={140}
            height={48}
            className="h-10 w-auto"
            priority
          />
        </Link>
      </SidebarHeader>
      <SidebarSeparator />
      <SidebarContent>
        <SidebarGroup>
          <SidebarGroupContent>
            <SidebarMenu>
              {mainNavItems.map((item) => (
                <SidebarMenuItem key={item.href}>
                  <SidebarMenuButton
                    asChild
                    isActive={pathname === item.href}
                    tooltip={t(item.labelKey)}
                  >
                    <Link href={item.href}>
                      <item.icon className="size-4" />
                      <span>{t(item.labelKey)}</span>
                    </Link>
                  </SidebarMenuButton>
                </SidebarMenuItem>
              ))}
            </SidebarMenu>
          </SidebarGroupContent>
        </SidebarGroup>
        <SidebarSeparator />
        <SidebarGroup>
          <SidebarGroupContent>
            <SidebarMenu>
              {catalogueNavItems.map((item) => (
                <SidebarMenuItem key={item.href}>
                  <SidebarMenuButton
                    asChild
                    isActive={pathname === item.href}
                    tooltip={t(item.labelKey)}
                  >
                    <Link href={item.href}>
                      <item.icon className="size-4" />
                      <span>{t(item.labelKey)}</span>
                    </Link>
                  </SidebarMenuButton>
                </SidebarMenuItem>
              ))}
            </SidebarMenu>
          </SidebarGroupContent>
        </SidebarGroup>
        <SidebarSeparator />
        <SidebarGroup>
          <SidebarGroupContent>
            <SidebarMenu>
              {settingsNavItems.map((item) => (
                <SidebarMenuItem key={item.href}>
                  <SidebarMenuButton
                    asChild
                    isActive={pathname === item.href}
                    tooltip={t(item.labelKey)}
                  >
                    <Link href={item.href}>
                      <item.icon className="size-4" />
                      <span>{t(item.labelKey)}</span>
                    </Link>
                  </SidebarMenuButton>
                </SidebarMenuItem>
              ))}
            </SidebarMenu>
          </SidebarGroupContent>
        </SidebarGroup>
      </SidebarContent>
    </Sidebar>
  )
}
