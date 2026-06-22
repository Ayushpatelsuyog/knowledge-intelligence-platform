/*
  ============================================================
  FILE: frontend/src/app/(auth)/layout.tsx
  PURPOSE: Authentication route group layout for AKIP.
           Provides a centered, clean layout for login, reset-password, and future auth pages.
  PRD SECTION: 12.1 (Project Structure), 12.2 (Key Pages & Components), 13.1 (Authentication)

  WHAT TO BUILD:
  - A minimal layout wrapper for all auth pages (login, reset-password).
  - Full viewport height container with subtle background (bg-muted/40).
  - Centered content area with max-width constraint (max-w-md) for forms.
  - No sidebar, no header, no auth guard — these routes are public.

  KEY REQUIREMENTS:
  - Must NOT import RequireAuth or any protected layout components.
  - Must be responsive: padding on mobile, centered on desktop.
  - Must not interfere with next-themes or global CSS variables.
  - Children are rendered directly inside the constrained width container.

  TYPES / INTERFACES:
  - children: React.ReactNode

  DEPENDENCIES (already in file):
  - None beyond React/Next.js builtins and Tailwind classes.

  ACCEPTANCE CRITERIA:
  [ ] Layout renders a full-height flex container centered horizontally and vertically.
  [ ] Content is constrained to max-w-md with p-4 padding.
  [ ] Background uses bg-muted/40 for subtle contrast.
  [ ] Works for login and reset-password pages without layout shifts.
  [ ] No auth redirects or guards inside this layout.

  TODO: Replace all stub code below with full working implementation.
  ============================================================
*/

export default function AuthLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <div className="flex min-h-screen items-center justify-center bg-muted/40 p-4">
      <div className="w-full max-w-md">
        {children}
      </div>
    </div>
  );
}
