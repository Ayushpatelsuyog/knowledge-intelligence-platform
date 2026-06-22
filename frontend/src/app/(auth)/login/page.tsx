/*
  ============================================================
  FILE: frontend/src/app/(auth)/login/page.tsx
  PURPOSE: Login page for AKIP. Authenticates users via email/password,
           stores JWT access token, and redirects to the dashboard.
  PRD SECTION: 12.1 (Project Structure), 12.2 (Key Pages & Components), 13.1 (Authentication), 8.1 (API Design)

  WHAT TO BUILD:
  - Client-side login form with email and password inputs.
  - Form validation: required fields, basic email format check.
  - Integration with useAuth hook (login method).
  - Loading state on submit button.
  - Error display for invalid credentials or network failures.
  - Card-based UI using ShadCN Card, Input, Label, Button components.
  - Responsive layout (inherits AuthLayout centering).

  KEY REQUIREMENTS:
  - Must be a Client Component ("use client") because it uses local state and auth hooks.
  - Password field must be type="password".
  - On successful login, redirect to / (dashboard) via useAuth router logic.
  - Display generic error message on failure (do not leak whether email exists).
  - JWT access token must be stored by the auth hook (localStorage or secure context).

  TYPES / INTERFACES:
  - LoginCredentials: { email: string; password: string }
  - useAuth hook returns { login: (credentials) => Promise<void> }

  DEPENDENCIES (already in file):
  - react (useState)
  - @/hooks/useAuth
  - @/components/ui/input
  - @/components/ui/label
  - @/components/ui/button
  - @/components/ui/card (Card, CardContent, CardDescription, CardHeader, CardTitle)

  ACCEPTANCE CRITERIA:
  [ ] Form has email and password fields with proper labels and placeholders.
  [ ] Submit button shows "Signing in..." during async login and is disabled.
  [ ] Error message renders below form fields on failed login.
  [ ] On success, user is redirected to the dashboard route.
  [ ] No layout shift on error state change.
  [ ] Password is masked.

  TODO: Replace all stub code below with full working implementation.
  ============================================================
*/

"use client";

import { useState } from "react";
import { useAuth } from "@/hooks/useAuth";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";

export default function LoginPage() {
  const { login } = useAuth();
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const [isSubmitting, setIsSubmitting] = useState(false);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError("");
    setIsSubmitting(true);
    try {
      await login({ email, password });
    } catch (err) {
      setError("Invalid email or password.");
    } finally {
      setIsSubmitting(false);
    }
  };

  return (
    <Card>
      <CardHeader>
        <CardTitle>Sign in to Platform</CardTitle>
        <CardDescription>
          Enter your credentials to access your account.
        </CardDescription>
      </CardHeader>
      <CardContent>
        <form onSubmit={handleSubmit} className="space-y-4">
          <div className="space-y-2">
            <Label htmlFor="email">Email</Label>
            <Input
              id="email"
              type="email"
              placeholder="you@example.com"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              required
            />
          </div>
          <div className="space-y-2">
            <Label htmlFor="password">Password</Label>
            <Input
              id="password"
              type="password"
              placeholder="********"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              required
            />
          </div>
          {error && <p className="text-sm text-destructive">{error}</p>}
          <Button type="submit" className="w-full" disabled={isSubmitting}>
            {isSubmitting ? "Signing in..." : "Sign in"}
          </Button>
        </form>
      </CardContent>
    </Card>
  );
}
