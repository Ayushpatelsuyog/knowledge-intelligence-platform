/*
  FILE: frontend/tailwind.config.ts
  PURPOSE: Tailwind CSS configuration with custom theme tokens for ShadCN UI integration, supporting the AKIP design system colors, border radius, and animation keyframes.

  PRD SECTION: 12.1 Project Structure, 12.2 Key Pages & Components, 4.2 Technology Stack

  WHAT TO BUILD:
    - Extend Tailwind theme with CSS variable-based colors matching ShadCN UI conventions:
      border, input, ring, background, foreground, primary, secondary, destructive, muted, accent, popover, card.
    - Define border-radius tokens (lg, md, sm) based on CSS var --radius.
    - Add accordion-down and accordion-up keyframe animations.
    - Include content paths for all src directories (pages, components, app).
    - Enable darkMode via CSS class strategy.
    - Register tailwindcss-animate plugin.

  KEY REQUIREMENTS:
    - Must use CSS variables (hsl(...)) for theming so ShadCN components inherit correctly.
    - Content paths must cover all JSX/TSX/MDX files in src/.
    - Dark mode support is required for future accessibility improvements.
    - No arbitrary values in theme; all tokens centralized.

  TYPES / INTERFACES:
    - Config (from tailwindcss)

  DEPENDENCIES:
    - tailwindcss
    - tailwindcss-animate
    - typescript (for .ts config)

  ACCEPTANCE CRITERIA:
    [ ] All ShadCN color tokens (primary, secondary, destructive, muted, accent, popover, card) are defined with DEFAULT and foreground.
    [ ] Border radius tokens reference CSS var --radius.
    [ ] Content paths include ./src/pages, ./src/components, ./src/app.
    [ ] darkMode is set to ["class"].
    [ ] Accordion animations are defined and exported.
    [ ] tailwindcss-animate plugin is registered.
    [ ] Config is type-safe (Config type from tailwindcss).

  TODO: Replace all stub code below with full working implementation.
*/

import type { Config } from "tailwindcss";

const config: Config = {
  darkMode: ["class"],
  content: [
    "./src/pages/**/*.{js,ts,jsx,tsx,mdx}",
    "./src/components/**/*.{js,ts,jsx,tsx,mdx}",
    "./src/app/**/*.{js,ts,jsx,tsx,mdx}",
  ],
  theme: {
    extend: {
      colors: {
        border: "hsl(var(--border))",
        input: "hsl(var(--input))",
        ring: "hsl(var(--ring))",
        background: "hsl(var(--background))",
        foreground: "hsl(var(--foreground))",
        primary: {
          DEFAULT: "hsl(var(--primary))",
          foreground: "hsl(var(--primary-foreground))",
        },
        secondary: {
          DEFAULT: "hsl(var(--secondary))",
          foreground: "hsl(var(--secondary-foreground))",
        },
        destructive: {
          DEFAULT: "hsl(var(--destructive))",
          foreground: "hsl(var(--destructive-foreground))",
        },
        muted: {
          DEFAULT: "hsl(var(--muted))",
          foreground: "hsl(var(--muted-foreground))",
        },
        accent: {
          DEFAULT: "hsl(var(--accent))",
          foreground: "hsl(var(--accent-foreground))",
        },
        popover: {
          DEFAULT: "hsl(var(--popover))",
          foreground: "hsl(var(--popover-foreground))",
        },
        card: {
          DEFAULT: "hsl(var(--card))",
          foreground: "hsl(var(--card-foreground))",
        },
      },
      borderRadius: {
        lg: "var(--radius)",
        md: "calc(var(--radius) - 2px)",
        sm: "calc(var(--radius) - 4px)",
      },
      keyframes: {
        "accordion-down": {
          from: { height: "0" },
          to: { height: "var(--radix-accordion-content-height)" },
        },
        "accordion-up": {
          from: { height: "var(--radix-accordion-content-height)" },
          to: { height: "0" },
        },
      },
      animation: {
        "accordion-down": "accordion-down 0.2s ease-out",
        "accordion-up": "accordion-up 0.2s ease-out",
      },
    },
  },
  plugins: [require("tailwindcss-animate")],
};

export default config;
