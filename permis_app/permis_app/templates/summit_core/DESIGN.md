# Design System Specification: The Cognitive Sanctuary

## 1. Overview & Creative North Star
The "Creative North Star" for this design system is **The Cognitive Sanctuary**. 

In the high-stakes environment of online examinations, the UI must transition from being a mere tool to becoming an invisible facilitator of focus. We are moving beyond the "generic dashboard" aesthetic by blending the structural rigor of **Stripe** with the spatial breathing room of **Notion**. 

This system rejects the cluttered, line-heavy density of traditional EdTech. Instead, it utilizes **Intentional Asymmetry**—where large areas of negative space are balanced by high-density data clusters—and **Tonal Depth** to guide the user's eye. We are building a digital environment that feels as authoritative as a university hall and as fluid as a modern SaaS powerhouse.

---

## 2. Colors & Surface Philosophy
The palette is rooted in a "Tech Blue" foundation, but its sophistication comes from how we layer neutrals to create a sense of physical space.

### The "No-Line" Rule
**Prohibit 1px solid borders for sectioning content.** Traditional borders create visual noise that distracts the examinee. Instead, boundaries must be defined solely through:
*   **Background Shifts:** Use `surface-container-low` for the main canvas and `surface-container-lowest` (Pure White) for active cards.
*   **Tonal Transitions:** Define the sidebar or navigation rail by moving from `surface` to `surface-container-high`.

### Surface Hierarchy & Nesting
Treat the interface as a series of stacked sheets of fine, semi-translucent paper.
*   **Base Layer:** `surface` (#f8f9ff) - The infinite canvas.
*   **Section Layer:** `surface-container-low` (#eff4ff) - Used to group large content areas.
*   **Action Layer:** `surface-container-lowest` (#ffffff) - Reserved for the most critical interactive elements (e.g., the current question card).

### The Glass & Gradient Rule
To achieve a "Signature" look, apply **Glassmorphism** to floating navigation elements and modals. 
*   **Glass Specs:** `surface_container_lowest` at 80% opacity with a 24px backdrop-blur.
*   **Signature Gradients:** For primary CTAs and progress indicators, use a subtle linear gradient: `primary` (#004bca) to `primary_container` (#0061ff). This prevents the "flat" look and adds a premium, energetic vibrance.

---

## 3. Typography: Editorial Authority
We use **Inter** not just for legibility, but as a brand signifier. The hierarchy is designed to feel like a high-end publication.

*   **Display Scales (`display-lg` to `display-sm`):** Reserved for "Moment of Truth" screens—exam start, completion, or high-level analytics. Use `-0.02em` letter spacing for a tighter, more "designed" feel.
*   **Headline & Title:** Use `headline-sm` for question titles to ensure they command the page without overwhelming the body text.
*   **The Label System:** `label-md` and `label-sm` should be used with `600` weight and `0.05em` tracking (letter spacing). This creates a "UI-as-Apparatus" look, making metadata feel like precision instruments.
*   **Body Text:** `body-lg` is the workhorse. Ensure a line height of `1.6` for long-form questions to maximize readability under stress.

---

## 4. Elevation & Depth
Traditional drop shadows are forbidden. We use **Ambient Tonal Layering** to convey importance.

*   **The Layering Principle:** Depth is achieved by stacking. A `surface-container-lowest` card sitting on a `surface-container-low` background provides enough contrast to be "elevated" without a single pixel of shadow.
*   **Ambient Shadows:** Where a floating effect is vital (e.g., a "Finish Exam" pop-over), use a shadow with a 40px blur, 0% spread, and 6% opacity. The shadow color must be tinted with the `on-surface` (#0f1c2d) hex to feel like natural light, never pure black.
*   **The Ghost Border:** If a container requires more definition for accessibility, use a "Ghost Border": `outline-variant` (#c2c6d9) at **15% opacity**. It should be felt, not seen.

---

## 5. Components

### Buttons
*   **Primary:** Gradient of `primary` to `primary_container`. White text. Border-radius: `md` (12px). Use for "Next Question" or "Submit."
*   **Secondary:** `surface-container-high` background with `on-secondary-container` text. Subtle and integrated.
*   **Tertiary:** No background. `primary` text. High-density for utility actions like "Flag for Review."

### Cards (The "Examination Block")
*   **Constraint:** Zero borders. 
*   **Style:** `surface-container-lowest` background. 12px (`md`) or 16px (`lg`) corner radius. 
*   **Padding:** Use generous, asymmetric padding (e.g., 32px top/bottom, 40px sides) to create an editorial feel.

### Input Fields
*   **Resting State:** `surface-container-low` background. No border.
*   **Focus State:** A 2px "Ghost Border" of `primary` at 40% opacity and a subtle `primary_fixed` glow.
*   **Typography:** Labels use `label-md` in `on-surface-variant`.

### Special Examination Components
*   **The Progress Ribbon:** A thin, 4px line at the very top of the viewport using the `primary` blue. It acts as a non-intrusive constant.
*   **The Question Navigator:** A grid of `surface-container-highest` chips. When a question is "Completed," the chip transitions to `primary_fixed` with `on-primary-fixed` text.
*   **The Timer Widget:** A glassmorphic blur container floating in the top-right. Use `tertiary` (#9d3000) only when the time is below 5 minutes to create a "soft" alert state.

---

## 6. Do’s and Don’ts

### Do:
*   **Embrace Negative Space:** If a screen feels "empty," it is likely working. Let the examinee breathe.
*   **Use Soft Gradients:** Apply subtle vertical gradients to large backgrounds to mimic the way light hits a real-world surface.
*   **Maintain 12px Radius:** Use the `md` rounding scale for all primary containers to maintain a friendly, modern approachable feel.

### Don't:
*   **Don't use 100% Opaque Borders:** Never use a solid grey line to separate questions or menu items. Use vertical white space or a subtle background color shift.
*   **Don't use Harsh Shadows:** Avoid "standard" CSS drop shadows. They look "cheap" and break the sanctuary atmosphere.
*   **Don't Overuse Blue:** `primary` blue is for actions and progress. If the screen is too blue, the user will lose the "high-contrast" benefit of the call-to-action buttons. Use `surface` tones for 90% of the UI.