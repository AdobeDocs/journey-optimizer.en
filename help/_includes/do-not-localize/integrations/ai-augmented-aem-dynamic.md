---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to insert, adjust and personalize Adobe Experience Manager dynamic media in Journey Optimizer content, including text overlays, dynamic media templates and countdown timers.

**Intents:**

* Insert an Adobe Experience Manager asset into HTML content with the HTML component, using Open asset selector from the Assets section of the Edit HTML menu, or by copying and pasting the asset URL.
* Adjust image parameters of a dynamic media asset, such as height, width, rotate, flip, brightness or hue.
* Personalize the text overlay of a dynamic media asset by replacing the existing text overlay with new text.
* Add a Dynamic Media template to content with the Image component, the Dynamic Media Template component or the Html component, and fill its parameters with personalized content.
* Import a Photoshop (PSD) file with the Dynamic Media Template component and edit it in the Dynamic Media Template Editor without leaving Journey Optimizer.
* Insert a Dynamic Media countdown timer in an email with an HTML or Asset component, and configure its Banner text, End time and Fallback text.

**Glossary:**

* **Dynamic media** *(product-specific)*: Adobe Experience Manager media inserted into Journey Optimizer content through the Asset selector. Changes made to assets in Adobe Experience Manager are instantly reflected in Journey Optimizer content, without requiring manual updates.
* **Text overlay** *(product-specific)*: the text on a dynamic media asset, which can be replaced with new text of your choice.
* **Dynamic Media Template Editor** *(product-specific)*: the editor that opens directly within Journey Optimizer from the Edit in Dynamic Media Template Editor button, where you can update your template or PSD file without leaving the application.
* **Countdown timer** *(product-specific)*: a countdown timer component added to a Dynamic Media template in Adobe Experience Manager; it updates in real time when recipients open the email and shows the time remaining; after the end date, the default message appears.
* **Layer**: the image parameter where you enter the base element where your text is placed.
* **Size**: the image parameter that updates the size of your text block.
* **TextAttr**: the image parameter that adjusts the size of your text font.
* **Pos**: the image parameter that sets the position of your text in the image.
* **Banner text**: the text displayed with the countdown timer.
* **End time**: the date and time when the countdown expires.
* **Fallback text**: the message shown after the countdown timer ends.

**Guardrails:**

* Text overlay personalization is available exclusively in Dynamic Media Scene7 mode.
* Dynamic media template is available exclusively in Dynamic Media Scene7 mode.
* The Layer parameter is required to update your dynamic media when personalizing a text overlay.
* For the countdown timer, enter the End time in GMT (Greenwich Mean Time) only. The system does not accept other time zones.
* The Dynamic Media Template component is only available for a set of organizations (Limited Availability). To gain access, contact your Adobe representative.
* By design, the asset selector returns a `/images`-based URL format. To deliver an asset in its original format, for example GIF or SVG, you need to manually update the URL to use the `/content` path instead.

**Prerequisites and permissions:**

* Ensure that Dynamic Media with OpenAPI is enabled in Adobe Experience Manager as a Cloud Service.
* For Healthcare customers, the integration is enabled only upon licensing the Journey Optimizer Healthcare Shield and Adobe Experience Manager Extended Security for Healthcare add-on offerings.

**Applicability:**

* The integration is only available for customers using Dynamic Media Manager as a Cloud Service.
* Dynamic media integration with Adobe Journey Optimizer is available for both Dynamic Media Scene7 mode and Dynamic Media with OpenAPI.
* Healthcare customers: Scene7 mode is not accessible. For text overlay personalization, content is rendered using a Journey Optimizer binary copy of the image. For dynamic media template, content will not be rendered.
* The Image component is the method used by customers who do not have an Adobe Dynamic Media license to add a dynamic media template, and organizations without access to the Dynamic Media Template component can still add a dynamic media template with the Image component.

**Terminology:**

* Canonical name: Adobe Experience Manager — Acronym: AEM — variants: Experience Manager
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Dynamic Media Template — variants: dynamic media template, Dynamic media template, dynamic template
* Canonical name: Photoshop (PSD) file — variants: PSD file

**FAQ:**

* **Do changes made to an asset in Adobe Experience Manager appear in Journey Optimizer content?** Yes. Changes made to assets in Adobe Experience Manager are instantly reflected in your Journey Optimizer content, without requiring manual updates.
* **Can I add an asset without opening the asset selector?** Yes. You can copy and paste the URL of your asset.
* **Which parameter is required to personalize a text overlay?** The Layer parameter is required to update your dynamic media.
* **My organization does not have access to the Dynamic Media Template component. Can I still add a dynamic media template?** Yes. You can still add your dynamic media template using the Image component.
* **Which time zone does the countdown timer End time accept?** GMT (Greenwich Mean Time) only. The system does not accept other time zones.
* **How do I deliver a GIF or SVG asset in its original format?** The asset selector returns a `/images`-based URL format by design, so you need to manually update the URL to use the `/content` path instead.

**Troubleshooting:**

* Unexpected results with Dynamic Media Scene7 assets when the preset sets `fmt` or `bfc`: Journey Optimizer adds default modifiers (`bfc=off&fmt=png-alpha`) at the start of the URL and the preset takes precedence. To avoid unexpected results, remove `fmt`/`bfc` from the preset, or move it before the default modifiers in the URL.

**Examples:**

* Countdown timer for a 48-hour flash sale: recipients who open immediately see "47 hours remaining", recipients who open 24 hours later see "23 hours remaining", and recipients who open after the sale ends see "Time's up!".
* Text overlay with experimentation: replace the existing text overlay with a different text for each treatment, so that it is customized for each profile when they open their messages.
* Dynamic media template personalization: use any attribute, such as the profile name, city, or other relevant details, in the template fields through the personalization editor.

**Related pages:**

* For more information on content components: [Use Email Designer content components](/help/using/email/content-components.md)
* To learn more about personalization: [Personalize content in Journey Optimizer](/help/using/personalization/personalize.md)
* To apply conditional content and generate different variants of the content: [Create dynamic content](/help/using/personalization/dynamic-content.md)

**Personas:**

* **marketer:** Can insert an Adobe Experience Manager asset into HTML content with the HTML component, using Open asset selector or copying and pasting the asset URL. Can adjust image parameters such as height, width, rotate, flip, brightness or hue. Can personalize a text overlay by replacing it and updating the Layer, Size, TextAttr and Pos parameters. Can add a Dynamic Media template with the Image component, the Dynamic Media Template component or the Html component. Can insert a countdown timer and configure its Banner text, End time and Fallback text. The page states that the Layer parameter is required to update your dynamic media. Where: "Add and manage Dynamic media".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Drag and drop an HTML component into your content.
* **Success check:** Your content now includes dynamic media. Any updates you make in Experience Manager will automatically appear in Journey Optimizer.

+++

<!-- ai-section-version: 1 | source-hash: 4ea8ac20 -->
