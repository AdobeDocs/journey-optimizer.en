---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to access the Email Designer, the email content model, the key steps to design email content, and the email design best practices and known rendering limitations to keep in mind.

**Intents:**

* Know where designing content fits in the email workflow: it is the second step, after you create the email in a journey or a campaign and before you check and send it.
* Understand the email content model: subject line, sender information, body content, personalization, and templates and fragments.
* Access the Email Designer by going through the Edit content screen from the journey or campaign configuration screen.
* Design an email from scratch, by coding or pasting raw HTML, by importing existing HTML content from a file or a .zip folder, by converting image designs to HTML templates, or by selecting an existing content from a list of built-in or custom templates.
* Enrich emails with Adobe Experience Manager Assets Essentials and Adobe Stock photos, and create personalized and dynamic messages based on profile attributes.
* Verify email content with automated content checks before sending, and validate content quality to identify potential issues with readability, content cohesiveness, and effectiveness.
* Export email content to save on your computer a zip file that includes your HTML and assets.
* Check and send your email once your content is ready.
* Design emails that render consistently, including when recipients forward them or open them in Gmail Web, Outlook Web or Outlook.

**Glossary:**

* **Email Designer** *(product-specific)*: The interface where you design your email content in Journey Optimizer.
* **Automated content checks** *(product-specific)*: Checks of the email content that catch HTML and CSS issues, such as unsupported tags, empty divs, and size limit violations, directly in the authoring panel, before sending.
* **Email alerts** *(product-specific)*: Alerts that the system displays as it checks key settings while you design: warnings (recommendations and best practices) and errors (blocking issues that prevent testing or activation).
* **Content quality validation** *(product-specific)*: Validation of the content quality that identifies potential issues with readability, content cohesiveness, and effectiveness.
* **Image to HTML converter** *(product-specific)*: The AI-powered converter that transforms static images into editable email templates.
* **Email content model** *(product-specific)*: The parts of an email in Adobe Journey Optimizer: a subject line, sender information, and body content, plus personalization and templates and fragments.
* **Subject line**: The text displayed as the subject of the email.
* **Sender information**: The sender name and email address shown to recipients. These values come from the email configuration you select.
* **Body content**: The message recipients receive, including text, images, links, and other content you add in the Email Designer.
* **Personalization**: Dynamic values or content that adapt supported parts of the email for each recipient.
* **Templates and fragments**: Reusable starting designs and content blocks that help you create and maintain email content.

**Guardrails:**

* A subject line is required and cannot contain line breaks.
* Templates and fragments are optional authoring tools, not required elements of every email.
* Recipients may forward emails, which can sometimes cause issues with the email's rendering, particularly when using CSS classes that may not be supported by the email provider used for forwarding (for example, the "is-desktop-hidden" CSS class used to hide an image on mobile devices).
* Email rendering may differ when recipients open Gmail or Outlook via a mobile web browser (for example, Chrome on a phone): the browser renders the full desktop webmail UI first, placing the email two layers deep, beyond the reach of any responsive CSS or media queries. This is a known limitation of mobile webmail environments and is not specific to Journey Optimizer.
* When Gmail is opened via a mobile web browser, Gmail Web additionally strips CSS `<style>` blocks and wraps email content in its own `<div>`, which can override your styles and create alignment conflicts.
* For Gmail Web and Outlook Web accessed via a mobile browser, typical symptoms include text alignment shifting (left-aligned text appearing centered), extra white separator lines between content sections, and an overall layout that differs from the template design.
* The mobile web browser rendering issues only occur in Gmail Web and Outlook Web when accessed via a mobile browser. Outlook and Gmail native mobile apps, as well as all desktop clients, are not affected.

**Prerequisites and permissions:**

* To access the Email Designer and start designing your email content, you must first create an email in a journey or a campaign.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer

**FAQ:**

* **What are the parts of an email?** A subject line, sender information, and body content. You can also personalize supported content and use templates or fragments.
* **Can I change the sender information for an email?** The sender information comes from the email configuration you select. You can override the sender name and the email prefix at the email action level.
* **What comes after designing the content?** Check and send your email.
* **What must I do before I can access the Email Designer?** You must first create an email in a journey or a campaign.
* **How can I design my email in the Email Designer?** You can design it from scratch, code or paste raw HTML, import existing HTML content from a file or a .zip folder, convert image designs to HTML templates, or select an existing content from a list of built-in or custom templates.
* **How can I code my own email content?** You can code or paste raw HTML directly in the Email Designer. In a campaign, you can also select the Code Editor button from the Edit content screen.
* **What do automated content checks catch?** They catch HTML and CSS issues, such as unsupported tags, empty divs, and size limit violations, directly in the authoring panel, before sending.
* **What does Export HTML save?** It saves on your computer a zip file that includes your HTML and assets, for validation or for later use.
* **Why can my email render differently in Gmail or Outlook on a mobile web browser?** The browser renders the full desktop webmail UI first, placing the email two layers deep, beyond the reach of any responsive CSS or media queries. This is a known limitation of mobile webmail environments.

**Troubleshooting:**

* **Duplicated content, invisible elements, or unexpected spacing in the delivered message:** Browser extensions that modify web pages, such as Grammarly or WalkMe, can inject HTML, CSS, or JavaScript into the Email Designer, and that content can be saved with the email. Author emails in a browser profile without such extensions, or disable them for experience.adobe.com.

**Best practices:**

* To minimize rendering issues when recipients forward emails, Adobe recommends keeping your email design structure as simple as possible, trying to use a single design that works well for both desktop and mobile devices, and avoiding complex CSS classes or other design elements that may not be fully supported by all email clients.
* For emails opened in Gmail or Outlook via a mobile web browser, where CSS handling differs significantly from native apps, simple, table-based layouts with fully inlined styles are the safest choice. Avoid relying on media queries or `<style>` blocks for critical layout properties such as text alignment.
* Recommended in the email design best practices table: static, table-based layouts for structure; HTML tables and nested tables for layout consistency; template widths between 600px and 800px; simple, inline CSS for styling; web-safe fonts for universal compatibility.
* Use with care, according to the email design best practices table: background images (may not appear on certain email platforms), custom web fonts (lack universal support), wide layouts (can display poorly on smaller screens), image maps (offer limited functionality), and embedded CSS (sometimes removed during email delivery).
* Not recommended in the email design best practices table: JavaScript (generally unsupported in email environments), `<iframe>` tags (blocked on most platforms), Flash (outdated and no longer supported), embedded audio (often fails to play), embedded video (incompatible with many email platforms), forms (do not work within emails), and `<div>` layering (can lead to rendering issues).
* The European accessibility act states that all digital communications should be accessible. In addition to the email design best practices, make sure you also follow the guidelines specific to building accessible content with the Email Designer.
* In Outlook, use even numbers for padding, font sizes, and widths. Outlook converts pixels to points internally, which can introduce uneven spacing and unwanted white lines when odd numbers are used.
* In Outlook, set table widths in pixels, not percentages, because percentage-based widths can break the layout. Apply width values directly in the style attribute of each table.
* For Outlook, always set image widths using the `width` attribute. Outlook ignores CSS `width` and `height` properties on images and falls back to the file's native dimensions if no HTML attribute is present.
* For Outlook, set the width of images with personalized URLs yourself, in the image properties. The Email Designer cannot measure an image that is resolved only at send time, so Outlook for Windows can display it much smaller than intended. To avoid repeating this step, save the image in a visual fragment.
* For Outlook, include Alt text on all images. This prevents display and security issues when images are blocked.
* For Outlook, apply borders to table cells, not to the table element itself. If a border is not rendering as expected, move it from the `<table>` to the `<td>`.
* For Outlook, avoid rounded corners. CSS `border-radius` is not reliably supported in Outlook, and square corners are the safe default.
* For Outlook, test with the default components before you add custom code. A generic selector in a custom style tag, such as `p` with `margin: 0 !important`, can make Outlook render the email incorrectly, for example by showing mobile-only content. Custom components can also give inconsistent Outlook output.

**Related pages:**

* To create an email in a journey or a campaign and define its content from the Edit content screen: [create an email](/help/using/email/create-email.md)
* To override the sender name and the email prefix at the email action level: [create an email](/help/using/email/create-email.md)
* To check and send your email: [create an email](/help/using/email/create-email.md)
* To design your email content from scratch: [Design content from scratch in Journey Optimizer](/help/using/email/content-from-scratch.md)
* To enrich emails with assets and build and manage your own assets database: [Use Assets in Journey Optimizer](/help/using/integrations/assets.md)
* To find Adobe Stock photos for your email content: [Work with Adobe Stock images](/help/using/integrations/stock.md)
* To create personalized messages based on profile attributes: [personalization](/help/using/personalization/personalize.md)
* To create dynamic messages: [dynamic content](/help/using/personalization/get-started-dynamic-content.md)
* To code your own content: [Code your own email content](/help/using/email/code-content.md)
* To import an email content from a file or a .zip folder: [Import your email content](/help/using/email/existing-content.md)
* To transform static images into editable email templates: [Convert images to email content templates](/help/using/content-management/image-to-html.md)
* To work with email templates: [Work with email templates](/help/using/email/use-email-templates.md)
* To verify your email content with automated content checks: [Content checks in the Email Designer](/help/using/email/content-check.md)
* To validate content quality: [Learn more about content quality validation](/help/using/content-management/brands-score.md)
* To follow the guidelines for building accessible content with the Email Designer: [Design accessible content](/help/using/email/accessible-content.md)
* For guardrails specific to the Advanced HTML editor: [Advanced HTML editor](/help/using/email/email-expert-mode.md)
* For dark mode guardrails and design considerations, including media queries and Outlook.com-specific image swap techniques: [Dark mode](/help/using/email/dark-mode.md)
* For guardrails specific to the Enhanced email authoring experience: [Enhanced email authoring experience](/help/using/email/apply-email-themes.md)
* For guardrails specific to custom CSS with imported content: [Custom CSS with imported content](/help/using/email/custom-css.md)
* To avoid repeating the step of setting the width of images with personalized URLs: [visual fragment](/help/using/email/use-visual-fragments.md)
* To generate email content for your journeys, then edit it in the Email Designer, with the Channel Content Create skill: [Coworker for journeys](/help/using/building-journeys/journeys-coworker-skills.md)

**Personas:**

* **marketer:** Can access the Email Designer by going through the Edit content screen from the journey or campaign configuration screen. Can design an email from scratch, code or paste raw HTML, or import existing HTML content from a file or a .zip folder. Can convert image designs to HTML templates with the AI-powered image to HTML converter, or select an existing content from built-in or custom templates. Can verify the email content with automated content checks before sending. Can validate content quality to identify potential issues with readability, content cohesiveness, and effectiveness. Can select Export HTML to save a zip file that includes the HTML and assets, for validation or for later use. The page states that an email must first be created in a journey or a campaign to access the Email Designer. Where: "Key steps to create email content".

**Onboarding:**

* **Level:** Beginner, Intermediate
* **First minimal step:** From the journey or campaign configuration screen, go through the Edit content screen to access the Email Designer.
* **Next:** Once your content is ready, to check and send your email: [create an email](/help/using/email/create-email.md)
* **Previous:** To access the Email Designer, an email must first be created in a journey or a campaign: [create an email](/help/using/email/create-email.md)

+++

<!-- ai-section-version: 2 | source-hash: 33c6959d -->
