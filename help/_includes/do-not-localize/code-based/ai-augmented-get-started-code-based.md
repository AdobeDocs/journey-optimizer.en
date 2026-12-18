---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The code-based channel lets you insert and edit specific elements at individual and more granular locations of your apps or web pages; this page explains when to use it instead of other Journey Optimizer channels and lists the key steps to create and deliver a code-based experience.

**Intents:**

* Decide whether the code-based channel fits your use case or whether another channel, such as web or in-app, is a better choice.
* Compare the web channel and the code-based experience to choose one for a web use case.
* Learn the key steps to create and deliver a code-based experience, from defining a surface to publishing the experience.
* Identify the implementation a code-based experience needs: the Adobe Experience Platform Web SDK or the AEP Edge Network Server API.
* Understand who the code-based experience feature is for.

**Glossary:**

* **Code-based experience** *(product-specific)*: a Journey Optimizer capability to define inbound experiences using a non-visual editor. It lets you insert and edit specific elements at individual and more granular locations of your apps or web pages, rather than applying modifications to an entire content.
* **Surface** *(product-specific)*: a specific individual location in your pages or apps where you want to insert or replace content. A surface is defined in your application implementation.
* **Code-based channel configuration** *(product-specific)*: a configuration that references the surface location. You create a journey or campaign in Journey Optimizer using this configuration.

**Guardrails:**

* Currently, the content associated with a configuration can only be HTML or JSON.
* A code-based experience can change only the things that developers specify.
* The code-based channel is available in journeys and in action campaigns (Marketing) only.

**Prerequisites and permissions:**

* Make sure you follow the code-based channel-specific prerequisites.
* To edit your content using the code-based experience feature, your pages or apps need to be instrumented: you must declare upfront the specific individual locations (surfaces) where you want to insert or replace content.
* A code-based experience needs either the Adobe Experience Platform Web SDK (client-side implementation) or the AEP Edge Network Server API (server-side implementation).
* A code-based experience requires previous development work on your implementation to make sure that your applications can interpret and deliver the content published on the edge by Journey Optimizer for the surfaces.
* Once your code-based experience journey or campaign is live, the app or page implementation that requests content for the surface must be in place for the content to be retrieved and displayed. Your app implementation team makes explicit API or SDK calls to fetch content for the surface defined in the code-based configuration.
* The code-based experience feature is for developer persona and/or experienced users. Marketers with some code-writing skills can use it, as long as the channel configurations and initial setup are handled by your development team.

**Terminology:**

* Canonical name: Code-based experience — variants: code-based channel, code-based experience channel
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Do not confuse: web designer and web non-visual editor (used to edit content in the web channel) ≠ personalization editor (used to edit content in a code-based experience)

**FAQ:**

* **When should I use the code-based channel rather than the other Journey Optimizer channels?** You can consider using code-based experiences any time your digital property is not accessed through a web browser or a mobile app. You can also use the code-based channel as an alternative to the web or in-app channels in case you have an API-based, headless or server-side implementation.
* **Can I use the code-based channel on native mobile applications?** Yes. You can use it as an alternative to the in-app channel if you want to modify the content inside your native app instead of showing modals, popups or overlays.
* **In which situations should I consider another channel?** Consider another channel when your campaign is quick or simple and can be built with a no-code channel like web or in-app, when you do not have developer resources or a testing environment available, when your timeline or budget is limited for custom development, when standard messaging already fits the built-in channel capabilities, or when long-term maintainability of custom code is a concern.
* **How does the web channel differ from the code-based experience for web use cases?** The web channel lets you modify everything on your page, has a pre-defined list of actions, is easy to set up and is marketer-persona focused. The code-based experience requires more planning, can change only the things that developers specify, allows you to use JSON code content and is developer-persona focused.
* **What content can be associated with a code-based configuration?** Currently, the content associated with a configuration can only be HTML or JSON.
* **Who can use the code-based experience feature?** It is for developer persona and/or experienced users. Marketers with some code-writing skills can use it, as long as the channel configurations and initial setup are handled by your development team.

**Examples:**

* Deep personalization with the code-based channel: personalization driven by real-time inventory or user context.
* Integration with external systems with the code-based channel: weather-based promotions, real-time inventory-driven offers.
* Advanced, multi-step conditional workflows with the code-based channel: multi-step decisioning logic across touchpoints.
* Going beyond platform limits with the code-based channel: custom UI components not supported by out-of-the-box channels.
* Improved campaign flexibility with the code-based channel: headless, API-based, or non-browser digital properties.
* Surfaces defined in a code-based configuration can be UI locations such as "Banner Text" or "Recommendations Tray 1", or non-UI-related decision points in an application, such as "search algorithm parameters".

**Best practices:**

* The code-based channel works best when your use case goes beyond what a visual editor can support, and you have development resources available to build and maintain the implementation.
* For a code-based experience, it is essential to identify the components (home banner, hero image, menu bar, etc.) on the applications that need to be modified for personalization or testing, and work with your development team to build the implementation needed for handling these changes.

**Related pages:**

* For specific recommendations and channel-specific prerequisites for code-based experiences: [Code-based prerequisites](/help/using/code-based/code-based-prerequisites.md)
* For the full list of channels by journey and campaign type: [Channels in journeys & campaigns](/help/using/channels/gs-channels.md)
* For an end-to-end use case using content experiments to compare decisions with the code-based experience channel: [Use decisioning in a code-based experience with content experiment](/help/using/experience-decisioning/experience-decisioning-uc.md)
* For the Journey Optimizer web channel: [web channel](/help/using/web/get-started-web.md)
* To edit web channel content with the visual editor: [web designer](/help/using/web/web-visual-editor.md)
* To edit web channel content without the visual editor: [non-visual editor](/help/using/web/web-non-visual-editor.md)
* To define the surfaces and the implementation work they need: [surfaces](/help/using/code-based/code-based-surface.md)
* To create a code-based channel configuration: [Configure code-based channel](/help/using/code-based/code-based-configuration.md)
* To create a code-based journey or campaign and compose content with the personalization editor: [Create code-based experiences](/help/using/code-based/create-code-based.md)
* To test your code-based experience: [Test code-based experiences](/help/using/code-based/test-code-based.md)
* To publish your code-based experience: [Manage code-based experiences](/help/using/code-based/publish-code-based.md)
* For code examples of API or SDK calls that fetch content for a surface: [Implementation samples](/help/using/code-based/code-based-implementation-samples.md)

**Personas:**

* **marketer:** Can create a journey or campaign in Journey Optimizer using a code-based channel configuration. Can compose an experience by specifying content for the selected configuration using the Journey Optimizer personalization editor. Can test the code-based experience and publish it. The page states that marketers with some code-writing skills can use this feature, as long as the channel configurations and initial setup are handled by your development team. Where: "How it works".
* **developer:** Can define a surface in the application implementation, which is the location where you want to add the experience. Can make explicit API or SDK calls to fetch content for the surface defined in the code-based configuration. Can use either the Adobe Experience Platform Web SDK for a client-side implementation or the AEP Edge Network Server API for a server-side implementation. Where: "Prerequisites and permissions".
* **admin:** Can create a code-based channel configuration that references the surface location defined in the application implementation. The page states that currently the content associated with a configuration can only be HTML or JSON. Where: "How it works".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Make sure you follow the channel-specific prerequisites.

+++

<!-- ai-section-version: 1 | source-hash: 9bb610be -->
