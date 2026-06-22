/*
 * FILE: src/components/ui/label.tsx
 * PURPOSE: Accessible form label that supports peer-disabled styling and CVA variants.
 * KEY REQUIREMENTS: Accessibility (htmlFor association, Radix label primitive), peer-disabled opacity, forwardRef.
 * DEPENDENCIES: react, @radix-ui/react-label, class-variance-authority, @/lib/utils
 * ACCEPTANCE CRITERIA:
 *   [ ] Associates correctly with form controls via htmlFor
 *   [ ] peer-disabled reduces opacity when linked input is disabled
 *   [ ] Accepts className overrides
 *   [ ] Supports ref forwarding
 * TODO: Replace stub code with polished, accessible component.
 */

"use client";

import * as React from "react";
import * as LabelPrimitive from "@radix-ui/react-label";
import { cva, type VariantProps } from "class-variance-authority";
import { cn } from "@/lib/utils";

const labelVariants = cva(
  "text-sm font-medium leading-none peer-disabled:cursor-not-allowed peer-disabled:opacity-70"
);

const Label = React.forwardRef<
  React.ElementRef<typeof LabelPrimitive.Root>,
  React.ComponentPropsWithoutRef<typeof LabelPrimitive.Root> &
    VariantProps<typeof labelVariants>
>(({ className, ...props }, ref) => (
  <LabelPrimitive.Root
    ref={ref}
    className={cn(labelVariants(), className)}
    {...props}
  />
));
Label.displayName = LabelPrimitive.Root.displayName;

export { Label };
