---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to author a web experience with the Journey Optimizer visual web designer: selecting and editing elements, adding components and personalization, navigating the canvas, and changing the device size.

**Intents:**

* Open the web designer by selecting Edit web page from the Edit content screen.
* Edit an element selected on the canvas (such as an image, button, paragraph, text, container, heading or link) with the contextual menu (to edit its content or layout, or to insert links or personalization), with the icons on top of the right panel (to edit, duplicate, delete or hide the element), or with the right panel (for example to edit the background, typography, border, size, position, spacing, effects or inline styles of the element).
* Add a Divider, HTML, Image, Heading, Paragraph or Link component from the Components pane, using Insert before or Insert after to append it to an existing element on the page, then edit it in the content of the page and adjust its styles from the contextual pane on the right.
* Add personalization to a container with the personalization icon of the contextual menu bar and the personalization editor, or add a decision policy to a web component by navigating to Decision policies in the personalization editor and selecting Insert syntax.
* Navigate through the web designer with the breadcrumbs or by swapping from Design mode to Browse mode.
* Change the device size of the web designer display to a predefined size such as Tablet or Mobile landscape or to a custom size in pixels, and change the zoom focus from 25% to 400%.

**Glossary:**

* **Adobe Experience Cloud Visual Helper** *(product-specific)*: The Chrome browser extension that powers visual web authoring in Journey Optimizer.
* **Web designer** *(product-specific)*: The visual editor in which you author your web experience. The web content designer is mostly similar to the Email Designer.
* **Non-visual edition mode** *(product-specific)*: The mode used to edit web content without loading the visual editor, by unselecting the Visual editor option.
* **Right panel** *(product-specific)*: The panel of the web designer that changes dynamically according to the selected element.
* **Breadcrumbs** *(product-specific)*: Displayed with the Expand/Collapse Breadcrumbs button on the lower left side of the screen, they quickly display information about the selected element. Hovering over the breadcrumbs highlights the corresponding element in the editor, and you can use them to navigate to any parent, sibling, or child element within the visual editor.
* **Browse mode** *(product-specific)*: The mode you swap to from the default Design mode using the dedicated button. From the Browse mode, you can navigate to the exact page from the selected configuration you want to personalize.
* **Responsive site**: A site that automatically adjusts and adapts to any screen size, including desktops, laptops, tablets, or mobile phones.

**Guardrails:**

* The ability to change the device size is designed for responsive sites that render well on various devices, windows, and screen sizes.
* When you edit a web experience with a specific device size, the changes apply to all sizes and devices, not just the device size that you are working in, as long as the selectors are the same. Editing an experience in the normal desktop view applies the changes to all screen sizes, not just the desktop view.
* Currently, Journey Optimizer does not support device size-specific page changes. If you have a separate mobile website with a separate site structure, you should make the changes specific to your mobile site in a different campaign.

**Prerequisites and permissions:**

* To access and author web pages in the Journey Optimizer user interface, make sure you follow the web channel prerequisites.
* The Adobe Experience Platform Web SDK must be included in your web page.

**Terminology:**

* Canonical name: web designer — variants: visual web designer, web content designer, visual editor
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform

**FAQ:**

* **Can I edit web content without loading the visual editor?** Yes. Unselect the Visual editor option to use the non-visual edition mode instead.
* **How do I use the Heading and Paragraph components?** Using either component is similar to using the Text component in the Email Designer.
* **How do I unselect a component?** Select the ESC button in the contextual blue banner displayed on top of the canvas.
* **When is the Browse mode useful?** It is especially useful when dealing with pages that are behind authentication or that are not available from the start at a certain URL. It also enables you to navigate through all the views of your website when authoring single-page applications.
* **Do changes made with a specific device size apply only to that device size?** No. As long as the selectors are the same, the changes apply to all sizes and devices.

**Troubleshooting:**

* **The website fails to load:** A message displays suggesting that you install the Visual Editing Helper browser extension. Troubleshooting tips are available in the web channel prerequisites.

**Examples:**

* With the Browse mode, you can authenticate, navigate to your account page or to your cart page, and then switch back to Design mode in order to perform the changes on your desired page.

**Related pages:**

* For the prerequisites to access and author web pages, the Web SDK implementation and visual authoring prerequisites, and troubleshooting tips when a website fails to load: [Web channel prerequisites](/help/using/web/web-prerequisites.md)
* To edit web content without loading the visual editor: [Edit content using the non-visual editor](/help/using/web/web-non-visual-editor.md)
* For the Divider, HTML, Image and Text components of the Email Designer: [Use Email Designer content components](/help/using/email/content-components.md)
* For designing content, as the web content designer is mostly similar to the Email Designer: [designing content with Journey Optimizer](/help/using/email/get-started-email-design.md)
* To view and manage the modifications added to your web experience: [Manage web modifications](/help/using/web/manage-web-modifications.md)
* To add changes using the personalization editor: [Add personalization](/help/using/personalization/personalization-build-expressions.md)
* To add a decision policy to your web component: [Use decision policies in messages](/help/using/experience-decisioning/use-decision-policy.md)
* To navigate through all the views of your website when authoring single-page applications: [Author single-page applications](/help/using/web/web-spa.md)

**Personas:**

* **marketer:** Can open the web designer by selecting Edit web page from the Edit content screen. Can edit a selected element with the contextual menu, the icons on top of the right panel, or the right panel. Can add a Divider, HTML, Image, Heading, Paragraph or Link component from the Components pane with Insert before or Insert after. Can add personalization to a container with the personalization icon and the personalization editor. Can add a decision policy to a web component by selecting Insert syntax from Decision policies in the personalization editor. Can swap from the default Design mode to the Browse mode. Can change the device size to a predefined size such as Tablet or Mobile landscape, or to a custom size in pixels, and change the zoom focus from 25% to 400%. The page states that Journey Optimizer currently does not support device size-specific page changes. Where: "Start authoring your web experience".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** From the Edit content screen, select Edit web page to open the web designer.

+++

<!-- ai-section-version: 1 | source-hash: 335485db -->
