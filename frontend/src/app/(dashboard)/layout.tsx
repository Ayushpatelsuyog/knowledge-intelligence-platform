/*
  ============================================================
  FILE: frontend/src/app/(dashboard)/layout.tsx
  PURPOSE: Protected dashboard route group layout for AKIP.
           Wraps all dashboard pages with authentication guard, sidebar navigation,
           top header, and responsive main content area.
  PRD SECTION: 12.1 (Project Structure), 12.2 (Key Pages & Components), 13.1 (Authentication), 13.2 (Authorization)

  WHAT TO BUILD:
  - RequireAuth wrapper that checks JWT token validity and redirects unauthenticated users to /login.
  - Fixed-height layout with Sidebar on the left, Header on top, and scrollable main content.
  - Sidebar contains navigation links to all dashboard modules (Projects, KBs, Documents, Schemas, Rules, Mappings, Output Templates, Jobs, Users, Audit Logs, Settings).
  - Header shows tenant switcher, user profile/avatar, logout action, and breadcrumb or page title.
  - Main content area is p-6, overflow-y-auto, and flex-1.

  KEY REQUIREMENTS:
  - Must be a Client Component ("use client") because it uses auth hooks and interactive layout components.
  - RequireAuth must redirect to /login if no valid token exists.
  - Sidebar and Header must be imported from @/components/layout/*.
  - Layout must be responsive: on mobile, sidebar could collapse to a hamburger menu (handled inside Sidebar component).
  - Tenant isolation is enforced server-side; client just displays current tenant from auth context.

  TYPES / INTERFACES:
  - children: React.ReactNode
  - RequireAuth props: { children: React.ReactNode }

  DEPENDENCIES (already in file):
  - @/components/auth/require-auth
  - @/components/layout/Sidebar
  - @/components/layout/Header

  ACCEPTANCE CRITERIA:
  [ ] Unauthenticated users are redirected to /login immediately.
  [ ] Sidebar is always visible on desktop and toggleable on mobile.
  [ ] Header renders above main content, fixed in position.
  [ ] Main content scrolls independently without affecting sidebar or header.
  [ ] Layout works for all nested dashboard routes (projects, jobs, settings, etc.).
  [ ] No horizontal scrollbars appear on standard desktop widths.

  TODO: Replace all stub code below with full working implementation.
  ============================================================
*/

"use client";

import { RequireAuth } from "@/components/auth/require-auth";
import { Sidebar } from "@/components/layout/Sidebar";
import { Header } from "@/components/layout/Header";

export default function DashboardLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <RequireAuth>
      <div className="flex h-screen overflow-hidden bg-background">
        <Sidebar />
        <div className="flex flex-col flex-1 overflow-hidden">
          <Header />
          <main className="flex-1 overflow-y-auto p-6">
            {children}
          </main>
        </div>
      </div>
    </RequireAuth>
  );
}
