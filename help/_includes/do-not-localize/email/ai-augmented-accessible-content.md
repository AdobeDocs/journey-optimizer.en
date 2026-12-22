---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page lists best practices for designing accessible emails and landing pages in Adobe Journey Optimizer, covering text readability, alternative text, dark mode, accessibility attributes, and testing in line with WCAG 2.1 level AA.

**Intents:**

* Make text readable with the Styles tab of the Text component, using a proper color contrast and simple fonts.
* Provide alternative text for images with the Image component.
* Refine the size and spacing of content elements with the styling parameters and attributes of the Email Designer Styles pane, and use Switch to live view to check how content might render on various device sizes.
* Verify content accessibility with the Journey Optimizer testing capabilities (preview with test profiles, Email rendering, proofs, content quality validation) and with external tools such as the WebAim contrast checker, the WAVE web accessibility evaluation tool, and screen readers such as NVDA or VoiceOver on iPhone.
* Add the `lang` and `dir` attributes to the content body, add `role="presentation"` to layout tables, and give links descriptive text.
* Provide keyboard navigation and focus support so that people who cannot use a mouse can fully access and interact with content.

**Glossary:**

* **European accessibility act:** A directive designed to enhance the internal market for accessible products and services by eliminating barriers caused by differing national rules across Member States. It states that all digital communications, including emails, newsletters, PDFs, and downloadable content, should be accessible.
* **Email Designer** *(product-specific)*: The Journey Optimizer Email Designer enables marketers to build content both for emails and landing pages.
* **Email rendering** *(product-specific)*: An option that leverages Litmus to simulate your designs across major email clients (Apple Mail, Gmail, Outlook).
* **Dark mode view** *(product-specific)*: An Email Designer view where you can define specific custom settings which will be displayed by the supporting email clients. Dark mode enhances visual accessibility for users with light sensitivity or visual impairments.
* **`lang` attribute:** Indicates the language of the email to assistive technologies, ensuring that words are pronounced correctly.
* **`dir` attribute:** Specifies text direction: left-to-right (ltr) or right-to-left (rtl).
* **Layout table:** A table used only for formatting. By default, screen readers treat every `<table>` as a data table, announcing rows, columns, and structure.
* **`role="presentation"`** (or `role="none"`): Added to layout tables to ensure assistive technologies skip their structure and focus only on the actual content.
* **Flesch Reading Ease test:** A test found in Microsoft Word that calculates how easy your content is to read on a scale of 0-100.

**Guardrails:**

* The live view is a generic preview designed to compare how the rendering might look across various device sizes. The final rendering may vary according to the recipient's email client.
* The Journey Optimizer testing capabilities are not specifically designed to check if your content is fully accessible, but they can provide a first level of verification.

**Terminology:**

* Canonical name: Web Content Accessibility Guidelines — Acronym: WCAG — variants: Web Content Accessibility Guidelines (WCAG)
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: alternative text — variants: alt text
* Do not confuse: "accessibility of your content" (what this page covers) ≠ "accessibility of the Journey Optimizer interface itself"

**FAQ:**

* **Does the Email Designer help comply with the European accessibility act?** Yes. The Email Designer allows you to comply with this directive, based on WCAG 2.1, level AA.
* **What contrast ratio should text have?** At least 4.5:1 between text and background. For large text (≥24px or bold 18px), ensure at least a 3:1 contrast.
* **Can the Journey Optimizer testing capabilities check that content is fully accessible?** They are not specifically designed for that, but they can provide a first level of verification. To check in a more consistent way, use specific external tools such as the WebAim contrast checker, the WAVE web accessibility evaluation tool, or screen readers.
* **How do screen readers skip the structure of a layout table?** Add `role="presentation"` (or `role="none"`) to the layout table.
* **What if an email contains multiple languages?** Assign the appropriate language attributes to specific sections (such as `<table>` or `<td>` blocks) to ensure each part is read correctly.
* **Where are the detailed dark mode best practices?** In the Best practices section of the Manage dark mode content page.

**Examples:**

* Language attribute for French: `<body lang="fr">`. Language and text direction for Arabic: `<body lang="ar" dir="rtl">`.
* For a layout table with `role="presentation"`, the screen readers read "Hello World. Welcome to our newsletter." with no mention of rows, columns, or table. For a data table without it, they read "Table with 2 columns and 3 rows."
* A descriptive link labeled "August release notes" is read "Link, August release notes." A link labeled "Click here" is read "Link, click here." and provides no context out of reading order.

**Best practices:**

* Font selection: use sans-serif fonts like Arial, Verdana, Tahoma, Helvetica, or Open Sans; avoid serif, cursive, or decorative fonts in body content; stick to a limited font set for consistency and fallback (for example: `font-family: Arial, Helvetica, sans-serif;`).
* Font sizing: ensure a minimum font size of 16px for body text and use proper hierarchy for headings.
* Avoid light gray or pastel text on white backgrounds, and do not rely on color alone to convey meaning, but instead use underlines, icons, etc.
* Avoid text in images, do not use all caps in body text, and ensure text can be zoomed up to 200% without breaking layout.
* Optimize your design for mobile and responsive layouts, ensuring buttons are large and properly spaced, and regularly test across devices and screen sizes.
* Alternative text: describe the image's purpose concisely and contextually, avoid redundant phrases like "Image of ...", and use empty alt text for decorative images. For complex images, use a brief alt text plus a longer description elsewhere.
* Readable format: use structured, semantic HTML with proper headings, paragraphs, lists, and tables; ensure content follows a logical left-to-right, top-to-bottom flow; provide alternative formats for PDFs and infographics.
* Content readability: keep sentences to around 20 words or less, use active voice, and avoid slang, jargon, or regional words.
* Dark mode: use transparent PNGs or SVGs, set appropriate meta tags and CSS, provide accessible fallback styling if dark mode is not supported, and test all email content and UI elements in both light and dark modes.
* Always wrap your email body with the appropriate `lang` and `dir` attributes.
* Use `role="presentation"` exclusively for layout tables. For data tables, retain the semantic `<table>` structure so screen readers can correctly announce headers and relationships.
* Edit link labels to make them discernible (visible) and descriptive (clear about purpose). Avoid vague labels like 'here' or 'more'.
* Keyboard focus: ensure all interactive elements (such as buttons, checkboxes, links) have `tabindex="0"` so they are included in the natural tab order, and allow navigation using the Tab and arrow keys, which should visibly highlight the focused element.
* Focus indicators: ensure they meet the WCAG 2.2 focus appearance standards, including a minimum area of 2 CSS pixel thick outline and a contrast ratio of ≥ 3:1 between focused and unfocused state.
* Keyboard activation: ensure checkboxes and buttons respond to the Enter and Space keys; Enter or Space should toggle checkboxes and trigger buttons.

**Related pages:**

* To build content for emails and landing pages: [Email Designer](/help/using/email/content-from-scratch.md)
* For the Text component Styles tab, the Image component and the other components used to structure content: [content components](/help/using/email/content-components.md)
* For the accessibility of the Journey Optimizer interface itself: [Accessibility in Journey Optimizer](/help/using/start/accessibility.md)
* For the styling parameters and attributes of the Styles pane: [Get started with email style](/help/using/email/get-started-email-style.md)
* To update the background: [background](/help/using/email/backgrounds.md)
* To change the margins, padding and alignment: [Adjust vertical alignment & padding](/help/using/email/alignment-and-padding.md)
* To preview content using test profiles: [Preview your content using test profiles](/help/using/content-management/preview.md)
* To simulate designs across major email clients with Litmus: [Email rendering](/help/using/content-management/rendering.md)
* To send proofs before sending to your real audience: [Send proofs using test profiles data](/help/using/content-management/proofs.md)
* To validate content quality: [Brand alignment](/help/using/content-management/brands-score.md)
* To switch to the Dark mode view and for detailed dark mode best practices: [Manage dark mode content](/help/using/email/dark-mode.md)
* To add a link to your content: [add a link](/help/using/email/message-tracking.md)
* To check the accessibility of your content with the Check Content Readiness skill: [Coworker for content management](/help/using/content-management/content-management-coworker-skills.md)

**Personas:**

* **marketer:** Can use the Styles tab of the Text component to ensure text is readable, such as using a proper color contrast and simple fonts. Can use the Image component to provide alternative text for images. Can refine the size and spacing of content elements with the styling parameters and attributes from the Email Designer Styles pane. Can select Switch to live view to check how content might render on various device sizes. The page states that the final rendering may vary according to the recipient's email client. Where: "Intents".

**Onboarding:**

* **Level:** Beginner, Intermediate
* **First minimal step:** Use the Styles tab of the Text component to ensure your text is readable, such as using a proper color contrast and simple fonts.

+++

<!-- ai-section-version: 1 | source-hash: 5ec03f7c -->
