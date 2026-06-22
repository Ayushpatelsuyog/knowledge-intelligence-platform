/*
  FILE: frontend/src/components/visualization/ConfidenceBadge.tsx
  PURPOSE: Badge component that renders an extraction confidence score with color coding based on thresholds.

  PRD SECTION: 12.2 Key Pages & Components (Review Panel), 2. North Star Metrics

  WHAT TO BUILD:
    - Accept a confidence score (0.0 to 1.0) and optional className.
    - Map score to Badge variant:
      - >= 0.9: default (green/primary)
      - >= 0.7: secondary (yellow/amber)
      - < 0.7: destructive (red)
    - Display percentage formatted with zero decimals.
    - Ensure consistent sizing and tabular number formatting.

  KEY REQUIREMENTS:
    - Must match CONFIDENCE thresholds from constants (HIGH 0.9, MEDIUM 0.7, LOW 0.5).
    - Used heavily in ReviewPanel; must be lightweight and stable.
    - Accessible: color alone should not convey meaning; percentage text is primary.
    - Tenant context: N/A (pure presentation).

  TYPES / INTERFACES:
    - Props: { score: number; className?: string }

  DEPENDENCIES:
    - @/components/ui/badge
    - @/lib/utils (cn)

  ACCEPTANCE CRITERIA:
    [ ] Renders correct percentage text (e.g., 92%).
    [ ] Score >= 0.9 uses default variant.
    [ ] Score >= 0.7 and < 0.9 uses secondary variant.
    [ ] Score < 0.7 uses destructive variant.
    [ ] className prop merges correctly without overriding base styles.
    [ ] Handles edge cases (score > 1, score < 0) gracefully by clamping.

  TODO: Replace all stub code below with full working implementation.
*/

"use client";

import { Badge } from "@/components/ui/badge";
import { cn } from "@/lib/utils";

interface ConfidenceBadgeProps {
  score: number;
  className?: string;
}

export function ConfidenceBadge({ score, className }: ConfidenceBadgeProps) {
  let variant: "default" | "secondary" | "destructive" | "outline" = "default";

  if (score >= 0.9) {
    variant = "default";
  } else if (score >= 0.7) {
    variant = "secondary";
  } else {
    variant = "destructive";
  }

  return (
    <Badge variant={variant} className={cn("tabular-nums", className)}>
      {(score * 100).toFixed(0)}%
    </Badge>
  );
}
