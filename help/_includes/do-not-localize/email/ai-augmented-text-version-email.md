---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The page explains how to use the default plain text version of an email, which the Email Designer generates and synchronizes with the HTML version, or create a custom plain text version, and when each approach works best.

**Intents:**

* Access the default text version of an email by selecting the Plain text icon from the email content.
* Create a custom plain text version by using the Sync with HTML toggle to disable synchronization, selecting the check mark to confirm, and editing the plain text content.
* Decide whether to use a custom plain text version (sync disabled) or auto-sync (default) for an email.
* Test the plain text version in Plain text view in the Email Designer and by sending test emails to text-only email clients.

**Glossary:**

* Plain text version *(product-specific)*: The text version of the email body, used when HTML content cannot be displayed. By default, the Email Designer creates it, including personalization fields, and it is automatically generated and synchronized with the HTML version of the content.
* Sync with HTML *(product-specific)*: The toggle used to disable synchronization between the plain text version and the HTML version of the email.
* Auto-sync: The default approach, in which the plain text version stays synchronized with the HTML version.
* Custom plain text version: A plain text version with content different from the HTML version, edited after synchronization is disabled.

**Guardrails:**

* The automatic generation and synchronization of the plain text version do not apply to Code your own: in that mode, you must manage the plain text version manually.
* When synchronization is disabled, changes made in Plain text view are not reflected in HTML view.
* If the Sync with HTML option is re-enabled after the plain text content is updated, the changes are lost and replaced with text content generated from the HTML version.

**Terminology:**

* Canonical name: Plain text version — variants: text version, plain text
* Canonical name: Custom plain text version — variants: custom text version, custom plain text (disable sync)
* Canonical name: Auto-sync — variants: sync, synchronization

**FAQ:**

* **Will personalization fields work in plain text?** Yes, personalization fields like `{{profile.firstName}}` work identically in both HTML and plain text versions.
* **How do I test my plain text version?** Select the Plain text icon in the Email Designer, and send test emails to text-only email clients like old versions of Pine or basic mobile email apps.
* **What happens if I forget to create a plain text version?** The system automatically generates a plain text version from your HTML, which may not be optimally formatted but will ensure delivery to text-only clients.
* **Why does Outlook show the HTML version and not my plain text version?** Both versions are sent in the same message, and the email client decides which one to display. Outlook displays the HTML version when both are present. The plain text version is shown only by clients or users that do not display HTML.
* **Can I use different personalization in HTML and plain text?** Yes, once you disable sync, you can customize each version independently, including using different personalization fields or content.
* **Can I include links in plain text emails?** Yes. Include full URLs (for example https://example.com/page) and most email clients will automatically make them clickable.
* **Should I include images in plain text?** No, plain text does not support images. Instead, describe what the image shows or provide a link to view it online.

**Examples:**

* Marketing newsletter with complex layout (multi-column newsletter with images, styled buttons, and color-coded sections): use custom plain text (disable sync), to restructure the content into a linear, easy-to-scan format with clear section headers and properly formatted links.
* Transactional order confirmation (order number, items, prices, shipping details): use auto-sync. Order confirmations have a simple, linear structure that translates naturally from HTML to plain text.
* Event invitation with rich media (background images, embedded videos, and interactive elements): use custom plain text (disable sync), to provide clear event details, speaker information, and direct registration links in a well-organized format that works without visual elements.
* Product catalog emails, where the HTML shows a grid of products with images, prices, and buy buttons: the custom plain text version is a structured list with clear product names, prices, and direct links.
* Welcome email series, with a branded welcome email that has a company logo and styled formatting: the custom plain text version uses ASCII art or text formatting to create visual hierarchy.
* Survey or feedback request, where the HTML includes styled buttons and form elements: the custom plain text version provides clear text links with instructions.

**Best practices:**

* It is recommended to create a text version of your email body.
* From a security standpoint, offering a plain text version is important because HTML emails can carry risks such as malicious scripts, tracking pixels, or phishing attempts. Providing both versions lets recipients choose the format that fits their security and privacy requirements.
* Use custom plain text (disable sync) when the HTML email includes multi-column layouts, tables, or complex CSS that do not translate well to plain text.
* Use custom plain text (disable sync) when the email relies heavily on images and you want to provide descriptive text alternatives for image-disabled clients.
* Use custom plain text (disable sync) when you want to provide a simplified or reorganized message structure optimized for plain text readers.
* Use custom plain text (disable sync) when you need specific plain text formatting to meet accessibility standards.
* Use custom plain text (disable sync) when the audience includes users on older email clients (for example Outlook 2003, text-only mobile clients) that need specially formatted content.
* Use custom plain text (disable sync) when you want to include specific plain-text formatting like ASCII art, tables, or specific line breaks.
* Use auto-sync (default) when the HTML email has a simple, linear structure that translates well to plain text.
* Use auto-sync (default) when you want to maintain exact consistency between HTML and plain text versions.
* Use auto-sync (default) when you regularly update email content and want to avoid manual duplication.
* Use auto-sync (default) when your personalization fields function properly in both formats.
* Use auto-sync (default) when you need to quickly launch emails without additional plain text customization.

**Personas:**

* **marketer:** Can access the default text version of an email by selecting the Plain text icon from the email content. Can use the Sync with HTML toggle to disable synchronization, select the check mark to confirm, and then edit the custom plain text version. The page states that when synchronization is disabled, changes made in Plain text view are not reflected in HTML view. Where: "Use a custom text version".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** From your email, select the Plain text icon.

+++

<!-- ai-section-version: 1 | source-hash: 9779369c -->
