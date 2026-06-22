"use client";

import { useState } from "react";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select";
import { Card } from "@/components/ui/card";
import { Switch } from "@/components/ui/switch";
import { api } from "@/lib/api";
import type { Rule, RuleCondition, RuleAction, RuleOperator } from "@/types";
import { Trash2 } from "lucide-react";

interface RuleBuilderProps {
  initialRule?: Rule | null;
  onSave: () => void;
}

const operators: RuleOperator[] = [
  "equals", "not_equals", "contains", "starts_with", "ends_with",
  "greater_than", "less_than", "in", "not_in", "exists", "matches_regex",
];

export function RuleBuilder({ initialRule, onSave }: RuleBuilderProps) {
  const [name, setName] = useState(initialRule?.name || "");
  const [description, setDescription] = useState(initialRule?.description || "");
  const [isActive, setIsActive] = useState(initialRule?.isActive ?? true);
  const [conditions, setConditions] = useState<RuleCondition[]>(initialRule?.conditions || []);
  const [actions, setActions] = useState<RuleAction[]>(initialRule?.actions || []);
  const [saving, setSaving] = useState(false);

  const addCondition = () => {
    setConditions((prev) => [
      ...prev,
      { id: `cond_${Math.random().toString(36).substring(2, 9)}`, field: "", operator: "equals" as RuleOperator, value: "" },
    ]);
  };

  const updateCondition = (id: string, key: string, val: unknown) => {
    setConditions((prev) => prev.map((c) => (c.id === id ? { ...c, [key]: val } : c)));
  };

  const removeCondition = (id: string) => {
    setConditions((prev) => prev.filter((c) => c.id !== id));
  };

  const addAction = () => {
    setActions((prev) => [
      ...prev,
      { id: `act_${Math.random().toString(36).substring(2, 9)}`, type: "set_value", parameters: {} },
    ]);
  };

  const updateAction = (id: string, key: string, val: unknown) => {
    setActions((prev) => prev.map((a) => (a.id === id ? { ...a, [key]: val } : a)));
  };

  const removeAction = (id: string) => {
    setActions((prev) => prev.filter((a) => a.id !== id));
  };

  const handleSave = async () => {
    setSaving(true);
    try {
      const body = { name, description, conditions, actions, isActive };
      if (initialRule?.id) {
        await api.put(`/rules/${initialRule.id}`, body);
      } else {
        await api.post("/rules", body);
      }
      onSave();
    } finally {
      setSaving(false);
    }
  };

  return (
    <div className="space-y-6">
      <div className="space-y-2">
        <Label htmlFor="rule-name">Name</Label>
        <Input id="rule-name" value={name} onChange={(e) => setName(e.target.value)} placeholder="e.g., High Value Flag" />
      </div>
      <div className="space-y-2">
        <Label htmlFor="rule-desc">Description</Label>
        <Input id="rule-desc" value={description} onChange={(e) => setDescription(e.target.value)} placeholder="Optional description" />
      </div>

      <div className="flex items-center gap-2">
        <Switch id="rule-active" checked={isActive} onCheckedChange={setIsActive} />
        <Label htmlFor="rule-active">{isActive ? "Active" : "Inactive"}</Label>
      </div>

      <div className="space-y-2">
        <h3 className="text-lg font-medium">Conditions (If)</h3>
        {conditions.map((cond) => (
          <Card key={cond.id} className="p-3 space-y-2">
            <div className="flex items-center gap-2">
              <Input
                placeholder="Field"
                value={cond.field}
                onChange={(e) => updateCondition(cond.id, "field", e.target.value)}
                className="flex-1"
              />
              <Select value={cond.operator} onValueChange={(v) => updateCondition(cond.id, "operator", v)}>
                <SelectTrigger className="w-40">
                  <SelectValue />
                </SelectTrigger>
                <SelectContent>
                  {operators.map((op) => (
                    <SelectItem key={op} value={op}>{op}</SelectItem>
                  ))}
                </SelectContent>
              </Select>
              <Input
                placeholder="Value"
                value={String(cond.value ?? "")}
                onChange={(e) => updateCondition(cond.id, "value", e.target.value)}
                className="flex-1"
              />
              <Button variant="ghost" size="icon" onClick={() => removeCondition(cond.id)} title="Remove condition">
                <Trash2 className="h-4 w-4" />
              </Button>
            </div>
          </Card>
        ))}
        <Button variant="outline" size="sm" onClick={addCondition}>+ Add Condition</Button>
      </div>

      <div className="space-y-2">
        <h3 className="text-lg font-medium">Actions (Then)</h3>
        {actions.map((act) => (
          <Card key={act.id} className="p-3 space-y-2">
            <div className="flex items-center gap-2">
              <Select value={act.type} onValueChange={(v) => updateAction(act.id, "type", v)}>
                <SelectTrigger className="w-48">
                  <SelectValue />
                </SelectTrigger>
                <SelectContent>
                  <SelectItem value="set_value">Set Value</SelectItem>
                  <SelectItem value="flag">Flag</SelectItem>
                  <SelectItem value="reject">Reject</SelectItem>
                  <SelectItem value="require_review">Require Review</SelectItem>
                  <SelectItem value="calculate">Calculate</SelectItem>
                </SelectContent>
              </Select>
              <Input
                placeholder="Target field"
                value={act.targetField || ""}
                onChange={(e) => updateAction(act.id, "targetField", e.target.value)}
                className="flex-1"
              />
              <Button variant="ghost" size="icon" onClick={() => removeAction(act.id)} title="Remove action">
                <Trash2 className="h-4 w-4" />
              </Button>
            </div>
          </Card>
        ))}
        <Button variant="outline" size="sm" onClick={addAction}>+ Add Action</Button>
      </div>

      <Button onClick={handleSave} disabled={saving}>{saving ? "Saving..." : "Save Rule"}</Button>
    </div>
  );
}
