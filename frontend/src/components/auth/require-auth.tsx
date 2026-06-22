/*
  FILE: frontend/src/components/auth/require-auth.tsx
  PURPOSE: Route guard component that ensures only authenticated users can access protected pages. Redirects unauthenticated users to /login.

  PRD SECTION: 12.1 Project Structure, 13.1 Authentication, 13.2 Authorization

  WHAT TO BUILD:
    - Use useAuth hook to determine authentication status.
    - While auth state is loading, render a full-screen Skeleton loading UI.
    - If unauthenticated (and not loading), redirect to /login via Next.js router.
    - If authenticated, render children.
    - Optional: accept allowedRoles prop to enforce RBAC at layout level.

  KEY REQUIREMENTS:
    - Auth: Must check isAuthenticated and isLoading before deciding to render or redirect.
    - Tenant context: Should implicitly rely on auth state carrying tenant info.
    - Error handling: Redirect must not cause infinite loops on /login itself.
    - SSR-safe: Must only access localStorage/window in useEffect or client-only branches.

  TYPES / INTERFACES:
    - Props: { children: React.ReactNode; allowedRoles?: UserRole[] }
    - UserRole: "superadmin" | "admin" | "editor" | "viewer"

  DEPENDENCIES:
    - react (useEffect)
    - next/navigation (useRouter)
    - @/hooks/useAuth
    - @/components/ui/skeleton

  ACCEPTANCE CRITERIA:
    [ ] Shows loading skeleton while auth state is resolving.
    [ ] Redirects unauthenticated users to /login.
    [ ] Renders children once authenticated.
    [ ] Optionally blocks users without required roles.
    [ ] No hydration mismatch; safe for Next.js App Router.

  TODO: Replace all stub code below with full working implementation.
*/

"use client";

import { useEffect } from "react";
import { useRouter } from "next/navigation";
import { useAuth } from "@/hooks/useAuth";
import { Skeleton } from "@/components/ui/skeleton";

export function RequireAuth({ children }: { children: React.ReactNode }) {
  const router = useRouter();
  const { isAuthenticated, isLoading } = useAuth();

  useEffect(() => {
    if (!isLoading && !isAuthenticated) {
      router.push("/login");
    }
  }, [isLoading, isAuthenticated, router]);

  if (isLoading) {
    return (
      <div className="flex h-screen items-center justify-center">
        <div className="space-y-4 w-64">
          <Skeleton className="h-8 w-full" />
          <Skeleton className="h-8 w-3/4" />
          <Skeleton className="h-8 w-1/2" />
        </div>
      </div>
    );
  }

  if (!isAuthenticated) {
    return null;
  }

  return <>{children}</>;
}
