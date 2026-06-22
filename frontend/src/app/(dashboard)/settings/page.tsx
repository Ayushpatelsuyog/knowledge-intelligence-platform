"use client";

import { useState, useEffect } from "react";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { api, getAuthState } from "@/lib/api";
import type { Tenant } from "@/types";

export default function SettingsPage() {
  const [tenant, setTenant] = useState<Tenant | null>(null);
  const [tenantName, setTenantName] = useState("");
  const [timezone, setTimezone] = useState("UTC");
  const [threshold, setThreshold] = useState("0.8");

  useEffect(() => {
    api.get<Tenant[]>("/tenants").then((res) => {
      const t = res.data[0];
      if (t) {
        setTenant(t);
        setTenantName(t.name);
        setTimezone(t.settings.timezone);
        setThreshold(String(t.settings.extractionConfidenceThreshold));
      }
    });
  }, []);

  const handleSave = async (e: React.FormEvent) => {
    e.preventDefault();
    console.log("Saving settings:", { tenantName, timezone, threshold });
  };

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-3xl font-bold tracking-tight">Settings</h1>
        <p className="text-muted-foreground">Manage tenant-wide configuration for {tenant?.name || "your organization"}.</p>
      </div>

      <Tabs defaultValue="general" className="w-full">
        <TabsList>
          <TabsTrigger value="general">General</TabsTrigger>
          <TabsTrigger value="extraction">Extraction</TabsTrigger>
          <TabsTrigger value="security">Security</TabsTrigger>
          <TabsTrigger value="integrations">Integrations</TabsTrigger>
        </TabsList>
        <TabsContent value="general">
          <Card>
            <CardHeader>
              <CardTitle>General Settings</CardTitle>
              <CardDescription>Update your organization details.</CardDescription>
            </CardHeader>
            <CardContent>
              <form onSubmit={handleSave} className="space-y-4 max-w-md">
                <div className="space-y-2">
                  <Label htmlFor="tenant-name">Organization Name</Label>
                  <Input id="tenant-name" value={tenantName} onChange={(e) => setTenantName(e.target.value)} />
                </div>
                <div className="space-y-2">
                  <Label htmlFor="timezone">Default Timezone</Label>
                  <Input id="timezone" value={timezone} onChange={(e) => setTimezone(e.target.value)} />
                </div>
                <Button type="submit">Save Changes</Button>
              </form>
            </CardContent>
          </Card>
        </TabsContent>
        <TabsContent value="extraction">
          <Card>
            <CardHeader>
              <CardTitle>Extraction Settings</CardTitle>
              <CardDescription>Configure extraction behavior and thresholds.</CardDescription>
            </CardHeader>
            <CardContent>
              <form onSubmit={handleSave} className="space-y-4 max-w-md">
                <div className="space-y-2">
                  <Label htmlFor="threshold">Confidence Threshold</Label>
                  <Input id="threshold" type="number" step="0.01" min="0" max="1" value={threshold} onChange={(e) => setThreshold(e.target.value)} />
                </div>
                <Button type="submit">Save Changes</Button>
              </form>
            </CardContent>
          </Card>
        </TabsContent>
        <TabsContent value="security">
          <Card>
            <CardHeader><CardTitle>Security</CardTitle><CardDescription>Authentication and access control settings.</CardDescription></CardHeader>
            <CardContent><p className="text-muted-foreground">Security settings will be available here.</p></CardContent>
          </Card>
        </TabsContent>
        <TabsContent value="integrations">
          <Card>
            <CardHeader><CardTitle>Integrations</CardTitle><CardDescription>Third-party service integrations.</CardDescription></CardHeader>
            <CardContent><p className="text-muted-foreground">Integration settings will be available here.</p></CardContent>
          </Card>
        </TabsContent>
      </Tabs>
    </div>
  );
}
