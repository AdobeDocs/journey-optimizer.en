---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to design In-app message content in Adobe Journey Optimizer: the message layout, the Close button, media, header and body text, buttons, the Settings tab options and the custom key/value data of the Data tab.

**Intents:**

* Edit the In-app content from the Action menu of a campaign, or with the Configure action button from the advanced menu of the Action activity with the In-app channel selected in a journey.
* Choose one of the four message layouts (Fullscreen, Modal, Banner or Custom) in the Message Layout section.
* Compose or import custom HTML content with the Custom layout.
* Define the Close button style, the media, the Header and Body text and the buttons of the message from the Content tab.
* Preview the message, add a background and set the UI takeover and advanced message options from the Settings tab.
* Add key/value pairs to include custom variables in the payload from the Data tab.

**Glossary:**

* **Advanced formatting:** A toggle that activates additional options to customize the experience, such as color and opacity of the Close button, media size, fonts, and gesture, size, position and animation settings. *(product-specific)*
* **Fullscreen:** A layout that covers the entire screen of the audience devices. It supports media (image, video), text and button components. *(product-specific)*
* **Modal:** A layout that appears in a large alert-style window, with the application still visible in the background. It supports media (image, video), text and button components. *(product-specific)*
* **Banner:** A layout that appears as a native OS alert message. *(product-specific)*
* **Custom:** A message mode that allows you to directly import and edit one of your pre-configured HTML messages, with Compose (enter or paste raw HTML code) or Import (import the HTML or .zip file containing your HTML content). *(product-specific)*
* **Interact event:** The setting that defines the action of a button after users interact with it. *(product-specific)*
* **Target:** The field where you enter the web URL or deep link of a button. *(product-specific)*
* **UI takeover:** An option, enabled by default, that allows you to darken the background behind the In-app message to emphasize the focus on the content. *(product-specific)*
* **App Preview:** A Settings tab section that allows you to add a background behind the In-app message: a media from a URL link, an asset from the Assets library, or a background color. *(product-specific)*
* **Background image:** A field that allows you to add a background to the In-app message: a media from a URL link or a background color. *(product-specific)*
* **Key and Value:** The Data tab fields that define custom variables included in the payload. These key/value pairs allow you to pass additional data, depending on your specific configuration. *(product-specific)*

**Guardrails:**

* With the Banner layout, you can only add a Header and a Body to the message.
* Preview is only available for Mobile In-app messages.

**Terminology:**

* Canonical name: Advanced formatting — variants: Advanced formatting mode
* Canonical name: In-app message — variants: In-app notification
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer

**FAQ:**

* **Where do I edit the In-app content?** In a campaign, from the Action menu. In a journey, from the advanced menu of the Action activity with the In-app channel selected, with the Configure action button.
* **Which layouts support media and buttons?** The Fullscreen and Modal layouts support media (image, video), text and button components. With the Banner layout, you can only add a Header and a Body.
* **How do I use my own HTML?** Select the Custom layout, then select Compose to enter or paste your raw HTML code, or Import to import the HTML or .zip file containing your HTML content.
* **Which Close button styles are available?** Simple, Circle, and Custom image from a Media URL or your Assets. With Advanced formatting mode switched on, the Color option lets you choose the color and opacity of the button.
* **How do I add media to the message?** Type in your Media URL or use the Select Assets icon to add assets stored in your Assets library. You can also add an Alternative text for screen reading applications.
* **How do I add several buttons?** To add multiple buttons, select Add button. To personalize a button, choose its Interact event and enter your web URL or deep link in the Target field.
* **What options does Advanced formatting mode add in the Message section of the Settings tab?** Customize gestures, Customize UI takeover, Customize size, Customize position, Customize animation and Message round corner.
* **What happens after the content is defined?** Once the In-app message is created and its content defined and personalized, you can review and activate it. Notifications are then sent according to the campaign schedule.

**Related pages:**

* To review and activate the In-app message: [Check and send your In-app notification](/help/using/in-app/send-in-app.md)
* To use Journey Optimizer personalization capabilities: [Personalize content in Journey Optimizer](/help/using/personalization/personalize.md)
* For asset management: [Learn more about asset management](/help/using/integrations/assets.md)
* To create an In-app message: [Create In-app message](/help/using/in-app/create-in-app.md)
* For In-app reporting: [In-app report](/help/using/reports/campaign-global-report-cja-inapp.md)
* For In-app configuration: [In-app configuration](/help/using/in-app/inapp-configuration.md)
* If your in-app content returns an error code: [Content authoring errors](/help/using/content-management/content-authoring-errors.md)

**Personas:**

* **marketer:** Can edit the In-app content from the Action menu of a campaign, or with the Configure action button in a journey. Can select the Fullscreen, Modal, Banner or Custom layout in the Message Layout section. Can define the Close button style, the media, the Header and Body text and the buttons from the Content tab. Can add key/value pairs from the Data tab. The page states that with the Banner layout, you can only add a Header and a Body to the message. Where: "Intents".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** From the Message Layout section, select one of the four layout options depending on your messaging needs.

+++

<!-- ai-section-version: 1 | source-hash: 03d38f37 -->
