---
name: "AmirMeds Healthcare Design System"
description: "Trustworthy, modern pharmacy and medication-support design system combining crisp white, emerald health accents, deep navy authority, and subtle gold luxury."
---

## Overview

AmirMeds — *Your Health, Our Priority* — is an online pharmacy and medication-support platform serving Rawalpindi and Islamabad. The interface balances clinical trustworthiness with human warmth: generous white and off-white breathing room (`#FFFFFF`, `#F8FAF9`), emerald greens (`#078B45`, `#046A38`) and soft mint (`#E8F5ED`) that communicate health and freshness, deep and royal navy (`#073763`, `#0B2850`) for authority and readability, and subtle gold (`#C9A84C`) accents for refined care.

The design style is **Corporate / Modern Healthcare** with controlled glassmorphism on sticky navigation and illustrative hero status cards, layered surfaces, and realistic pharmaceutical photography. The original AmirMeds circular logo must always be preserved in its exact aspect ratio without distortion, stretching, or recolouring.

## Colors

White and soft mint surfaces dominate the page, establishing calm clarity. Deep Emerald (`#046A38`) anchors primary interactive actions with accessible white text, while Emerald Green (`#078B45`) highlights icons, borders, radial glows, and hover states. Deep Navy (`#073763`) and Royal Navy (`#0B2850`) ground headings and the footer, and Gold (`#C9A84C`) is reserved for delicate decorative lines and subtle badges.

```yaml
colors:
  deep-navy: "#073763"
  royal-navy: "#0B2850"
  emerald-green: "#078B45"
  deep-emerald: "#046A38"
  soft-mint: "#E8F5ED"
  off-white: "#F8FAF9"
  gold: "#C9A84C"
  body-text: "#354052"
  outline: "#D9E6D7"
  outline-variant: "#BDCABC"
  error: "#BA1A1A"
  on-error: "#FFFFFF"
  light:
    primary: "#046A38"
    on-primary: "#FFFFFF"
    secondary: "#073763"
    on-secondary: "#FFFFFF"
    surface: "#FFFFFF"
    on-surface: "#0B2850"
    surface-alt: "#F8FAF9"
    on-surface-alt: "#354052"
    surface-mint: "#E8F5ED"
    on-surface-mint: "#073763"
```

## Typography

**Manrope** drives all UI headings, section titles, and action labels with geometric clarity. **Inter** handles all body copy, form inputs, and FAQ answers for high legibility across desktop and mobile viewports. **Playfair Display** provides occasional editorial accents on featured section phrases. Every level above `32px` includes a `-mobile` counterpart.

Icons: Lucide

```yaml
typography:
  display-lg:
    fontFamily: "Manrope"
    fontSize: 48px
    fontWeight: 800
    lineHeight: 56px
    letterSpacing: -0.75px
  display-lg-mobile:
    fontFamily: "Manrope"
    fontSize: 32px
    fontWeight: 800
    lineHeight: 38px
    letterSpacing: -0.5px
  headline-lg:
    fontFamily: "Manrope"
    fontSize: 36px
    fontWeight: 700
    lineHeight: 44px
    letterSpacing: -0.5px
  headline-lg-mobile:
    fontFamily: "Manrope"
    fontSize: 28px
    fontWeight: 700
    lineHeight: 34px
    letterSpacing: -0.25px
  headline-md:
    fontFamily: "Manrope"
    fontSize: 24px
    fontWeight: 700
    lineHeight: 32px
    letterSpacing: -0.25px
  editorial-lg:
    fontFamily: "Playfair Display"
    fontSize: 36px
    fontWeight: 600
    lineHeight: 44px
    letterSpacing: -0.25px
  editorial-lg-mobile:
    fontFamily: "Playfair Display"
    fontSize: 28px
    fontWeight: 600
    lineHeight: 34px
    letterSpacing: 0px
  title-lg:
    fontFamily: "Manrope"
    fontSize: 20px
    fontWeight: 700
    lineHeight: 28px
    letterSpacing: 0px
  title-md:
    fontFamily: "Manrope"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 24px
    letterSpacing: 0px
  body-lg:
    fontFamily: "Inter"
    fontSize: 18px
    fontWeight: 400
    lineHeight: 28px
    letterSpacing: 0px
  body-md:
    fontFamily: "Inter"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 26px
    letterSpacing: 0px
  body-sm:
    fontFamily: "Inter"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 22px
    letterSpacing: 0px
  label-lg:
    fontFamily: "Manrope"
    fontSize: 15px
    fontWeight: 600
    lineHeight: 20px
    letterSpacing: 0.1px
  label-md:
    fontFamily: "Manrope"
    fontSize: 13px
    fontWeight: 600
    lineHeight: 18px
    letterSpacing: 0.4px
  label-sm:
    fontFamily: "Manrope"
    fontSize: 12px
    fontWeight: 600
    lineHeight: 16px
    letterSpacing: 0.6px
```

## Layout & Spacing

The layout uses a **Fluid Grid** on mobile (`320px–767px`) and a **Fixed-Max-Width 12-Column Grid** (`max-w-7xl` / `1280px`) on desktop with an `8px` base spacing rhythm. Sections alternate cleanly between crisp white (`#FFFFFF`), off-white (`#F8FAF9`), and soft mint (`#E8F5ED`) bands with generous vertical padding.

```yaml
spacing:
  gutter-xs: 4px
  gutter-sm: 8px
  gutter-md: 16px
  gutter-lg: 24px
  gutter-xl: 32px
  section-sm: 48px
  section-lg: 80px
  page-margin: 24px
```

## Elevation & Depth

Hierarchy relies on tonal surface shifts (`#FFFFFF` cards on `#F8FAF9` or `#E8F5ED` bands), crisp `1px` borders (`#D9E6D7`), and soft emerald-tinted ambient shadows on hover (`0 16px 36px -12px rgba(7, 139, 69, 0.18)`). The sticky navbar transitions from transparent to translucent white with backdrop blur and a subtle emerald bottom border on scroll.

## Shapes

Friendly, approachable rounded corners reinforce healthcare warmth without feeling playful: `12px` for inputs and small badges, `16px`–`24px` for service and feature cards, and `9999px` (pill) for primary CTA buttons and step indicators.

```yaml
rounded:
  sm: 6px
  DEFAULT: 12px
  md: 16px
  lg: 24px
  xl: 32px
  full: 9999px
```

## Motion & Micro-interaction

GSAP and ScrollTrigger drive section reveals, sequential card entrances, and subtle floating background spheres/capsules. All motion initializes only after `document.readyState === "complete"` and `document.fonts.ready`, animates only `transform` and `opacity`, respects `prefers-reduced-motion: reduce`, and elevates cards by `6–8px` on hover with an emerald shadow.

```yaml
motion:
  state-change:
    duration: 180ms
    delay: 0ms
    timingFunction: ease-out
  card-hover:
    duration: 240ms
    delay: 0ms
    timingFunction: cubic-bezier(0.2, 0, 0, 1)
  section-reveal:
    duration: 500ms
    delay: 0ms
    timingFunction: cubic-bezier(0.2, 0, 0, 1)
```

## Voice & Content Strategy

- **Tone of voice:** Warm, trustworthy, clear, and respectful—never clinical-cold or salesy.
- **Capitalisation:** Title Case for primary headings and buttons; Sentence case for descriptions, FAQ items, and form labels.
- **Medical accuracy:** Never imply AmirMeds prescribes, alters dosages, or replaces a doctor. Always state that medication organization follows the supplied prescription and healthcare professional guidance.
- **Service scope:** Explicitly serve Rawalpindi and Islamabad; never invent statistics, awards, or unverified claims.

## Components

Component implementations live as individual HTML sticker sheet files in
`components/`. Each file contains the canonical, styled HTML components with
`<!-- COMPONENT: name -->` comment markers. Read each file before use.

- **Accordion** → `@components/accordion.html` — `accordion-single`, `accordion-group`
- **Button** → `@components/button.html` — `button-primary`, `button-icon`, `button-with-icon`
- **Card** → `@components/card.html` — `card-elevated`, `card-action`, `card-interactive`, `card-interactive-2`
- **Input Field** → `@components/input-field.html` — `input-field-text`, `input-field-icon`
