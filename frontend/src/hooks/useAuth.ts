"use client";

import { useCallback, useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import { api, setAuthTokens, clearAuthTokens, getAuthState } from "@/lib/api";
import type { LoginCredentials, User } from "@/types";

export function useAuth() {
  const router = useRouter();
  const [user, setUser] = useState<User | null>(getAuthState().user as User | null);
  const [isAuthenticated, setIsAuthenticated] = useState(getAuthState().isAuthenticated);
  const [isLoading, setIsLoading] = useState(false);

  useEffect(() => {
    const state = getAuthState();
    setUser(state.user as User | null);
    setIsAuthenticated(state.isAuthenticated);
  }, []);

  const login = useCallback(async (credentials: LoginCredentials) => {
    setIsLoading(true);
    try {
      await api.post("/auth/login", credentials);
      const me = await api.get<User>("/auth/me");
      setUser(me.data);
      setIsAuthenticated(true);
      router.push("/");
    } catch {
      throw new Error("Invalid email or password.");
    } finally {
      setIsLoading(false);
    }
  }, [router]);

  const logout = useCallback(async () => {
    try {
      await api.post("/auth/logout");
    } catch { }
    clearAuthTokens();
    setUser(null);
    setIsAuthenticated(false);
    router.push("/login");
  }, [router]);

  const setUserState = useCallback((u: User | null) => {
    setUser(u);
    setIsAuthenticated(!!u);
  }, []);

  return { user, isAuthenticated, isLoading, login, logout, setUser: setUserState };
}
