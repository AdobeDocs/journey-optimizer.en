---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to create themes in the Email Designer, apply them to email content and content templates, use them in fragments, and convert a manually styled template into a theme-compatible content.

**Intents:**

* Create a theme, or edit a custom theme, from a content template, with color variants, dark mode, text settings and spacing.
* Apply an Adobe theme or a custom theme to an email or a content template, and switch between its color variants.
* Apply a specific color variant to one structure component.
* Unlock the style of a component to override some of its theme styling elements.
* Create a fragment compatible with themes and associate compatible themes with it.
* Generate a theme from the content of a template created with manual styling.

**Glossary:**

* **Theme** *(product-specific)*: Reusable custom styling, added on top of the standard templates, that fits a specific brand and design language. Themes are listed in the Adobe themes and My themes tabs.
* **Use Themes** *(product-specific)*: The option to select when designing a new content from scratch or a visual fragment, to start with a predefined styling theme.
* **Manual Styling mode** *(product-specific)*: The alternative to Use Themes when designing a new content from scratch or a visual fragment.
* **Compatibility mode** *(product-specific)*: The mode you are in when using a content created in HTML.
* **Color variant** *(product-specific)*: A variant of a theme with its own color palette and nuance controls, created with Add variant in the Colors tab.
* **Dark mode version** *(product-specific)*: The version of a theme used when the message is displayed in supported dark mode email clients. It is available when Enable dark mode is turned on for the theme.
* **Unlocked style** *(product-specific)*: A component style unlocked with the dedicated icon in the Styles tab. The theme is still applied to the component, but you can override its styling elements.
* **Compatible themes** *(product-specific)*: The themes selected for a fragment with Select themes, from the Adobe themes and My themes tabs.
* **Generate theme from content** *(product-specific)*: The button available from the Themes icon on the right rail when editing an email content template. Journey Optimizer detects the styling elements and consolidates them into a new theme.

**Guardrails:**

* If you choose the Manual Styling mode, you will not be able to apply any themes unless you reset your email.
* Fragments are not cross-compatible between the Use Themes and Manual Styling modes. Themed fragments are not available in email contents created without using themes.
* To leverage a fragment in a themed content, the fragment must have been created itself using themes.
* If the email theme does not match one of the themes associated with the fragment, the fragment insertion is blocked.
* You cannot directly apply themes to a content created in HTML.
* You can select up to five compatible themes for a fragment (hard limit), from both the Adobe themes and My themes tabs. The Adobe default theme cannot be removed, so you can select up to four additional custom themes.
* Only email templates can be converted to be compatible with themes. Individual emails cannot be converted; you must save your content as a template first.
* The Edit theme button is available when a theme is selected in a content template. It is not available when using themes in email contents.
* A specific color variant can be applied to a structure component, not to content components.
* To delete a color variant, you must be in light mode. Deleting a variant is not possible while in dark mode view.
* Many email clients do not support custom web fonts (including Google fonts). Gmail and Yahoo! do not load external web fonts and fall back to system fonts, regardless of the font family specified in your HTML/CSS. The only Google fonts supported by Gmail are Roboto and Google Sans.
* Email clients that support web fonts include Apple Mail, iOS Mail, Android Mail, Thunderbird, and Outlook for macOS.

**Prerequisites and permissions:**

* Themes are in Limited Availability. Contact your Adobe representative to gain access.

**Terminology:**

* Canonical name: theme — kinds named on the page: Adobe themes (Adobe themes tab) and custom themes (My themes tab).
* Do not confuse: "Use Themes" mode ≠ "Manual Styling" mode.
* Do not confuse: "Adobe themes" tab ≠ "My themes" tab (My themes lists the themes that you created and saved).
* Do not confuse: "structure component" ≠ "content component".

**FAQ:**

* **Can I switch themes after building my email?** Yes. You can switch themes at any time. The email content remains unchanged, but the styles are updated to reflect the new theme.
* **What happens to an unlocked style when I change themes?** The new theme is only applied to the styling elements that were not overridden.
* **Why is my fragment insertion blocked?** The theme of the email does not match a theme that you have defined for this fragment. Make sure you are applying a theme that you have defined for this fragment.
* **Can I apply themes to imported HTML content?** Not directly. Save the imported content as a new template, convert this template into a theme-compatible content, then use this template to create your email content.
* **Do color edits in dark mode also change light mode?** No. Color edits in dark mode preview apply only to the dark mode version. Non-color settings, such as spacing, padding and font size, are shared with light mode and are also applied there.
* **Which theme is applied when I select a built-in email template?** A default theme specific to each template is automatically applied.

**Examples:**

* Structure color variant: the first color variant of the current theme is applied to the whole email content, and the third color variant is applied to one selected structure, so the body and viewport background colors of that structure differ from the rest of the content.
* Unlocked style: you unlock a text component and change its font color from black to red. If you change themes, the font color stays red for that component, but its background color changes with the new theme.

**Best practices:**

* When using custom web fonts in your themes, always define appropriate fallback fonts in your theme to ensure readability across all email clients.
* The dark mode preview is a simulation: send a proof to verify the exact rendering in email clients that support custom dark mode.

**Related pages:**

* For more on fragments, which are not cross-compatible between the Use Themes and Manual Styling modes: [Fragments](/help/using/content-management/fragments.md)
* For content created in HTML, or to convert imported HTML content: [compatibility mode](/help/using/email/existing-content.md)
* To create a content template, or save imported content as a new template: [content template](/help/using/content-management/create-content-templates.md)
* To share an exported theme across sandboxes: [share it across sandboxes](/help/using/configuration/copy-objects-to-sandbox.md)
* For more on dark mode and its guardrails: [Learn more on dark mode](/help/using/email/dark-mode.md)
* To add an email to a journey or campaign: [add an email](/help/using/email/create-email.md)
* To edit the email body: [edit the email body](/help/using/email/get-started-email-design.md)
* To start from a built-in template, which applies its own default theme: [email template](/help/using/email/use-email-templates.md)
* To design a new content from scratch with Use Themes: [new content from scratch](/help/using/email/content-from-scratch.md)
* To compare fragments, templates, and themes: [Choose between fragments, templates, and themes](/help/using/email/fragments-templates-themes.md)

**Personas:**

* **marketer:** Can create a theme from a content template, with color variants, dark mode, text settings and spacing, and save it in the My themes tab. Can apply an Adobe theme or a custom theme to an email or a content template, and switch between its color variants. Can unlock a component style, create a fragment compatible with themes, and generate a theme from the content of a template. The page states that you can select up to five compatible themes for a fragment. Where: "Apply themes to your email content".

**Onboarding:**

* **Level:** Beginner, Intermediate
* **First minimal step:** Create a new content template and select the Create or edit themes option.
* **Success check:** After you select Save, the theme is displayed in the My themes tab.
* **Previous:** To get started with a theme, create a new content template: [content template](/help/using/content-management/create-content-templates.md)

+++

<!-- ai-section-version: 2 | source-hash: a207e382 -->
