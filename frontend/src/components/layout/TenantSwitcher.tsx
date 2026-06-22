/*
  FILE: frontend/src/components/layout/TenantSwitcher.tsx
  PURPOSE: Dropdown select for switching between a user's assigned tenants. Drives multi-tenant context for all API calls and data views.

  PRD SECTION: 12.1 Project Structure, 5.1 Tenant Isolation Model, 5.2 User Roles & Permissions

  WHAT TO BUILD:
    - Fetch the list of tenants the current user belongs to (via useTenant hook).
    - Render a Select dropdown with the current tenant pre-selected.
    - On change, update localStorage tenant_id and invalidate/refetch tenant-specific queries.
    - Show loading state while tenants are being fetched.

  KEY REQUIREMENTS:
    - Multi-tenant: Must set X-Tenant-ID header context for all subsequent API calls.
    - Auth: Only available after login; must gracefully handle no tenants.
    - Tenant isolation: Switching tenant must clear or invalidate cached data from previous tenant.
    - Error handling: Handle fetch failures with toast/error state.

  TYPES / INTERFACES:
    - Tenant (from @/types): { id, name, slug, logoUrl?, settings, createdAt, updatedAt }
    - useTenant return: { currentTenant, tenants, isLoading, switchTenant, fetchTenants }

  DEPENDENCIES:
    - @/hooks/useTenant
    - @/components/ui/select, select-content, select-item, select-trigger, select-value

  ACCEPTANCE CRITERIA:
    [ ] Displays current tenant name or placeholder.
    [ ] Switching tenant updates localStorage and current context.
    [ ] Loading state disables the select.
    [ ] Empty tenant list shows fallback message.
    [ ] Integrates with React Query invalidation on switch.

  TODO: Replace all stub code below with full working implementation.
*/

"use client";

import { useTenant } from "@/hooks/useTenant";
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from "@/components/ui/select";

export function TenantSwitcher() {
  const { currentTenant, tenants, switchTenant, isLoading } = useTenant();

  return (
    <Select
      value={currentTenant?.id ?? ""}
      onValueChange={switchTenant}
      disabled={isLoading}
    >
      <SelectTrigger className="w-full">
        <SelectValue placeholder="Select tenant" />
      </SelectTrigger>
      <SelectContent>
        {tenants.map((tenant) => (
          <SelectItem key={tenant.id} value={tenant.id}>
            {tenant.name}
          </SelectItem>
        ))}
      </SelectContent>
    </Select>
  );
}
