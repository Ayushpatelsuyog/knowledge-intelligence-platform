/*
  FILE: frontend/src/components/visualization/EvidencePopover.tsx
  PURPOSE: Popover component that displays evidence details for an extracted field: source type, model/rule, confidence score, text snippets, page references, and alternatives.

  PRD SECTION: 12.2 Key Pages & Components (Review Panel), 4.1 High-Level Flow, 2. North Star Metrics

  WHAT TO BUILD:
    - Render a Popover trigger button (info icon) that opens evidence details.
    - Show evidence metadata: source type (llm, regex, rule, human, hybrid), model name, rule ID.
    - Show confidence score as a percentage.
    - List text snippets with page numbers and optional bounding boxes.
    - Show alternative values if present.
    - Style for readability in a compact overlay.

  KEY REQUIREMENTS:
    - Evidence Coverage: Every extracted field must have source reference; this UI renders it.
    - Accessibility: Popover must be keyboard navigable, focus trap inside, close on Escape.
    - Tenant context: Evidence data is implicitly scoped by extraction/job/tenant.
    - Error handling: Gracefully handle missing snippets or source metadata.

  TYPES / INTERFACES:
    - Evidence (from @/types): { id, extractionId, fieldId, documentId, value, confidence, source: EvidenceSource, snippets: EvidenceSnippet[], alternatives?: string[], createdAt }
    - EvidenceSource: { type: "llm" | "regex" | "rule" | "human" | "hybrid", modelName?, ruleId? }
    - EvidenceSnippet: { id, text, pageNumber?, boundingBox?: BoundingBox }
    - BoundingBox: { x, y, width, height }

  DEPENDENCIES:
    - @/components/ui/popover, button
    - lucide-react (Info)
    - @/types (Evidence)

  ACCEPTANCE CRITERIA:
    [ ] Trigger button opens popover with evidence details.
    [ ] Source type, model/rule name, and confidence are displayed.
    [ ] Snippets render with page number when available.
    [ ] Alternatives list renders when present.
    [ ] Keyboard accessible (Enter/Space to open, Escape to close).
    [ ] Works inside table rows without layout breakage.

  TODO: Replace all stub code below with full working implementation.
*/

"use client";

import {
  Popover,
  PopoverContent,
  PopoverTrigger,
} from "@/components/ui/popover";
import { Button } from "@/components/ui/button";
import { Info } from "lucide-react";
import type { Evidence } from "@/types";

interface EvidencePopoverProps {
  evidence: Evidence;
}

export function EvidencePopover({ evidence }: EvidencePopoverProps) {
  return (
    <Popover>
      <PopoverTrigger asChild>
        <Button variant="ghost" size="sm" className="h-8 w-8 p-0">
          <Info className="h-4 w-4" />
          <span className="sr-only">View evidence</span>
        </Button>
      </PopoverTrigger>
      <PopoverContent className="w-80" align="start">
        <div className="space-y-2">
          <div className="text-sm font-medium">Evidence</div>
          <div className="text-xs text-muted-foreground space-y-1">
            <p>Source: {evidence.source.type}</p>
            {evidence.source.modelName && <p>Model: {evidence.source.modelName}</p>}
            {evidence.source.ruleId && <p>Rule: {evidence.source.ruleId}</p>}
            <p>Confidence: {(evidence.confidence * 100).toFixed(1)}%</p>
          </div>
          {evidence.snippets.length > 0 && (
            <div className="space-y-1">
              <div className="text-xs font-medium">Snippets</div>
              {evidence.snippets.map((snippet) => (
                <blockquote
                  key={snippet.id}
                  className="border-l-2 border-primary pl-2 text-xs italic"
                >
                  {snippet.text}
                  {snippet.pageNumber && (
                    <span className="text-muted-foreground"> (p. {snippet.pageNumber})</span>
                  )}
                </blockquote>
              ))}
            </div>
          )}
          {evidence.alternatives && evidence.alternatives.length > 0 && (
            <div className="space-y-1">
              <div className="text-xs font-medium">Alternatives</div>
              <ul className="list-disc list-inside text-xs text-muted-foreground">
                {evidence.alternatives.map((alt, i) => (
                  <li key={i}>{alt}</li>
                ))}
              </ul>
            </div>
          )}
        </div>
      </PopoverContent>
    </Popover>
  );
}
