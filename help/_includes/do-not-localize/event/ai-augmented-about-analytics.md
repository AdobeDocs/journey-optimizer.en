---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to leverage web behavioral data already captured through Adobe Analytics or Web SDK and streamed into Adobe Experience Platform to trigger journeys, by configuring the data source, activating it for Journey Optimizer, and adding a rule-based event to a journey.

**Intents:**

* Configure an Adobe Analytics or Web SDK data source from the Sources menu so its data can be used in journeys
* Enable the Analytics source connector for a chosen report suite
* Activate the configuration by contacting Adobe to enable the environment for an Adobe Analytics data source
* Create a rule-based event based on Adobe Analytics or Web SDK data and use it in a journey
* Build a journey that reacts to web behavioral events, such as targeting users who added a product to their cart

**Glossary:**

* **Report suite**: The Adobe Analytics container that holds the data you collect for a site or an app; you select it from the list of available report suites to enable *(product-specific)*
* **Data source**: The Experience Platform source connection that brings the data of a report suite into Experience Platform *(product-specific)*
* **Analytics source connector**: The connector enabled for a report suite that transforms incoming data into an Experience event and sends it into Adobe Experience Platform *(product-specific)*
* **Data source ID**: The identifier of the data source you created, found in the Dataflows tab of the Sources menu, and shared with Adobe Customer Care to enable the environment *(product-specific)*
* **Experience event**: A record of a customer action, such as adding an item to a cart, in the XDM format that journeys use as an event; incoming Adobe Analytics or Web SDK data is transformed into it before being sent into Adobe Experience Platform *(product-specific)*
* **Profile identifier**: A field from the payload fields, or a formula, that identifies the person associated to the event *(product-specific)*
* **Event timeout**: The time the journey waits for an event, such as order completed; if the event is not received within this duration, customers follow the timeout path *(product-specific)*

**Guardrails:**

* This integration only applies for rule-based events and customers who need to use Adobe Analytics or Web SDK data; customers using Adobe Customer Journey Analytics are directed to a separate page.
* The activation step of contacting Adobe to enable the environment is only required for Adobe Analytics data sources.
* Analytics or Web SDK events only work with the Unitary Type; the page's example also uses the Rule based Event ID type, with the Analytics or WebSDK schema created before.
* Data coming from Adobe Analytics or Web SDK must be enabled before it can be used in journeys.

**Terminology:**

* Canonical name: Work with Adobe Analytics data — variants: Adobe Analytics data source, Web SDK data
* Synonyms: "Web SDK" = "Adobe Experience Platform Web SDK"
* Do not confuse: "Adobe Analytics" ≠ "Adobe Customer Journey Analytics" (customers using Adobe Customer Journey Analytics are referred to a different page)

**FAQ:**

* **Q: Which event configuration is used for Adobe Analytics or Web SDK data?** — A Unitary event with a Rule based Event ID type, using the Analytics or WebSDK schema. Unitary is the only Type that works with Analytics or Web SDK events.
* **Q: Is the step of contacting Adobe required for Web SDK data?** — The page states that contacting Adobe to enable the environment is only required for Adobe Analytics data sources.
* **Q: Where do I enable an Adobe Analytics report suite?** — In the Sources menu, in the Adobe Analytics section, select Add data and choose the report suite to enable.
* **Q: What happens to the data once the source connector is enabled?** — Whenever the data comes in, it is transformed into an Experience event and sent into Adobe Experience Platform.
* **Q: What if I use Adobe Customer Journey Analytics instead?** — The note on this page directs you to a different page instead.

**Personas:**

* **developer:** Can select the Payload fields and define the Event ID condition when configuring an event based on Adobe Analytics or Web SDK data. Can choose a field from the payload fields, or define a formula, as the Profile Identifier. Where: "Create a journey with an event using Adobe Analytics or Web SDK data".
* **admin:** Can contact Adobe Customer Care to enable an Adobe Analytics data source for journeys, using the Organization ID and the Data source ID. The page states that this step is only required for Adobe Analytics data sources. Where: "Activate this configuration".

**Onboarding:**

* **Level:** Intermediate, Experienced
* **First minimal step:** Browse to the Sources menu.
* **Success check:** Whenever the data comes in, it is transformed into an Experience event and sent into Adobe Experience Platform.
* **Previous:** Learn about event types and the Event ID type before configuring the event: [Work with journey events](/help/using/event/about-events.md); Learn how to define the payload fields before configuring the event: [Configure a unitary event](/help/using/event/about-creating.md)
* **Next:** Open or create a journey to add the configured event: [Create your first journey](/help/using/building-journeys/journey-gs.md); Test and publish the journey: [Publish the journey](/help/using/building-journeys/publish-journey.md)

+++

<!-- ai-section-version: 3 | source-hash: c1e38c2e -->
