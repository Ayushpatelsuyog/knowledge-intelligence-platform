"use client";

import { useState, useEffect } from "react";
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from "@/components/ui/table";
import { Skeleton } from "@/components/ui/skeleton";
import { EvidencePopover } from "@/components/visualization/EvidencePopover";
import { ConfidenceBadge } from "@/components/visualization/ConfidenceBadge";
import { api } from "@/lib/api";
import type { Extraction } from "@/types";

interface ReviewPanelProps {
  jobId: string;
}

export function ReviewPanel({ jobId }: ReviewPanelProps) {
  const [extractions, setExtractions] = useState<Extraction[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    api.get<Extraction[]>(`/jobs/${jobId}/extractions`).then((res) => {
      setExtractions(res.data);
      setLoading(false);
    }).catch(() => setLoading(false));
  }, [jobId]);

  const [corrections, setCorrections] = useState<Record<string, Record<string, unknown>>>({});

  const handleCorrection = (extractionId: string, field: string, value: unknown) => {
    setCorrections((prev) => ({
      ...prev,
      [extractionId]: { ...(prev[extractionId] || {}), [field]: value },
    }));
  };

  if (loading) {
    return (
      <div className="space-y-3">
        {[1, 2, 3].map((i) => <Skeleton key={i} className="h-10 w-full" />)}
      </div>
    );
  }

  if (extractions.length === 0) {
    return <p className="text-sm text-muted-foreground py-4 text-center">No extractions found for this job.</p>;
  }

  const stubEvidence = (extractionId: string, fieldId: string, value: string) => ({
    id: `ev-${extractionId}-${fieldId}`,
    extractionId,
    fieldId,
    documentId: "doc-1",
    value,
    confidence: 0.92,
    source: { type: "llm" as const, modelName: "gpt-4o" },
    snippets: [{ id: `s-${fieldId}`, text: `Extracted value: ${value}`, pageNumber: 1 }],
    createdAt: new Date().toISOString(),
  });

  return (
    <div className="space-y-4">
      <div className="rounded-md border">
        <Table>
          <TableHeader>
            <TableRow>
              <TableHead>Document</TableHead>
              <TableHead>Field</TableHead>
              <TableHead>Value</TableHead>
              <TableHead>Confidence</TableHead>
              <TableHead>Evidence</TableHead>
              <TableHead>Correction</TableHead>
            </TableRow>
          </TableHeader>
          <TableBody>
            {extractions.map((extraction) =>
              Object.entries(extraction.data).map(([field, value]) => (
                <TableRow key={`${extraction.id}-${field}`}>
                  <TableCell className="font-medium text-xs">{extraction.documentId}</TableCell>
                  <TableCell className="text-xs">{field}</TableCell>
                  <TableCell className="text-xs">{String(value)}</TableCell>
                  <TableCell>
                    <ConfidenceBadge score={extraction.confidence} />
                  </TableCell>
                  <TableCell>
                    <EvidencePopover evidence={stubEvidence(extraction.id, field, String(value))} />
                  </TableCell>
                  <TableCell>
                    <input
                      className="h-8 w-28 rounded-md border border-input bg-transparent px-2 text-xs"
                      placeholder="Correct value"
                      onBlur={(e) => handleCorrection(extraction.id, field, e.target.value)}
                    />
                  </TableCell>
                </TableRow>
              ))
            )}
          </TableBody>
        </Table>
      </div>
      <p className="text-xs text-muted-foreground">
        {extractions.length} record{extractions.length !== 1 ? "s" : ""} &middot;{" "}
        {extractions.filter((e) => e.status === "confirmed").length} confirmed
      </p>
    </div>
  );
}
