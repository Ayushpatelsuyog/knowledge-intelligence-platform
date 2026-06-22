"use client";

import { useState } from "react";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select";
import { Card } from "@/components/ui/card";
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from "@/components/ui/table";
import type { SchemaField, FieldType } from "@/types";

interface SchemaBuilderProps {
  schemaId: string;
  initialFields?: SchemaField[];
  onSave: (fields: SchemaField[]) => void;
}

const fieldTypes: FieldType[] = ["string", "number", "boolean", "date", "datetime", "enum", "list", "object", "currency", "percentage"];

export function SchemaBuilder({ schemaId, initialFields = [], onSave }: SchemaBuilderProps) {
  const [fields, setFields] = useState<SchemaField[]>(initialFields);
  const [newFieldName, setNewFieldName] = useState("");
  const [newFieldType, setNewFieldType] = useState<FieldType>("string");

  const handleAddField = () => {
    if (!newFieldName.trim()) return;
    const field: SchemaField = {
      id: `field_${Math.random().toString(36).substring(2, 9)}`,
      name: newFieldName,
      type: newFieldType,
      required: false,
      order: fields.length,
    };
    setFields((prev) => [...prev, field]);
    setNewFieldName("");
    setNewFieldType("string");
  };

  const handleRemoveField = (fieldId: string) => {
    setFields((prev) => prev.filter((f) => f.id !== fieldId));
  };

  const handleSave = () => onSave(fields);

  return (
    <div className="space-y-4">
      <div className="flex items-end gap-2">
        <div className="flex-1 space-y-2">
          <Label htmlFor="field-name">Field Name</Label>
          <Input id="field-name" value={newFieldName} onChange={(e) => setNewFieldName(e.target.value)} placeholder="e.g., invoice_number" />
        </div>
        <div className="w-40 space-y-2">
          <Label htmlFor="field-type">Type</Label>
          <Select value={newFieldType} onValueChange={(v) => setNewFieldType(v as FieldType)}>
            <SelectTrigger id="field-type"><SelectValue /></SelectTrigger>
            <SelectContent>
              {fieldTypes.map((t) => (<SelectItem key={t} value={t}>{t}</SelectItem>))}
            </SelectContent>
          </Select>
        </div>
        <Button onClick={handleAddField}>Add</Button>
      </div>

      {fields.length === 0 ? (
        <Card className="p-6 text-center">
          <p className="text-sm text-muted-foreground">No fields defined yet. Add fields above.</p>
        </Card>
      ) : (
        <Card className="p-0">
          <Table>
            <TableHeader>
              <TableRow>
                <TableHead>Name</TableHead>
                <TableHead>Type</TableHead>
                <TableHead className="w-[100px]">Actions</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {fields.map((field) => (
                <TableRow key={field.id}>
                  <TableCell className="font-medium">{field.name}</TableCell>
                  <TableCell>{field.type}</TableCell>
                  <TableCell>
                    <Button variant="ghost" size="sm" onClick={() => handleRemoveField(field.id)}>Remove</Button>
                  </TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
        </Card>
      )}

      {fields.length > 0 && <Button onClick={handleSave}>Save Schema</Button>}
    </div>
  );
}
