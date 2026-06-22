/*
 * FILE: src/components/ui/input.tsx
 * PURPOSE: Standard text input field with consistent styling, focus ring, and disabled state.
 * KEY REQUIREMENTS: Accessibility (label association, focus-visible ring, disabled cursor), file input styling, placeholder contrast.
 * DEPENDENCIES: react, @/lib/utils
 * ACCEPTANCE CRITERIA:
 *   [ ] Renders with correct border and background
 *   [ ] Focus-visible ring appears on keyboard focus
 *   [ ] Disabled state shows not-allowed cursor and reduced opacity
 *   [ ] File inputs render without default borders
 *   [ ] Accepts className overrides
 * TODO: Replace stub code with polished, accessible component.
 */

import * as React from "react";
import { cn } from "@/lib/utils";

export interface InputProps extends React.InputHTMLAttributes<HTMLInputElement> {}

const Input = React.forwardRef<HTMLInputElement, InputProps>(
  ({ className, type, ...props }, ref) => {
    return (
      <input
        type={type}
        className={cn(
          "flex h-10 w-full rounded-md border border-input bg-background px-3 py-2 text-sm ring-offset-background file:border-0 file:bg-transparent file:text-sm file:font-medium placeholder:text-muted-foreground focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 disabled:cursor-not-allowed disabled:opacity-50",
          className
        )}
        ref={ref}
        {...props}
      />
    );
  }
);
Input.displayName = "Input";

export { Input };
