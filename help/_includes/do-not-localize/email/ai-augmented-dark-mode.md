---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how email clients handle dark mode and how to preview default dark mode and define custom dark mode settings in the Journey Optimizer Email Designer.

**Intents:**

* Understand the three cases of email clients: clients not supporting dark mode, clients applying their own dark mode, and clients supporting custom dark mode.
* Preview how the default dark mode will render in most supporting email clients by switching the toggle to Dark mode on top right of the central canvas of the Email Designer.
* Define custom dark mode settings applying to the email you are editing, by editing styling color attributes such as text, backgrounds and button.
* Define a specific image for dark mode by selecting an image, switching to Dark mode using the dedicated toggle in the Settings pane and selecting a different asset.
* Check the dark mode version of your content across device sizes from Switch to live view, and the final dark mode rendering for various email clients with Render email.
* Define an independent dark mode version of each color variant, directly at the theme level, when you use a theme with your email or template content.

**Glossary:**

* **Dark mode:** Allows the supporting email clients and apps to display emails with darker backgrounds and lighter colors for text, buttons and other UI elements.
* **Dark mode view** *(product-specific)*: The Email Designer view you switch to in order to preview the dark mode rendering and define specific custom settings, which are displayed by the supporting email clients when their dark mode is on.
* **Full color invert** *(product-specific)*: The color scheme that the Email Designer dark mode preview applies by default to all elements except images and icons. It detects areas with light and dark elements and inverts them: light backgrounds become dark and dark text becomes light, whereas dark backgrounds become light and light text becomes dark.
* **Custom dark mode:** Specific styling elements of your content that are displayed only when dark mode is enabled in the recipient's email client, provided the email client supports that feature.
* **`@media (prefers-color-scheme: dark)`:** The CSS query that Journey Optimizer uses for the Email Designer custom dark mode styling. It detects if the user's email client is set to dark mode and applies the dark-themed design that was defined in your email.
* **Live view** *(product-specific)*: A generic preview designed to compare how the rendering might look across various device sizes. From this view, the Dark mode toggle on top of the screen previews the dark mode version of your content across the different devices.
* **Simulate content (AEP profiles)** *(product-specific)*: The entry you select from the Simulate content dropdown to check email rendering, before selecting Render email and connecting to your Litmus account.
* **Simulate content** *(product-specific)*: Selected directly, it lets you test content variations with sample input data or AI auto-generation.
* **Email rendering** *(product-specific)*: The option in the Email Designer that shows a simulation that comes as close as possible to the final result for each email client.

**Guardrails:**

* The dark mode final rendering depends on each email client, so results can vary from one to another.
* Some email clients do not support dark mode at all, such as Yahoo!Mail and AOL. Whether you define dark mode custom settings or not in the Email Designer, these email clients never display any dark mode rendering.
* Some email clients systematically apply their own default dark mode for all emails that are received, for example Gmail (Desktop Webmail, iOS, Android, Mobile Webmail), Outlook Windows and Outlook Windows Mail. Colors, backgrounds, images, etc. are automatically adjusted with the dark mode settings specific to the email client, and no external modification is possible.
* With email clients that apply their own default dark mode, custom dark mode settings defined in the Email Designer are overridden with the email client settings: these clients handle dark mode, but your specific dark mode design will not be rendered.
* The main email clients that render custom dark mode with the `@media (prefers-color-scheme: dark)` query are Apple Mail macOS, Apple Mail iOS, Outlook macOS, Outlook.com, Outlook iOS and Outlook Android. With these clients, the specific settings you define in the Email Designer should be displayed.
* With email clients supporting custom dark mode, some restrictions may apply according to each email client. For example, some clients such as Apple Mail 16 (macOS 13) will not generate dark mode if images are present in the email content.
* You cannot change the colors of images and icons in dark mode, but you can define specific assets for dark mode only.
* While simulation closely approximates how emails will appear in dark mode, actual rendering may differ due to variations in email service providers or device-level settings.

**Terminology:**

* Canonical name: Web Content Accessibility Guidelines — Acronym: WCAG — variants: WCAG standards
* Canonical name: Email Designer — variants: Journey Optimizer Email Designer

**FAQ:**

* **Will the custom dark mode settings I define display in every email client?** No. Email clients such as Yahoo!Mail and AOL never display any dark mode rendering, and email clients such as Gmail override custom dark mode settings with their own settings.
* **What does the default dark mode preview of the Email Designer show?** It previews how the default dark mode will render in most supporting email clients, applying the 'full color invert' color scheme to all elements except images and icons.
* **Can I change the colors of images and icons for dark mode?** No, but you can define specific assets for dark mode only: select an image, switch to Dark mode using the dedicated toggle in the Settings pane and select a different asset.
* **How do I see the final dark mode rendering for various email clients?** Select Simulate content, then Simulate content (AEP profiles) from the dropdown, then select Render email and connect to your Litmus account.
* **Which method does the Email Designer use for custom dark mode?** Journey Optimizer uses the `@media (prefers-color-scheme: dark)` CSS query.
* **Can I define dark mode in a theme?** Yes. If you use a theme with your email or template content, you can define an independent dark mode version of each color variant, directly at the theme level.

**Best practices:**

* For optimal results, test your content with the email clients you are targeting.
* Save logos and icons as PNGs with transparent backgrounds to avoid visible white boxes in dark mode.
* Avoid images with hardcoded white or light backgrounds.
* If transparency is not an option, place images on a solid background in your design to prevent awkward color inversions.
* Ensure sufficient contrast between text and background colors for readability in both light and dark modes.
* Avoid relying on background colors alone for critical content. Some clients override background colors in dark mode, so ensure key information is still visible.
* Use color combinations easy to distinguish for people with color blindness.
* Use a midtone palette to ensure contrast against both light and dark backgrounds.
* Use accessible color combinations with high contrast to improve readability and meet Web Content Accessibility Guidelines (WCAG) standards. Use tools like WebAIM's Contrast Checker to verify color contrast.
* Avoid thin fonts, as thin fonts can impact readability. If your brand requires a thin font, bold it in dark mode.
* Skip pure white on pure black, as it can cause eye strain and might be automatically inverted by some email clients.
* Provide accessible fallback styling if dark mode is not supported.
* Use the Email Designer's dark mode preview, which uses inverted color schemes, to spot issues early.
* Use the Email rendering option, which leverages Litmus, to simulate your designs across major email clients (Apple Mail, Gmail, Outlook) and see how colors and images behave in dark mode.

**Related pages:**

* For the Journey Optimizer Email Designer: [Email Designer](/help/using/email/get-started-email-design.md)
* To start from the Design from scratch option and add structures: [Design content from scratch with the Email Designer](/help/using/email/content-from-scratch.md)
* To add content components to your content: [content components](/help/using/email/content-components.md)
* To see a simulation that comes as close as possible to the final result for each email client: [Email rendering](/help/using/content-management/rendering.md)
* To test content variations with sample input data or AI auto-generation: [Learn how to simulate content variations](/help/using/test-approve/simulate-sample-input.md)
* To define dark mode versions of color variants at the theme level: [theme](/help/using/email/apply-email-themes.md)

**Personas:**

* **marketer:** Can switch to the Dark mode preview in the Email Designer and edit styling color attributes such as text, backgrounds and button. Can select an image, switch to Dark mode using the dedicated toggle in the Settings pane and select a different asset. Can select Switch to live view, then the Dark mode toggle on top of the screen, to preview the dark mode version across devices. Can select Simulate content, then Simulate content (AEP profiles), then Render email and connect to a Litmus account to see the final dark mode rendering. The page states that the colors of images and icons cannot be changed, but specific assets can be defined for dark mode only. Where: "Define custom dark mode".

**Onboarding:**

* **Level:** Beginner, Intermediate
* **First minimal step:** On top right of the central canvas, switch the toggle to Dark mode.
* **Success check:** The default dark mode preview displays.
* **Previous:** To add structures to your content before switching the toggle to Dark mode: [structures](/help/using/email/content-from-scratch.md); To add content components to your content before switching the toggle to Dark mode: [content components](/help/using/email/content-components.md)

+++

<!-- ai-section-version: 1 | source-hash: 15f404fc -->
