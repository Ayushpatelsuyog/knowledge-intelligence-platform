"use client";

import { useState } from "react";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select";
import { Card } from "@/components/ui/card";
import { useJobs } from "@/hooks/useJobs";
import type { JobType } from "@/types";

interface JobRunnerProps {
  onSubmit: () => void;
}

export function JobRunner({ onSubmit }: JobRunnerProps) {
  const { submitJob } = useJobs();
  const [name, setName] = useState("");
  const [type, setType] = useState<JobType>("extraction");
  const [schemaId, setSchemaId] = useState("");
  const [knowledgeBaseId, setKnowledgeBaseId] = useState("");

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!name.trim()) return;
    await submitJob({
      name,
      type,
      configuration: {
        schemaId: schemaId || undefined,
        knowledgeBaseIds: knowledgeBaseId ? [knowledgeBaseId] : undefined,
      },
    });
    onSubmit();
  };

  return (
    <form onSubmit={handleSubmit} className="space-y-4">
      <Card className="p-4 space-y-4">
        <div className="space-y-2">
          <Label htmlFor="job-name">Job Name</Label>
          <Input id="job-name" value={name} onChange={(e) => setName(e.target.value)} placeholder="e.g., Invoice Batch August" required />
        </div>
        <div className="space-y-2">
          <Label htmlFor="job-type">Job Type</Label>
          <Select value={type} onValueChange={(v) => setType(v as JobType)}>
            <SelectTrigger id="job-type"><SelectValue /></SelectTrigger>
            <SelectContent>
              <SelectItem value="extraction">Extraction</SelectItem>
              <SelectItem value="ingestion">Ingestion</SelectItem>
              <SelectItem value="export">Export</SelectItem>
              <SelectItem value="reindex">Reindex</SelectItem>
              <SelectItem value="validation">Validation</SelectItem>
            </SelectContent>
          </Select>
        </div>
        <div className="space-y-2">
          <Label htmlFor="kb-id">Knowledge Base</Label>
          <Select value={knowledgeBaseId} onValueChange={setKnowledgeBaseId}>
            <SelectTrigger id="kb-id"><SelectValue placeholder="Select a knowledge base" /></SelectTrigger>
            <SelectContent>
              <SelectItem value="kb-1">Financial Reports 2024</SelectItem>
              <SelectItem value="kb-2">Legal Contracts</SelectItem>
              <SelectItem value="kb-3">Invoices 2024</SelectItem>
            </SelectContent>
          </Select>
        </div>
        <div className="space-y-2">
          <Label htmlFor="schema-id">Schema</Label>
          <Select value={schemaId} onValueChange={setSchemaId}>
            <SelectTrigger id="schema-id"><SelectValue placeholder="Select a schema" /></SelectTrigger>
            <SelectContent>
              <SelectItem value="schema-1">Invoice Schema</SelectItem>
              <SelectItem value="schema-2">Contract Schema</SelectItem>
            </SelectContent>
          </Select>
        </div>
      </Card>
      <Button type="submit" className="w-full">Submit Job</Button>
    </form>
  );
}
