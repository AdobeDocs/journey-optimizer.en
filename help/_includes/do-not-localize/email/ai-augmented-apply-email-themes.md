---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Themes let you create, apply, and reuse brand-consistent styling in the Email Designer on top of your email content, content templates and fragments.

**Intents:**

* Create a theme from a content template with the Create or edit themes option, or edit a custom theme from the My themes tab.
* Define a theme's name, default viewport width, colors, color variants, dark mode, text settings, spacing, buttons, dividers, image formatting and grid layout spacing.
* Export a theme from the General settings tab to share it across sandboxes.
* Apply a default or custom theme to an email or a content template from the Themes button on the right rail of the Email Designer.
* Use a different color variant for one structure component with the Use specific theme's variant option in the Styles tab.
* Create a fragment compatible with themes and select the themes to preview it with Select themes.
* Convert a content template created with manual styling into theme-compatible content with Generate theme from content.

**Glossary:**

* **Theme** *(product-specific)*: Custom styling that fits a specific brand and design language, added on top of the standard templates; with themes, non-technical users can create reusable content.
* **Use Themes** *(product-specific)*: The mode selected when designing a new content from scratch or a visual fragment to start with a predefined styling theme; the other mode is Manual Styling.
* **Color variant** *(product-specific)*: One of the multiple color versions of a theme, each with its own color palette and nuance controls.
* **Dark mode version** *(product-specific)*: When Enable dark mode is turned on, the dark mode view is available for all the theme's color variants; color edits in dark mode preview apply only to the dark mode version, while non-color settings (such as spacing, padding, font size) are shared with light mode and are also applied there.
* **Unlocking styles** *(product-specific)*: Unlocking the style of a selected component with the dedicated icon in the Styles tab; the selected theme is still applied to that component, but you can override its styling elements, and a new theme is only applied to the styling elements that were not overridden.
* **Generate theme from content** *(product-specific)*: In the Themes panel of an email content template, it opens the Create a theme window, where Journey Optimizer automatically detects the styling elements and consolidates them into a new theme.
* **My themes** *(product-specific)*: The tab where a theme you save is displayed for future use.

**Guardrails:**

* If you choose the Manual Styling mode, you cannot apply any themes unless you reset your email (for a fragment, unless you reset your fragment design).
* Fragments are not cross-compatible between the Use Themes and Manual Styling modes: themed fragments are not available in email contents created without using themes, and a fragment used in themed content must have been created itself using themes. Otherwise, you cannot use this fragment in your themed content.
* Content created in HTML is in compatibility mode, and you cannot directly apply themes to this content. To apply themes, you must first save the imported content as a new template, then convert this template into theme-compatible content. You can also still convert your imported HTML content.
* Only email templates can be converted to be compatible with themes. Individual emails cannot be converted; you must save your content as a template first.
* When using custom web fonts (including Google fonts) in your themes, many email clients do not support them. Always define appropriate fallback fonts in your theme to ensure readability across all email clients.
* Gmail and Yahoo! do not load external web fonts and fall back to system fonts, regardless of the font family specified in your HTML/CSS.
* The only Google fonts supported by Gmail are Roboto and Google Sans.
* Email clients that support web fonts include Apple Mail, iOS Mail, Android Mail, Thunderbird, and Outlook for macOS.
* For a fragment, you can select up to five compatible themes from both the Adobe themes and My themes tabs (hard limit, enforced for compatibility and performance reasons). The Adobe default theme cannot be removed, so you can select up to four additional custom themes.
* The dark mode preview is a simulation and may not exactly match the final result. Send a proof to verify the exact rendering in email clients that support custom dark mode.
* To delete a color variant, you must be in light mode. Deleting a variant is not possible while in dark mode view.
* The Edit theme button, available when a theme is selected in a content template, is not available when using themes in email contents.
* Choosing a specific color variant for a structure component cannot be performed on content components.

**Prerequisites and permissions:**

* Themes are in Limited Availability. Contact your Adobe representative to gain access.

**Terminology:**

* Canonical name: Theme — variants: styling theme
* Canonical name: Color variant — variants: variant, theme's variant

**FAQ:**

* **Can I apply a theme after choosing the Manual Styling mode?** No. You cannot apply any themes unless you reset your email.
* **Does switching themes change my email content?** No. You can switch themes at any time; the email content remains unchanged, but the styles are updated to reflect the new theme.
* **How many themes can I select for a fragment?** Up to five compatible themes. The Adobe default theme cannot be removed, so you can select up to four additional custom themes.
* **Can I convert an individual email to be compatible with themes?** No. Only email templates can be converted; you must save your content as a template first.
* **Do color edits in dark mode preview change the light mode version?** No. Color changes apply only to the dark mode version, but non-color settings (such as spacing, padding, font size) are also applied to light mode.
* **What happens to an unlocked component when I change themes?** The new theme is only applied to the styling elements that were not overridden.

**Examples:**

* Unlocking styles: if you unlock a text component, you can change the font color from black to red. If you change themes, the font color is still red for that component, but the background color for this component changes with the new theme.
* Structure color variant: the first color variant of the current theme is applied to the whole email content, but the third color variant is applied to the selected structure, so the body and viewport background colors for that structure are different from the rest of the content.

**Related pages:**

* To learn about fragments: [Fragments](/help/using/content-management/fragments.md)
* For content created in HTML: [compatibility mode](/help/using/email/existing-content.md)
* To save imported content as a template: [as a new template](/help/using/content-management/create-content-templates.md)
* To share a theme across sandboxes: [share it across sandboxes](/help/using/configuration/copy-objects-to-sandbox.md)
* For dark mode: [Learn more on dark mode](/help/using/email/dark-mode.md)
* To add an email to a journey or campaign: [add an email](/help/using/email/create-email.md)
* To edit the email body: [edit the email body](/help/using/email/get-started-email-design.md)
* To use a built-in email template: [email template](/help/using/email/use-email-templates.md)
* To design a new content from scratch: [new content from scratch](/help/using/email/content-from-scratch.md)
* To create a visual fragment: [Create a fragment](/help/using/content-management/create-fragments.md)

**Personas:**

* **marketer:** Can create a theme with the Create or edit themes option of a content template, and define colors, color variants, dark mode and text settings. Can apply a default or custom theme to an email or content template with the Themes button on the Email Designer right rail. Can create a fragment compatible with themes and select up to five compatible themes for it from the Adobe themes and My themes tabs. Can convert an email content template created using manual styling into theme-compatible content with Generate theme from content. The page states that if you choose the Manual Styling mode, you will not be able to apply any themes unless you reset your email. Where: "Intents".

**Onboarding:**

* **Level:** Beginner, Intermediate
* **First minimal step:** Create a new content template and select the Create or edit themes option.
* **Success check:** After you save the theme, it is displayed in the My themes tab.
* **Previous:** To get started with a theme, create a new content template first: [content template](/help/using/content-management/create-content-templates.md)

+++

<!-- ai-section-version: 1 | source-hash: f44a9b92 -->
