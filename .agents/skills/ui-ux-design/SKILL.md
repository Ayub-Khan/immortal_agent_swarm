---
name: ui-ux-design
description: |
  UI/UX design principles and implementation for developers.
  Covers design systems, responsive design, typography, color theory,
  spacing systems, component architecture, and Figma collaboration workflows.
  
  Use when: Design system implementation, UI component architecture, Responsive design implementation, Typography system setup, Color palette definition, Figma handoff review, Design token creation.
---


# UI/UX Design for Developers

Bridge the gap between design and implementation with systematic approaches to building consistent, beautiful interfaces.

## Overview

This skill covers:
- **Design Systems**: Scalable component libraries with design tokens
- **Responsive Design**: Mobile-first approaches, breakpoints, fluid layouts
- **Typography**: Scale, hierarchy, readability, font pairing
- **Color Theory**: Palettes, accessibility, semantic colors
- **Figma Collaboration**: Design handoff, inspection, asset export

---

## 1. Design Systems

### 1.1 Design Tokens

Design tokens are the single source of truth for design values.

```typescript
// tokens/index.ts
export const tokens = {
  colors: {
    // Brand colors
    primary: {
      50: '#eff6ff',
      100: '#dbeafe',
      200: '#bfdbfe',
      300: '#93c5fd',
      400: '#60a5fa',
      500: '#3b82f6',
      600: '#2563eb',
      700: '#1d4ed8',
      800: '#1e40af',
      900: '#1e3a8a',
    },
    // Semantic colors
    success: {
      light: '#86efac',
      DEFAULT: '#22c55e',
      dark: '#15803d',
    },
    warning: {
      light: '#fde047',
      DEFAULT: '#eab308',
      dark: '#a16207',
    },
    error: {
      light: '#fca5a5',
      DEFAULT: '#ef4444',
      dark: '#b91c1c',
    },
    info: {
      light: '#93c5fd',
      DEFAULT: '#3b82f6',
      dark: '#1d4ed8',
    },
    // Neutral scale
    gray: {
      50: '#f9fafb',
      100: '#f3f4f6',
      200: '#e5e7eb',
      300: '#d1d5db',
      400: '#9ca3af',
      500: '#6b7280',
      600: '#4b5563',
      700: '#374151',
      800: '#1f2937',
      900: '#111827',
    },
  },
  
  spacing: {
    0: '0',
    1: '0.25rem',   // 4px
    2: '0.5rem',    // 8px
    3: '0.75rem',   // 12px
    4: '1rem',      // 16px
    5: '1.25rem',   // 20px
    6: '1.5rem',    // 24px
    8: '2rem',      // 32px
    10: '2.5rem',   // 40px
    12: '3rem',     // 48px
    16: '4rem',     // 64px
    20: '5rem',     // 80px
    24: '6rem',     // 96px
  },
  
  typography: {
    fontFamily: {
      sans: ['Inter', 'system-ui', 'sans-serif'],
      serif: ['Merriweather', 'Georgia', 'serif'],
      mono: ['JetBrains Mono', 'monospace'],
    },
    fontSize: {
      xs: ['0.75rem', { lineHeight: '1rem' }],
      sm: ['0.875rem', { lineHeight: '1.25rem' }],
      base: ['1rem', { lineHeight: '1.5rem' }],
      lg: ['1.125rem', { lineHeight: '1.75rem' }],
      xl: ['1.25rem', { lineHeight: '1.75rem' }],
      '2xl': ['1.5rem', { lineHeight: '2rem' }],
      '3xl': ['1.875rem', { lineHeight: '2.25rem' }],
      '4xl': ['2.25rem', { lineHeight: '2.5rem' }],
      '5xl': ['3rem', { lineHeight: '1' }],
      '6xl': ['3.75rem', { lineHeight: '1' }],
    },
    fontWeight: {
      thin: '100',
      light: '300',
      normal: '400',
      medium: '500',
      semibold: '600',
      bold: '700',
      extrabold: '800',
    },
  },
  
  borderRadius: {
    none: '0',
    sm: '0.125rem',
    DEFAULT: '0.25rem',
    md: '0.375rem',
    lg: '0.5rem',
    xl: '0.75rem',
    '2xl': '1rem',
    full: '9999px',
  },
  
  shadows: {
    sm: '0 1px 2px 0 rgb(0 0 0 / 0.05)',
    DEFAULT: '0 1px 3px 0 rgb(0 0 0 / 0.1), 0 1px 2px -1px rgb(0 0 0 / 0.1)',
    md: '0 4px 6px -1px rgb(0 0 0 / 0.1), 0 2px 4px -2px rgb(0 0 0 / 0.1)',
    lg: '0 10px 15px -3px rgb(0 0 0 / 0.1), 0 4px 6px -4px rgb(0 0 0 / 0.1)',
    xl: '0 20px 25px -5px rgb(0 0 0 / 0.1), 0 8px 10px -6px rgb(0 0 0 / 0.1)',
  },
  
  breakpoints: {
    sm: '640px',
    md: '768px',
    lg: '1024px',
    xl: '1280px',
    '2xl': '1536px',
  },
  
  zIndex: {
    hide: -1,
    auto: 'auto',
    base: 0,
    docked: 10,
    dropdown: 1000,
    sticky: 1100,
    banner: 1200,
    overlay: 1300,
    modal: 1400,
    popover: 1500,
    skipLink: 1600,
    toast: 1700,
    tooltip: 1800,
  },
} as const;

export type Tokens = typeof tokens;
```

### 1.2 Component Primitives

```tsx
// components/primitives/Box.tsx
import { cn } from '@/lib/utils';
import { forwardRef } from 'react';

interface BoxProps extends React.HTMLAttributes<HTMLDivElement> {
  as?: React.ElementType;
  padding?: keyof typeof tokens.spacing;
  margin?: keyof typeof tokens.spacing;
}

export const Box = forwardRef<HTMLDivElement, BoxProps>(
  ({ as: Component = 'div', className, ...props }, ref) => {
    return <Component ref={ref} className={cn(className)} {...props} />;
  }
);
Box.displayName = 'Box';

// components/primitives/Stack.tsx
interface StackProps extends BoxProps {
  direction?: 'row' | 'column';
  gap?: keyof typeof tokens.spacing;
  align?: 'start' | 'center' | 'end' | 'stretch';
  justify?: 'start' | 'center' | 'end' | 'between' | 'around';
}

export const Stack = forwardRef<HTMLDivElement, StackProps>(
  ({ direction = 'column', gap = 4, align, justify, className, ...props }, ref) => {
    return (
      <Box
        ref={ref}
        className={cn(
          'flex',
          direction === 'column' ? 'flex-col' : 'flex-row',
          gap && `gap-${gap}`,
          align && `items-${align}`,
          justify && `justify-${justify}`,
          className
        )}
        {...props}
      />
    );
  }
);
Stack.displayName = 'Stack';

// components/primitives/Text.tsx
interface TextProps extends React.HTMLAttributes<HTMLElement> {
  as?: 'p' | 'span' | 'div' | 'label' | 'strong' | 'em';
  size?: keyof typeof tokens.typography.fontSize;
  weight?: keyof typeof tokens.typography.fontWeight;
  color?: keyof typeof tokens.colors.gray | string;
  align?: 'left' | 'center' | 'right';
}

export const Text = forwardRef<HTMLElement, TextProps>(
  ({ as: Component = 'p', size = 'base', weight = 'normal', color, align, className, ...props }, ref) => {
    return (
      <Component
        ref={ref}
        className={cn(
          `text-${size}`,
          `font-${weight}`,
          color && `text-${color}`,
          align && `text-${align}`,
          className
        )}
        {...props}
      />
    );
  }
);
Text.displayName = 'Text';
```

### 1.3 Design System Checklist

- [ ] Color palette with semantic naming (primary, success, error, etc.)
- [ ] Typography scale with consistent ratios
- [ ] Spacing system (4px/8px base grid)
- [ ] Border radius tokens
- [ ] Shadow/elevation tokens
- [ ] Breakpoint definitions
- [ ] Z-index scale
- [ ] Animation durations and easings
- [ ] Icon sizing standards
- [ ] Form element sizing standards

---

## 2. Responsive Design

### 2.1 Mobile-First Approach

```tsx
// Always start with mobile, then add breakpoints
function Card({ title, description, image }: CardProps) {
  return (
    <div className="
      /* Mobile (default) */
      flex flex-col gap-4 p-4
      
      /* Tablet */
      md:flex-row md:p-6
      
      /* Desktop */
      lg:gap-6 lg:p-8
    ">
      <img 
        src={image} 
        alt={title}
        className="
          w-full h-48 object-cover
          md:w-48 md:h-auto
          lg:w-64
        "
      />
      <div className="flex-1">
        <h2 className="text-xl md:text-2xl lg:text-3xl">{title}</h2>
        <p className="mt-2 text-sm md:text-base text-gray-600">{description}</p>
      </div>
    </div>
  );
}
```

### 2.2 Breakpoint Strategy

```tsx
// Tailwind breakpoints
const breakpoints = {
  sm: '640px',   // Small tablets, large phones
  md: '768px',   // Tablets
  lg: '1024px',  // Small laptops
  xl: '1280px',  // Desktops
  '2xl': '1536px', // Large desktops
};

// Container queries for component-level responsiveness
function StatsCard({ stats }: { stats: Stat[] }) {
  return (
    <div className="@container">
      <div className="
        grid gap-4
        @xs:grid-cols-1
        @sm:grid-cols-2
        @md:grid-cols-3
        @lg:grid-cols-4
      ">
        {stats.map(stat => (
          <StatItem key={stat.id} {...stat} />
        ))}
      </div>
    </div>
  );
}
```

### 2.3 Fluid Typography and Spacing

```tsx
// Fluid typography using clamp()
function FluidTypography() {
  return (
    <>
      {/* Fluid heading: scales between 1.5rem and 3rem */}
      <h1 className="text-[clamp(1.5rem,4vw+1rem,3rem)]">
        Responsive Heading
      </h1>
      
      {/* Fluid padding */}
      <div className="p-[clamp(1rem,3vw,3rem)]">
        Content with fluid padding
      </div>
    </>
  );
}

// CSS custom properties for fluid sizing
const fluidStyles = `
  :root {
    --fluid-sm: clamp(0.875rem, 0.8rem + 0.25vw, 1rem);
    --fluid-base: clamp(1rem, 0.9rem + 0.5vw, 1.125rem);
    --fluid-lg: clamp(1.125rem, 1rem + 0.75vw, 1.25rem);
    --fluid-xl: clamp(1.25rem, 1rem + 1vw, 1.5rem);
    --fluid-2xl: clamp(1.5rem, 1rem + 2vw, 2rem);
    --fluid-3xl: clamp(2rem, 1rem + 3vw, 3rem);
  }
`;
```

### 2.4 Responsive Images

```tsx
function ResponsiveImage({ src, alt, sizes }: ResponsiveImageProps) {
  return (
    <picture>
      {/* AVIF for modern browsers */}
      <source
        srcSet={`${src}-mobile.avif 640w, ${src}-tablet.avif 1024w, ${src}-desktop.avif 1920w`}
        sizes={sizes || '(max-width: 640px) 100vw, (max-width: 1024px) 50vw, 33vw'}
        type="image/avif"
      />
      {/* WebP fallback */}
      <source
        srcSet={`${src}-mobile.webp 640w, ${src}-tablet.webp 1024w, ${src}-desktop.webp 1920w`}
        sizes={sizes || '(max-width: 640px) 100vw, (max-width: 1024px) 50vw, 33vw'}
        type="image/webp"
      />
      {/* JPEG fallback */}
      <img
        src={`${src}-desktop.jpg`}
        srcSet={`${src}-mobile.jpg 640w, ${src}-tablet.jpg 1024w, ${src}-desktop.jpg 1920w`}
        sizes={sizes || '(max-width: 640px) 100vw, (max-width: 1024px) 50vw, 33vw'}
        alt={alt}
        loading="lazy"
        decoding="async"
      />
    </picture>
  );
}
```

---

## 3. Typography

### 3.1 Type Scale

```tsx
// Modular scale - 1.25 (major third)
const typeScale = {
  xs: '0.75rem',     // 12px
  sm: '0.875rem',    // 14px
  base: '1rem',      // 16px (base)
  lg: '1.125rem',    // 18px
  xl: '1.25rem',     // 20px
  '2xl': '1.5rem',   // 24px
  '3xl': '1.875rem', // 30px
  '4xl': '2.25rem',  // 36px
  '5xl': '3rem',     // 48px
  '6xl': '3.75rem',  // 60px
};

// Golden ratio (1.618) alternative for editorial
const goldenRatioScale = {
  sm: '0.618rem',
  base: '1rem',
  lg: '1.618rem',
  xl: '2.618rem',
  '2xl': '4.236rem',
  '3xl': '6.854rem',
};
```

### 3.2 Typography Component

```tsx
interface TypographyProps {
  variant: 'h1' | 'h2' | 'h3' | 'h4' | 'h5' | 'h6' | 'body' | 'body-sm' | 'caption';
  children: React.ReactNode;
  as?: React.ElementType;
  color?: 'default' | 'muted' | 'primary' | 'error';
  weight?: 'normal' | 'medium' | 'semibold' | 'bold';
  align?: 'left' | 'center' | 'right';
}

const typographyStyles = {
  h1: 'text-4xl md:text-5xl lg:text-6xl font-bold tracking-tight leading-tight',
  h2: 'text-3xl md:text-4xl font-bold tracking-tight leading-tight',
  h3: 'text-2xl md:text-3xl font-semibold tracking-tight leading-snug',
  h4: 'text-xl md:text-2xl font-semibold leading-snug',
  h5: 'text-lg md:text-xl font-semibold leading-snug',
  h6: 'text-base md:text-lg font-semibold leading-snug',
  body: 'text-base leading-relaxed',
  'body-sm': 'text-sm leading-relaxed',
  caption: 'text-xs leading-normal',
};

const colorStyles = {
  default: 'text-gray-900',
  muted: 'text-gray-600',
  primary: 'text-blue-600',
  error: 'text-red-600',
};

export function Typography({
  variant,
  children,
  as,
  color = 'default',
  weight,
  align,
}: TypographyProps) {
  const Component = as || (variant.startsWith('h') ? variant : 'p');
  
  return (
    <Component
      className={cn(
        typographyStyles[variant],
        colorStyles[color],
        weight && `font-${weight}`,
        align && `text-${align}`
      )}
    >
      {children}
    </Component>
  );
}

// Usage
<Typography variant="h1">Page Title</Typography>
<Typography variant="body" color="muted">
  Secondary content with muted color
</Typography>
```

### 3.3 Font Pairing Guidelines

| Use Case | Heading Font | Body Font |
|----------|-------------|-----------|
| Modern SaaS | Inter, SF Pro | Inter, SF Pro |
| Editorial | Playfair Display | Source Serif Pro |
| Technical | JetBrains Mono | Inter |
| Friendly | Nunito | Open Sans |
| Luxury | Cormorant Garamond | Montserrat |

```css
/* Loading fonts with font-display: swap */
@font-face {
  font-family: 'Inter';
  src: url('/fonts/Inter.var.woff2') format('woff2-variations');
  font-weight: 100 900;
  font-display: swap;
}
```

### 3.4 Readability Best Practices

```css
/* Optimal line length: 60-75 characters */
.prose {
  max-width: 65ch;
  line-height: 1.6;
}

/* Slightly tighter for headings */
.heading-tight {
  line-height: 1.2;
}

/* Looser for small text */
.text-small {
  line-height: 1.5;
}

/* Letter spacing adjustments */
.tracking-tight { letter-spacing: -0.025em; }
.tracking-normal { letter-spacing: 0; }
.tracking-wide { letter-spacing: 0.025em; }
```

---

## 4. Color Theory

### 4.1 Color Palette Structure

```typescript
// Color system structure
const colorSystem = {
  // Brand colors
  brand: {
    primary: {
      base: '#3b82f6',
      50: '#eff6ff',
      100: '#dbeafe',
      500: '#3b82f6',
      600: '#2563eb',
      900: '#1e3a8a',
    },
    secondary: {
      base: '#8b5cf6',
      50: '#f5f3ff',
      500: '#8b5cf6',
      600: '#7c3aed',
    },
  },
  
  // Semantic colors
  semantic: {
    success: { light: '#86efac', DEFAULT: '#22c55e', dark: '#15803d' },
    warning: { light: '#fde047', DEFAULT: '#eab308', dark: '#a16207' },
    error: { light: '#fca5a5', DEFAULT: '#ef4444', dark: '#b91c1c' },
    info: { light: '#93c5fd', DEFAULT: '#3b82f6', dark: '#1d4ed8' },
  },
  
  // Neutral scale
  neutral: {
    white: '#ffffff',
    50: '#f9fafb',
    100: '#f3f4f6',
    200: '#e5e7eb',
    300: '#d1d5db',
    400: '#9ca3af',
    500: '#6b7280',
    600: '#4b5563',
    700: '#374151',
    800: '#1f2937',
    900: '#111827',
    black: '#000000',
  },
  
  // Surface colors (dark mode ready)
  surface: {
    background: '#ffffff',
    foreground: '#111827',
    card: '#ffffff',
    border: '#e5e7eb',
    muted: '#f3f4f6',
  },
};
```

### 4.2 Color Usage Patterns

```tsx
function ColorUsageExamples() {
  return (
    <>
      {/* Primary action */}
      <button className="bg-blue-600 text-white hover:bg-blue-700">
        Primary Action
      </button>
      
      {/* Secondary action */}
      <button className="bg-white text-gray-700 border border-gray-300 hover:bg-gray-50">
        Secondary Action
      </button>
      
      {/* Destructive action */}
      <button className="bg-red-600 text-white hover:bg-red-700">
        Delete
      </button>
      
      {/* Text hierarchy */}
      <h1 className="text-gray-900">Primary Text</h1>
      <p className="text-gray-600">Secondary/Muted Text</p>
      <span className="text-gray-400">Tertiary/Disabled Text</span>
      
      {/* Status indicators */}
      <span className="bg-green-100 text-green-800">Active</span>
      <span className="bg-yellow-100 text-yellow-800">Pending</span>
      <span className="bg-red-100 text-red-800">Error</span>
    </>
  );
}
```

### 4.3 Dark Mode Support

```tsx
// Using CSS variables for theme switching
const themeStyles = `
  :root {
    --color-background: #ffffff;
    --color-foreground: #111827;
    --color-card: #ffffff;
    --color-border: #e5e7eb;
    --color-muted: #f3f4f6;
  }
  
  .dark {
    --color-background: #0f172a;
    --color-foreground: #f8fafc;
    --color-card: #1e293b;
    --color-border: #334155;
    --color-muted: #1e293b;
  }
`;

// Tailwind dark mode
function ThemeAwareComponent() {
  return (
    <div className="
      bg-white text-gray-900
      dark:bg-slate-900 dark:text-slate-100
    ">
      <div className="
        bg-gray-50 border border-gray-200
        dark:bg-slate-800 dark:border-slate-700
      ">
        Content
      </div>
    </div>
  );
}
```

---

## 5. Figma Collaboration

### 5.1 Design Handoff Checklist

**From Designer to Developer:**
- [ ] All frames/pages named clearly
- [ ] Components use design system library
- [ ] Auto-layout applied consistently
- [ ] Spacing uses 4px/8px grid
- [ ] Typography uses text styles
- [ ] Colors use color styles (not hex values)
- [ ] Icons are components, not images
- [ ] States documented (default, hover, active, disabled)
- [ ] Responsive behavior specified
- [ ] Export settings configured (1x, 2x, 3x, SVG)

### 5.2 Figma Inspection Guide

```markdown
## Figma Dev Mode Workflow

1. **Enable Dev Mode**
   - Press `Shift + D` or click "Dev Mode" toggle
   - See CSS, measurements, and assets

2. **Inspect Elements**
   - Click any element to see properties
   - Copy CSS with `Cmd/Ctrl + Shift + C`
   - View spacing with `Option/Alt + hover`

3. **Export Assets**
   - Select layer/component
   - Click "Export" in right panel
   - Choose format: SVG (icons), PNG (images), PDF (docs)
   - Include 1x, 2x, 3x for raster images

4. **Copy Code**
   - Select component
   - Choose platform: CSS, iOS, Android, React
   - Copy generated code
   - Note: Generated code is a starting point, not final

5. **Variables & Tokens**
   - Check "Local variables" for design tokens
   - Note token names for implementation
   - Match token values to code
```

### 5.3 Design Token Export

```json
{
  "tokens": {
    "colors": {
      "primary": {
        "50": { "value": "#eff6ff", "figma": "color/primary/50" },
        "500": { "value": "#3b82f6", "figma": "color/primary/500" },
        "600": { "value": "#2563eb", "figma": "color/primary/600" }
      }
    },
    "typography": {
      "heading-1": {
        "fontSize": { "value": "2.25rem", "figma": "text/heading-1/fontSize" },
        "fontWeight": { "value": "700", "figma": "text/heading-1/fontWeight" },
        "lineHeight": { "value": "1.2", "figma": "text/heading-1/lineHeight" }
      }
    }
  }
}
```

### 5.4 Communication Templates

```markdown
## Design Review Request Template

**Component:** Button
**Figma Link:** [Design File](https://figma.com/...)
**Changes Made:**
- Updated hover state color
- Added focus ring for accessibility
- Increased padding for touch targets

**Questions:**
1. Should loading state use spinner or text change?
2. What's the minimum width for the button?

---

## Implementation Complete Template

**Component:** Button
**Storybook Link:** [Preview](https://storybook...)
**PR:** #123

**Notes:**
- All 4 states implemented (default, hover, active, disabled)
- Loading state uses spinner with reduced opacity
- Focus ring follows design system specs
- Responsive sizing implemented

**Screenshots:**
[Desktop] [Mobile] [Dark Mode]
```

---

## 6. Spacing and Layout

### 6.1 8-Point Grid System

```typescript
// Base unit: 8px
const spacing = {
  0: '0',
  1: '4px',    // 0.5 unit
  2: '8px',    // 1 unit
  3: '12px',   // 1.5 units
  4: '16px',   // 2 units
  5: '20px',   // 2.5 units
  6: '24px',   // 3 units
  8: '32px',   // 4 units
  10: '40px',  // 5 units
  12: '48px',  // 6 units
  16: '64px',  // 8 units
  20: '80px',  // 10 units
  24: '96px',  // 12 units
};
```

### 6.2 Layout Patterns

```tsx
// Centered container with max-width
function Container({ children }: { children: React.ReactNode }) {
  return (
    <div className="mx-auto px-4 sm:px-6 lg:px-8 max-w-7xl">
      {children}
    </div>
  );
}

// Common page layouts
function PageLayouts() {
  return (
    <>
      {/* Sidebar layout */}
      <div className="flex min-h-screen">
        <aside className="w-64 hidden md:block">Sidebar</aside>
        <main className="flex-1 p-6">Content</main>
      </div>
      
      {/* Split layout */}
      <div className="grid lg:grid-cols-2 gap-8">
        <div>Left content</div>
        <div>Right content</div>
      </div>
      
      {/* Card grid */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6">
        {items.map(item => <Card key={item.id} {...item} />)}
      </div>
    </>
  );
}
```

---

## 7. Best Practices Checklist

### Design System
- [ ] Tokens in code match Figma variables
- [ ] Components follow atomic design (atoms → molecules → organisms)
- [ ] Documentation in Storybook
- [ ] Visual regression tests set up

### Responsive Design
- [ ] Mobile-first CSS
- [ ] Touch targets minimum 44x44px
- [ ] Readable font sizes at all breakpoints
- [ ] Images optimized for each size

### Typography
- [ ] Maximum 2-3 font families
- [ ] Consistent type scale
- [ ] Sufficient line height (1.5 for body)
- [ ] Proper heading hierarchy

### Color
- [ ] WCAG AA contrast compliance
- [ ] Dark mode support
- [ ] Color meaning not conveyed by color alone
- [ ] Consistent color usage

### Collaboration
- [ ] Design review before implementation
- [ ] Prototype testing with users
- [ ] Developer access to Figma
- [ ] Asset export automated if possible

---

*Last updated: 2026-04-09*
