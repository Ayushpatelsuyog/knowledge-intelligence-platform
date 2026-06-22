"use client";

import { useState } from "react";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select";
import { Card } from "@/components/ui/card";
import { Switch } from "@/components/ui/switch";
import { api } from "@/lib/api";
import type { OutputTemplate, OutputFormat } from "@/types";

interface OutputTemplateBuilderProps {
  initialData?: OutputTemplate | null;
  onSave: () => void;
}

const formats: OutputFormat[] = ["json", "csv", "xlsx", "xml", "pdf", "api"];

export function OutputTemplateBuilder({ initialData, onSave }: OutputTemplateBuilderProps) {
  const [name, setName] = useState(initialData?.name || "");
  const [description, setDescription] = useState(initialData?.description || "");
  const [format, setFormat] = useState<OutputFormat>(initialData?.format || "json");
  const [config, setConfig] = useState<Record<string, unknown>>(initialData?.configuration || {});
  const [saving, setSaving] = useState(false);

  const updateConfig = (key: string, val: unknown) => {
    setConfig((prev) => ({ ...prev, [key]: val }));
  };

  const handleSave = async () => {
    setSaving(true);
    try {
      const body = { name, description, format, configuration: config };
      if (initialData?.id) {
        await api.put(`/output-templates/${initialData.id}`, body);
      } else {
        await api.post("/output-templates", body);
      }
      onSave();
    } finally {
      setSaving(false);
    }
  };

  const renderConfig = () => {
    switch (format) {
      case "json":
        return (
          <div className="space-y-3">
            <div className="flex items-center gap-2">
              <Switch id="cfg-pp" checked={!!config.prettyPrint} onCheckedChange={(v) => updateConfig("prettyPrint", v)} />
              <Label htmlFor="cfg-pp">Pretty Print</Label>
            </div>
            <div className="flex items-center gap-2">
              <Switch id="cfg-ev" checked={!!config.includeEvidence} onCheckedChange={(v) => updateConfig("includeEvidence", v)} />
              <Label htmlFor="cfg-ev">Include Evidence</Label>
            </div>
            <div className="space-y-1">
              <Label>Nesting separator</Label>
              <Input value={(config.separator as string) || "."} onChange={(e) => updateConfig("separator", e.target.value)} />
            </div>
          </div>
        );
      case "csv":
      case "xlsx":
        return (
          <div className="space-y-3">
            <div className="space-y-1">
              <Label>Sheet Name</Label>
              <Input value={(config.sheetName as string) || "Sheet1"} onChange={(e) => updateConfig("sheetName", e.target.value)} />
            </div>
            <div className="flex items-center gap-2">
              <Switch id="cfg-hdr" checked={!!config.includeHeader} onCheckedChange={(v) => updateConfig("includeHeader", v)} />
              <Label htmlFor="cfg-hdr">Include Header Row</Label>
            </div>
            <div className="space-y-1">
              <Label>Delimiter (CSV only)</Label>
              <Input value={(config.delimiter as string) || ","} onChange={(e) => updateConfig("delimiter", e.target.value)} maxLength={1} />
            </div>
          </div>
        );
      case "xml":
        return (
          <div className="space-y-3">
            <div className="space-y-1">
              <Label>Root Element Name</Label>
              <Input value={(config.rootElement as string) || "root"} onChange={(e) => updateConfig("rootElement", e.target.value)} />
            </div>
            <div className="space-y-1">
              <Label>Row Element Name</Label>
              <Input value={(config.rowElement as string) || "row"} onChange={(e) => updateConfig("rowElement", e.target.value)} />
            </div>
          </div>
        );
      case "pdf":
        return (
          <div className="space-y-3">
            <p className="text-sm text-muted-foreground">Upload a PDF template with placeholders.</p>
            <Input type="file" accept=".pdf" />
            <div className="space-y-1">
              <Label>Field Placeholder Pattern</Label>
              <Input value={(config.placeholderPattern as string) || "{{field}}"} onChange={(e) => updateConfig("placeholderPattern", e.target.value)} />
            </div>
          </div>
        );
      case "api":
        return (
          <div className="space-y-3">
            <div className="space-y-1">
              <Label>Endpoint URL</Label>
              <Input value={(config.endpointUrl as string) || ""} onChange={(e) => updateConfig("endpointUrl", e.target.value)} placeholder="https://api.example.com/webhook" />
            </div>
            <div className="space-y-1">
              <Label>HTTP Method</Label>
              <Select value={(config.method as string) || "POST"} onValueChange={(v) => updateConfig("method", v)}>
                <SelectTrigger><SelectValue /></SelectTrigger>
                <SelectContent>
                  {["POST", "PUT", "PATCH"].map((m) => (
                    <SelectItem key={m} value={m}>{m}</SelectItem>
                  ))}
                </SelectContent>
              </Select>
            </div>
          </div>
        );
      default:
        return <p className="text-sm text-muted-foreground">Select a format to configure.</p>;
    }
  };

  return (
    <div className="space-y-4">
      <div className="grid grid-cols-2 gap-4">
        <div className="space-y-2">
          <Label>Name</Label>
          <Input value={name} onChange={(e) => setName(e.target.value)} placeholder="e.g., Standard JSON Output" />
        </div>
        <div className="space-y-2">
          <Label>Output Format</Label>
          <Select value={format} onValueChange={(v) => setFormat(v as OutputFormat)}>
            <SelectTrigger><SelectValue /></SelectTrigger>
            <SelectContent>
              {formats.map((f) => (
                <SelectItem key={f} value={f}>{f.toUpperCase()}</SelectItem>
              ))}
            </SelectContent>
          </Select>
        </div>
        <div className="space-y-2 col-span-2">
          <Label>Description</Label>
          <Input value={description} onChange={(e) => setDescription(e.target.value)} placeholder="Optional" />
        </div>
      </div>

      <Card className="p-4 space-y-3">
        <h4 className="text-sm font-medium">{format.toUpperCase()} Configuration</h4>
        {renderConfig()}
      </Card>

      <Button onClick={handleSave} disabled={saving}>{saving ? "Saving..." : "Save Template"}</Button>
    </div>
  );
}
