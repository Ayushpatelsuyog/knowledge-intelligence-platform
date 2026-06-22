"use client";

import { useState, useCallback, useEffect } from "react";
import { api } from "@/lib/api";
import type { Tenant } from "@/types";

export function useTenant() {
  const [currentTenant, setCurrentTenant] = useState<Tenant | null>(null);
  const [tenants, setTenants] = useState<Tenant[]>([]);
  const [isLoading, setIsLoading] = useState(false);

  const fetchTenants = useCallback(async () => {
    setIsLoading(true);
    try {
      const response = await api.get<Tenant[]>("/tenants");
      setTenants(response.data);
      const storedId = typeof window !== "undefined" ? localStorage.getItem("tenant_id") : null;
      if (storedId) {
        const selected = response.data.find((t) => t.id === storedId) || null;
        setCurrentTenant(selected);
      } else if (response.data.length > 0) {
        setCurrentTenant(response.data[0]);
      }
    } catch (error) {
      console.error("Failed to fetch tenants:", error);
    } finally {
      setIsLoading(false);
    }
  }, []);

  const switchTenant = useCallback((tenantId: string) => {
    if (typeof window !== "undefined") localStorage.setItem("tenant_id", tenantId);
    const selected = tenants.find((t) => t.id === tenantId) || null;
    setCurrentTenant(selected);
  }, [tenants]);

  useEffect(() => { fetchTenants(); }, [fetchTenants]);

  return { currentTenant, tenants, isLoading, switchTenant, fetchTenants };
}
