/*
  ============================================================
  FILE: frontend/src/app/layout.tsx
  PURPOSE: Root layout for the AKIP (AI Knowledge Intelligence Platform) Next.js 14 app.
           Wraps the entire application with global providers, fonts, metadata, and theme support.
  PRD SECTION: 12.1 (Project Structure), 12.3 (State Management), 13.1 (Auth)

  WHAT TO BUILD:
  - Root HTML layout with lang="en" and suppressHydrationWarning for Next-themes.
  - Apply Inter font globally.
  - Export metadata object with platform title and description.
  - Wrap children in the Providers component (theme, React Query, Zustand store hydration).
  - Ensure dark mode class strategy works with globals.css CSS variables.

  KEY REQUIREMENTS:
  - Must be a Server Component (no "use client").
  - Metadata must reflect "Platform - Automated Knowledge Intelligence Platform".
  - Providers component handles auth context, React Query, and theme switching.
  - Responsive by default via Tailwind.

  TYPES / INTERFACES:
  - children: React.ReactNode
  - Metadata from "next"

  DEPENDENCIES (already in file):
  - next/font/google (Inter)
  - next (Metadata)
  - @/components/providers (Providers)
  - ./globals.css

  ACCEPTANCE CRITERIA:
  [ ] Layout renders <html> and <body> with correct lang and font class.
  [ ] suppressHydrationWarning is present to avoid theme mismatch warnings.
  [ ] Metadata title and description are set correctly.
  [ ] Providers wraps all children without extra DOM nodes.
  [ ] Dark mode toggle works across all pages when implemented.

  TODO: Replace all stub code below with full working implementation.
  ============================================================
*/

import type { Metadata } from "next";
import { Inter } from "next/font/google";
import "./globals.css";
import { Providers } from "@/components/providers";

const inter = Inter({ subsets: ["latin"] });

export const metadata: Metadata = {
  title: "Platform - Automated Knowledge Intelligence Platform",
  description:
    "Enterprise-grade extraction, structuring, and integration platform for unstructured documents.",
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en" suppressHydrationWarning>
      <body className={inter.className}>
        <Providers>{children}</Providers>
      </body>
    </html>
  );
}
