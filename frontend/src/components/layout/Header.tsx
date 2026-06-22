/*
  FILE: frontend/src/components/layout/Header.tsx
  PURPOSE: Dashboard header showing breadcrumb navigation, user avatar dropdown, and logout action.

  PRD SECTION: 12.1 Project Structure, 12.2 Key Pages & Components, 13.1 Authentication

  WHAT TO BUILD:
    - Display a breadcrumb derived from the current pathname.
    - Render a user avatar dropdown with user name, email, settings link, and logout action.
    - Integrate with useAuth hook for user data and logout.
    - Redirect to login on logout.

  KEY REQUIREMENTS:
    - Auth: Display authenticated user's name and email; fallback to "User" and initials.
    - Tenant context: Header should implicitly reflect current tenant (via sidebar switcher).
    - Accessibility: Dropdown must be keyboard accessible with proper ARIA roles.
    - Error handling: Gracefully handle missing user data.

  TYPES / INTERFACES:
    - User (from @/types): { id, email, name, role, tenantId, avatarUrl?, createdAt, updatedAt }
    - AuthState (from useAuth): { user, isAuthenticated, isLoading, login, logout, setUser }

  DEPENDENCIES:
    - next/link, next/navigation (usePathname)
    - @/hooks/useAuth
    - @/components/ui/avatar, dropdown-menu, button
    - lucide-react (LogOut, User)

  ACCEPTANCE CRITERIA:
    [ ] Breadcrumb accurately reflects current route segment.
    [ ] Avatar shows user initials or image.
    [ ] Logout clears tokens and redirects to /login.
    [ ] Settings link navigates to /settings.
    [ ] Dropdown closes on item selection or Escape key.

  TODO: Replace all stub code below with full working implementation.
*/

"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useAuth } from "@/hooks/useAuth";
import { Avatar, AvatarFallback } from "@/components/ui/avatar";
import {
  DropdownMenu,
  DropdownMenuContent,
  DropdownMenuItem,
  DropdownMenuLabel,
  DropdownMenuSeparator,
  DropdownMenuTrigger,
} from "@/components/ui/dropdown-menu";
import { Button } from "@/components/ui/button";
import { LogOut, User } from "lucide-react";

export function Header() {
  const pathname = usePathname();
  const { logout, user } = useAuth();

  // Simple breadcrumb from pathname
  const segments = pathname.split("/").filter(Boolean);
  const breadcrumb = segments.length === 0 ? "Dashboard" : segments[segments.length - 1];

  return (
    <header className="flex items-center justify-between border-b bg-background px-6 py-3">
      <div className="flex items-center gap-2 text-sm text-muted-foreground">
        <span className="capitalize">{breadcrumb.replace(/-/g, " ")}</span>
      </div>
      <div className="flex items-center gap-4">
        <DropdownMenu>
          <DropdownMenuTrigger asChild>
            <Button variant="ghost" className="relative h-8 w-8 rounded-full">
              <Avatar className="h-8 w-8">
                <AvatarFallback>{user?.name?.charAt(0) ?? "U"}</AvatarFallback>
              </Avatar>
            </Button>
          </DropdownMenuTrigger>
          <DropdownMenuContent className="w-56" align="end" forceMount>
            <DropdownMenuLabel className="font-normal">
              <div className="flex flex-col space-y-1">
                <p className="text-sm font-medium leading-none">{user?.name ?? "User"}</p>
                <p className="text-xs leading-none text-muted-foreground">
                  {user?.email ?? ""}
                </p>
              </div>
            </DropdownMenuLabel>
            <DropdownMenuSeparator />
            <DropdownMenuItem asChild>
              <Link href="/settings">
                <User className="mr-2 h-4 w-4" />
                Settings
              </Link>
            </DropdownMenuItem>
            <DropdownMenuItem onClick={logout}>
              <LogOut className="mr-2 h-4 w-4" />
              Log out
            </DropdownMenuItem>
          </DropdownMenuContent>
        </DropdownMenu>
      </div>
    </header>
  );
}
