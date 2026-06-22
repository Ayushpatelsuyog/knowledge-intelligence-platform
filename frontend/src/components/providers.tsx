/*
  FILE: frontend/src/components/providers.tsx
  PURPOSE: Root application providers wrapper. Sets up React Query (TanStack Query) client and prepares for Zustand store hydration.

  PRD SECTION: 12.1 Project Structure, 12.3 State Management

  WHAT TO BUILD:
    - Initialize a QueryClient with sensible defaults (staleTime 60s, no refetch on window focus).
    - Wrap children in QueryClientProvider.
    - Provide a mount-safe hydration layer for future Zustand persistence (persist client state like auth, tenant, UI preferences).
    - Ensure this component is used in app/layout.tsx to wrap the entire application.

  KEY REQUIREMENTS:
    - Must be a client component ("use client").
    - QueryClient must be memoized (useState initializer) to avoid recreating on each render.
    - Zustand provider/hydration must be added here when the store is set up.
    - Must not cause hydration mismatches between SSR and client.

  TYPES / INTERFACES:
    - Props: { children: React.ReactNode }

  DEPENDENCIES:
    - @tanstack/react-query
    - react (useState)
    - zustand (future)

  ACCEPTANCE CRITERIA:
    [ ] QueryClient is stable across renders.
    [ ] Children render without hydration errors.
    [ ] Zustand provider placeholder is present with TODO for persistence.
    [ ] Default query options match PRD performance expectations.

  TODO: Replace all stub code below with full working implementation.
*/

"use client";

import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
import { useState } from "react";
import { Toaster } from "@/components/ui/toaster";

export function Providers({ children }: { children: React.ReactNode }) {
  const [queryClient] = useState(
    () =>
      new QueryClient({
        defaultOptions: {
          queries: {
            staleTime: 60 * 1000,
            refetchOnWindowFocus: false,
          },
        },
      })
  );

  return (
    <QueryClientProvider client={queryClient}>
      {children}
      <Toaster />
    </QueryClientProvider>
  );
}
