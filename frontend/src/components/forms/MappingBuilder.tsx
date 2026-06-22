"use client";

import { useState } from "react";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select";
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from "@/components/ui/table";
import { api } from "@/lib/api";
import type { Mapping, FieldMapping } from "@/types";
import { Trash2, Upload } from "lucide-react";

interface MappingBuilderProps {
  initialData?: Mapping | null;
  onSave: () => void;
}

export function MappingBuilder({ initialData, onSave }: MappingBuilderProps) {
  const [name, setName] = useState(initialData?.name || "");
  const [description, setDescription] = useState(initialData?.description || "");
  const [sourceFormat, setSourceFormat] = useState(initialData?.sourceFormat || "json");
  const [targetSchemaId, setTargetSchemaId] = useState(initialData?.targetSchemaId || "");
  const [mappings, setMappings] = useState<FieldMapping[]>(initialData?.mappings || []);
  const [isActive, setIsActive] = useState(initialData?.isActive ?? true);
  const [saving, setSaving] = useState(false);

  const addMapping = () => {
    setMappings((prev) => [
      ...prev,
      { id: `map_${Math.random().toString(36).substring(2, 9)}`, sourcePath: "", targetFieldId: "", required: false },
    ]);
  };

  const updateMapping = (id: string, key: string, val: unknown) => {
    setMappings((prev) => prev.map((m) => (m.id === id ? { ...m, [key]: val } : m)));
  };

  const removeMapping = (id: string) => {
    setMappings((prev) => prev.filter((m) => m.id !== id));
  };

  const handleBulkPaste = () => {
    const text = prompt("Paste CSV rows (sourcePath,targetFieldId,transformation,required):");
    if (!text) return;
    const lines = text.trim().split("\n");
    const parsed: FieldMapping[] = [];
    for (const line of lines) {
      const parts = line.split(",").map((s) => s.trim());
      if (parts.length < 2) continue;
      parsed.push({
        id: `map_${Math.random().toString(36).substring(2, 9)}`,
        sourcePath: parts[0],
        targetFieldId: parts[1],
        transformation: parts[2] || undefined,
        required: parts[3]?.toLowerCase() === "true",
      });
    }
    if (parsed.length) setMappings((prev) => [...prev, ...parsed]);
  };

  const handleSave = async () => {
    setSaving(true);
    try {
      const body = { name, description, sourceFormat, targetSchemaId, mappings, isActive };
      if (initialData?.id) {
        await api.put(`/mappings/${initialData.id}`, body);
      } else {
        await api.post("/mappings", body);
      }
      onSave();
    } finally {
      setSaving(false);
    }
  };

  return (
    <div className="space-y-4">
      <div className="grid grid-cols-2 gap-4">
        <div className="space-y-2">
          <Label>Name</Label>
          <Input value={name} onChange={(e) => setName(e.target.value)} placeholder="e.g., CSV to Invoice" />
        </div>
        <div className="space-y-2">
          <Label>Source Format</Label>
          <Select value={sourceFormat} onValueChange={setSourceFormat}>
            <SelectTrigger><SelectValue /></SelectTrigger>
            <SelectContent>
              <SelectItem value="csv">CSV</SelectItem>
              <SelectItem value="json">JSON</SelectItem>
              <SelectItem value="xml">XML</SelectItem>
              <SelectItem value="xlsx">XLSX</SelectItem>
            </SelectContent>
          </Select>
        </div>
        <div className="space-y-2">
          <Label>Target Schema ID</Label>
          <Input value={targetSchemaId} onChange={(e) => setTargetSchemaId(e.target.value)} placeholder="schema-id" />
        </div>
        <div className="space-y-2">
          <Label>Description</Label>
          <Input value={description} onChange={(e) => setDescription(e.target.value)} placeholder="Optional" />
        </div>
      </div>

      <Table>
        <TableHeader>
          <TableRow>
            <TableHead>Source Path</TableHead>
            <TableHead>Target Field</TableHead>
            <TableHead>Transformation</TableHead>
            <TableHead className="w-[80px]">Required</TableHead>
            <TableHead className="w-[60px]"></TableHead>
          </TableRow>
        </TableHeader>
        <TableBody>
          {mappings.map((mapping) => (
            <TableRow key={mapping.id}>
              <TableCell>
                <Input
                  value={mapping.sourcePath}
                  onChange={(e) => updateMapping(mapping.id, "sourcePath", e.target.value)}
                  placeholder="e.g., $.invoice.number"
                />
              </TableCell>
              <TableCell>
                <Input
                  value={mapping.targetFieldId}
                  onChange={(e) => updateMapping(mapping.id, "targetFieldId", e.target.value)}
                  placeholder="e.g., invoice_number"
                />
              </TableCell>
              <TableCell>
                <Input
                  value={mapping.transformation ?? ""}
                  onChange={(e) => updateMapping(mapping.id, "transformation", e.target.value)}
                  placeholder="e.g., uppercase"
                />
              </TableCell>
              <TableCell>
                <input
                  type="checkbox"
                  checked={mapping.required}
                  onChange={(e) => updateMapping(mapping.id, "required", e.target.checked)}
                />
              </TableCell>
              <TableCell>
                <Button variant="ghost" size="icon" onClick={() => removeMapping(mapping.id)} title="Remove">
                  <Trash2 className="h-4 w-4" />
                </Button>
              </TableCell>
            </TableRow>
          ))}
        </TableBody>
      </Table>

      <div className="flex items-center gap-2">
        <Button variant="outline" size="sm" onClick={addMapping}>+ Add Mapping</Button>
        <Button variant="outline" size="sm" onClick={handleBulkPaste}><Upload className="mr-1 h-4 w-4" />Bulk Paste</Button>
        <div className="flex-1" />
        <Button onClick={handleSave} disabled={saving}>{saving ? "Saving..." : "Save"}</Button>
      </div>
    </div>
  );
}
