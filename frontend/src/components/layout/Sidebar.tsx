/*
  FILE: frontend/src/components/layout/Sidebar.tsx
  PURPOSE: Primary navigation sidebar for the dashboard layout. Displays platform branding, tenant switcher, and role-filtered navigation links.

  PRD SECTION: 12.1 Project Structure, 12.2 Key Pages & Components, 5.2 User Roles & Permissions

  WHAT TO BUILD:
    - Render a fixed-width sidebar with platform logo/branding.
    - Embed TenantSwitcher component for multi-tenant context switching.
    - Render navigation items as links with active state highlighting based on current pathname.
    - Filter nav items based on authenticated user's role/permissions (super_admin, tenant_admin, reviewer, user).
    - Use Next.js Link and usePathname for routing.

  KEY REQUIREMENTS:
    - Multi-tenant: Sidebar must be tenant-aware; switching tenant should refresh navigation context.
    - Auth/RBAC: Hide nav items the user does not have permission to access (e.g., Audit Logs for non-admins).
    - Accessibility: Proper aria-current for active links, keyboard navigable.
    - Responsive: Consider collapsible/mobile behavior (out of Phase 1 but structure should support it).

  TYPES / INTERFACES:
    - NavItem: { label: string; href: string; icon: LucideIcon; requiredRole?: UserRole[] }
    - Uses useAuth hook for user role.

  DEPENDENCIES:
    - next/link, next/navigation (usePathname)
    - @/lib/utils (cn)
    - @/hooks/useAuth
    - lucide-react icons
    - TenantSwitcher

  ACCEPTANCE CRITERIA:
    [ ] Active route is visually highlighted.
    [ ] TenantSwitcher is rendered and functional.
    [ ] Nav items are filtered by user role.
    [ ] Keyboard navigation works for all links.
    [ ] Does not break on missing auth state (shows skeleton or redirects).

  TODO: Replace all stub code below with full working implementation.
*/

"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { cn } from "@/lib/utils";
import { TenantSwitcher } from "./TenantSwitcher";
import {
  LayoutDashboard,
  FolderOpen,
  BookOpen,
  FileText,
  TableProperties,
  Gavel,
  ArrowLeftRight,
  FileOutput,
  Briefcase,
  Users,
  ClipboardList,
  Settings,
} from "lucide-react";

const navItems = [
  { label: "Dashboard", href: "/", icon: LayoutDashboard },
  { label: "Projects", href: "/projects", icon: FolderOpen },
  { label: "Knowledge Bases", href: "/knowledge-bases", icon: BookOpen },
  { label: "Documents", href: "/documents", icon: FileText },
  { label: "Schemas", href: "/schemas", icon: TableProperties },
  { label: "Rules", href: "/rules", icon: Gavel },
  { label: "Mappings", href: "/mappings", icon: ArrowLeftRight },
  { label: "Output Templates", href: "/output-templates", icon: FileOutput },
  { label: "Jobs", href: "/jobs", icon: Briefcase },
  { label: "Users", href: "/users", icon: Users },
  { label: "Audit Logs", href: "/audit-logs", icon: ClipboardList },
  { label: "Settings", href: "/settings", icon: Settings },
];

// TODO: Filter nav items based on user role
export function Sidebar() {
  const pathname = usePathname();

  return (
    <aside className="flex flex-col w-64 border-r bg-muted/40">
      <div className="p-4 border-b">
        <Link href="/" className="flex items-center gap-2 font-bold text-lg">
          Platform
        </Link>
      </div>
      <div className="p-4">
        <TenantSwitcher />
      </div>
      <nav className="flex-1 overflow-y-auto px-3 py-2 space-y-1">
        {navItems.map((item) => {
          const isActive = pathname === item.href || pathname.startsWith(`${item.href}/`);
          return (
            <Link
              key={item.href}
              href={item.href}
              className={cn(
                "flex items-center gap-3 rounded-md px-3 py-2 text-sm font-medium transition-colors",
                isActive
                  ? "bg-primary text-primary-foreground"
                  : "text-muted-foreground hover:bg-muted hover:text-foreground"
              )}
            >
              <item.icon className="h-4 w-4" />
              {item.label}
            </Link>
          );
        })}
      </nav>
    </aside>
  );
}
