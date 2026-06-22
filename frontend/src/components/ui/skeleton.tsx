/*
 * FILE: src/components/ui/skeleton.tsx
 * PURPOSE: Placeholder loading element with pulsing animation to indicate content is loading.
 * KEY REQUIREMENTS: Accessibility (aria-hidden or reduced-motion support), animate-pulse, rounded shape, minimal markup.
 * DEPENDENCIES: react, @/lib/utils
 * ACCEPTANCE CRITERIA:
 *   [ ] Renders as a pulsing block
 *   [ ] Respects prefers-reduced-motion where feasible
 *   [ ] Accepts className overrides
 *   [ ] Can be composed for complex skeleton layouts
 * TODO: Replace stub code with polished, accessible component.
 */

import { cn } from "@/lib/utils";

function Skeleton({
  className,
  ...props
}: React.HTMLAttributes<HTMLDivElement>) {
  return (
    <div
      className={cn("animate-pulse rounded-md bg-muted", className)}
      {...props}
    />
  );
}

export { Skeleton };
