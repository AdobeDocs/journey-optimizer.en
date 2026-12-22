---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to add Email Designer content components to structure components and configure the Container, Button, Text, Divider, Html, Dynamic Media Template, Image, Social, Offer decision, Grid and Table components to build email content.

**Intents:**

* Add content components to an email by dragging and dropping them inside structure components in the Email Designer.
* Adjust the attributes and styling of a component with the Settings and Style tabs on the right, and delete or duplicate a component from its advanced menu.
* Configure a Button component with a URL from the Link menu and a value of the Target drop-down list.
* Format text with the Text component toolbar, including personalization fields and conditional content.
* Insert images, social media links, offer decisions, Dynamic Media Templates or HTML code into an email.
* Organize content in rows and columns with the Grid component or the Table component.

**Glossary:**

* **Content components** *(product-specific)*: raw components that you can edit once placed in an email. You can add as many content components as you need inside one or more structure components, and you can add several components into a single structure component and into each column of a structure component.
* **Structure components** *(product-specific)*: components that define the layout of your email.
* **Container component** *(product-specific)*: a component that you add and then place content components inside, to apply a distinct style to the container that differs from the style applied to the content components inside.
* **Button component** *(product-specific)*: inserts one or multiple buttons into your email to redirect your email audience to another page.
* **Target drop-down list (Button component)**: sets how your audience is redirected. None opens the link in the same frame as it was clicked (default); Blank opens the link in a new window or tab; Self opens the link in the same frame as it was clicked; Parent opens the link in the parent frame; Top opens the link in the full body of the window.
* **Text component** *(product-specific)*: inserts text into your email, with a toolbar to change text style, alignment, lists, headings, font size, font color, links, images, personalization and conditional content. The toolbar formats only the text you select, while the Styles tab applies to the whole component.
* **Divider component** *(product-specific)*: inserts a dividing line to organize the layout and content of your email.
* **Html component** *(product-specific)*: lets you copy-paste the different parts of your existing HTML, to create free modular HTML components that reuse some external content. You add the HTML by selecting Show the source code from the contextual toolbar.
* **Dynamic Media Template component** *(product-specific)*: inserts a Dynamic Media Template from Adobe Experience Manager into your email content and lets you edit it in the Dynamic Media Template Editor without leaving the Email Designer. You can also upload a PSD (Photoshop) file and edit it similarly.
* **Image component** *(product-specific)*: inserts an image file into your email content. Its properties include Image title (a title for your image) and Alt text (the caption linked to your image, which corresponds to the alt HTML attribute).
* **Social component** *(product-specific)*: inserts links to social media pages into your email content.
* **Offer decision component** *(product-specific)*: inserts offers into your messages; the decision management engine picks the best offer to deliver to your customers.
* **Grid component** *(product-specific)*: organizes content into a structure composed of rows and columns, where each cell can contain other content components.
* **Table component** *(product-specific)*: structures content in rows and columns directly within your email, without relying on custom HTML. The Include header row option (enabled by default) adds a header row, and the Stripe rows option applies alternating row colors for improved readability.

**Guardrails:**

* In the Text component toolbar, Show the source code displays the source code of your text; it cannot be modified.
* In the Text component toolbar, Set heading adds up to six heading levels to your text.
* If changes are made to an offer decision which is being used in a journey's message, you need to unpublish the journey and republish it, so that the changes are incorporated into the journey's message.

**Terminology:**

* Canonical name: Adobe Experience Manager — Acronym: AEM
* Do not confuse: "Browse" ≠ "Import media" (Image component, Settings tab). Browse chooses an image file from your assets; Import media uploads an asset to Adobe Experience Manager Assets.

**FAQ:**

* **How do I open the Content components section?** Select the corresponding button from the Email Designer left pane.
* **Can I add several content components into one structure component?** Yes. You can add several components into a single structure component and into each column of a structure component.
* **Which Target value is the default for a Button component link?** None, which opens the link in the same frame as it was clicked.
* **Can I modify the source code displayed by Show the source code in a Text component?** No. In the Text component, the source code is displayed and cannot be modified.
* **How do I keep the grid layout on mobile devices?** Use the Do not stack columns on mobile option of the Grid component to preserve the grid layout on mobile devices instead of stacking columns vertically.
* **What do I do after changing an offer decision used in a journey's message?** Unpublish the journey and republish it.

**Examples:**

* Container component: add a Container component, then add a Button component inside it. You can use a specific background for the container and another one for the button.
* Grid component: add a Text component, an Image component and two Button components into the cells of the grid, then add an image and edit the content of each component individually.

**Best practices:**

* Make sure you follow the accessibility guidelines when leveraging content components to design emails in Journey Optimizer, such as using accessible fonts, readable formats, and providing alternative text for images.
* To simply make an external content compliant with the Email Designer, Adobe recommends creating a message from scratch and copying the content from your existing email into components.
* To ensure your links remain active and avoid any expiration issues, Adobe recommends using Adobe Assets instead of relying on a source URL for your images.

**Related pages:**

* To use an existing content or drag and drop structure components to define the layout of your email: [Design content from scratch in Journey Optimizer](/help/using/email/content-from-scratch.md)
* For the accessibility guidelines to follow when designing emails with content components, and for the Alt text of images: [Design accessible content](/help/using/email/accessible-content.md)
* For the alignment and padding of components: [Learn more about alignment and padding](/help/using/email/alignment-and-padding.md)
* For adding an image or an asset to a Text component: [Learn more about asset management](/help/using/integrations/assets.md)
* For adding personalization fields from your profiles data: [Learn more about content personalization](/help/using/personalization/personalize.md)
* For adding conditional content to a Text component: [Learn more about dynamic content](/help/using/personalization/get-started-dynamic-content.md)
* For the Dynamic Media Template component: [dynamic media](/help/using/integrations/aem-dynamic.md)
* For the Find similar Stock photos option of the Image component: [Work with Adobe Stock images](/help/using/integrations/stock.md)
* For the engine that picks the best offer in the Offer decision component: [decision management](/help/using/offers/get-started/starting-offer-decisioning.md)
* To add personalized offers into an email: [Add personalized offers](/help/using/email/add-offers-email.md)

**Personas:**

* **marketer:** Can add content components inside structure components in the Email Designer and adjust their attributes and styling with the Settings and Style tabs. Can configure a Button component with a URL from the Link menu and a Target value, and format text with the Text component toolbar. Can insert images, social media links, offer decisions, Dynamic Media Templates, HTML, grids and tables into an email. The page states that if changes are made to an offer decision used in a journey's message, you need to unpublish the journey and republish it. Where: "Add content components".

**Onboarding:**

* **Level:** Beginner, Intermediate
* **First minimal step:** In the Email Designer, use an existing content or drag and drop structure components into your empty content to define the layout of your email.
* **Next:** To adjust the alignment and padding of components: [Learn more about alignment and padding](/help/using/email/alignment-and-padding.md); To add personalization fields from your profiles data in a Text component: [Learn more about content personalization](/help/using/personalization/personalize.md)

+++

<!-- ai-section-version: 1 | source-hash: 3de4e6b3 -->
