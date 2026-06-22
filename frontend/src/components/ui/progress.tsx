/*
 * FILE: src/components/ui/progress.tsx
 * PURPOSE: Linear progress bar indicating completion percentage with animated indicator.
 * KEY REQUIREMENTS: Accessibility (role="progressbar", aria-valuenow), value between 0-100, smooth transition, rounded track.
 * DEPENDENCIES: react, @radix-ui/react-progress, @/lib/utils
 * ACCEPTANCE CRITERIA:
 *   [ ] Indicator width reflects value percentage
 *   [ ] ARIA attributes (value, min, max) are present
 *   [ ] Transitions are smooth on value change
 *   [ ] Accepts className overrides
 *   [ ] Supports ref forwarding
 * TODO: Replace stub code with polished, accessible component.
 */

"use client";

import * as React from "react";
import * as ProgressPrimitive from "@radix-ui/react-progress";
import { cn } from "@/lib/utils";

const Progress = React.forwardRef<
  React.ElementRef<typeof ProgressPrimitive.Root>,
  React.ComponentPropsWithoutRef<typeof ProgressPrimitive.Root>
>(({ className, value, ...props }, ref) => (
  <ProgressPrimitive.Root
    ref={ref}
    className={cn(
      "relative h-4 w-full overflow-hidden rounded-full bg-secondary",
      className
    )}
    {...props}
  >
    <ProgressPrimitive.Indicator
      className="h-full w-full flex-1 bg-primary transition-all"
      style={{ transform: `translateX(-${100 - (value || 0)}%)` }}
    />
  </ProgressPrimitive.Root>
));
Progress.displayName = ProgressPrimitive.Root.displayName;

export { Progress };
