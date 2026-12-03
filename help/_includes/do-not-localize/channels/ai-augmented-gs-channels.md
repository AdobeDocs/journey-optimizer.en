---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page gives an overview of the native outbound channels and the Mobile App and Web inbound experiences of Adobe Journey Optimizer, and a table of where each channel is supported in journeys and campaigns.

**Intents:**

* Tell outbound message delivery channels apart from Mobile App and Web inbound experiences.
* Find which outbound channels Adobe Journey Optimizer supports: Email, Push notification, iOS Live activities, Mobile messages, Direct mail, WhatsApp, LINE and Custom channels.
* Find which inbound channels Adobe Journey Optimizer supports: In-app, Web, Code-based Experience and Content Cards.
* Check whether a channel is supported in journeys, Action campaigns (Marketing), Action campaigns (Transactional), API-triggered campaigns or orchestrated campaigns.
* Understand why custom channels are not supported in Transactional campaigns.

**Glossary:**

* **Outbound channels:** Channels for message delivery that involve sending messages to customers without prior interaction, for example email campaigns and push notifications, where you proactively reach out to your audience.
* **Mobile App and Web experiences (inbound channels):** Inbound experiences in which customers initiate interactions, for example in-app messaging and web-based experiences, where users engage with content on their own terms.
* **Journeys:** One of the two primary contexts for using communication channels; they create customer experiences across multiple touchpoints and automate interactions based on user behavior and preferences.
* **Campaigns:** One of the two primary contexts for using communication channels; they deploy specific marketing campaigns that use a given channel to achieve targeted objectives, such as promoting a new product or driving seasonal sales.
* **iOS Live activities** *(product-specific)*: Persistent, real-time updates delivered directly on the iPhone Lock Screen and Dynamic Island, powered from API-triggered campaigns.

**Guardrails:**

* Currently, in custom channel configurations, you cannot select a message type. All messages sent through custom channels are treated as Marketing messages at send time.
* Custom channels are not supported in Transactional campaigns (action or API-triggered).

**Applicability:**

* Email, Mobile message and Push notification: supported in journeys, Action campaigns (Marketing), Action campaigns (Transactional), API-triggered campaigns and orchestrated campaigns.
* iOS Live activities: supported in API-triggered campaigns.
* In-app, Web, Code-based experience, Content cards, WhatsApp and LINE: supported in journeys and Action campaigns (Marketing).
* Direct mail: supported in journeys, Action campaigns (Marketing) and orchestrated campaigns.
* Custom channels: supported in journeys, Action campaigns (Marketing) and orchestrated campaigns, and in API-triggered campaigns for Marketing only.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO
* Canonical name: Mobile message — variants: Mobile messages, SMS
* Canonical name: Push notification — variants: Push notifications, Push Notification Channel
* Canonical name: iOS Live activities — variants: Live activities
* Canonical name: LINE — variants: Line, LINE Messaging
* Canonical name: Code-based Experience — variants: Code-based exp., Code-based experiences
* Canonical name: Mobile App and Web experiences — variants: inbound channels, inbound experiences
* Canonical name: Outbound channels — variants: outbound message delivery channels

**FAQ:**

* **What is the difference between outbound channels and Mobile App and Web experiences?** Outbound channels send messages to customers without prior interaction; with Mobile App and Web inbound experiences, customers initiate interactions.
* **Which channels are supported in Action campaigns (Transactional)?** Email, Mobile message and Push notification.
* **Where can iOS Live activities be used?** In API-triggered campaigns, for individual use cases such as order tracking or ride status, or broadcast use cases such as sports scores or flight status.
* **Can custom channels be used in Transactional campaigns?** No. Currently, you cannot select a message type in custom channel configurations, so all messages sent through custom channels are treated as Marketing messages at send time, and custom channels are not supported in Transactional campaigns (action or API-triggered).
* **Which channels are supported in orchestrated campaigns?** Email, Mobile message, Push notification, Direct mail and Custom channels.

**Related pages:**

* For iOS Live activities: [Learn more about iOS Live activities](/help/using/mobile-live/get-started-mobile-live.md)
* For Mobile messages: [Learn more about Mobile messages](/help/using/mobile/get-started-mobile.md)
* To create and execute a journey: [Learn how to create and execute a journey](/help/using/building-journeys/journey-gs.md)
* To create and execute a campaign: [Learn how to create and execute a campaign](/help/using/campaigns/get-started-with-campaigns.md)
* For custom channel configurations: [custom channel configurations](/help/using/custom-channel/custom-channel-configuration.md)

**Personas:**

* **marketer:** Can use communication channels in two primary contexts, journeys and campaigns. Can check in the table which channels are supported in journeys, Action campaigns (Marketing), Action campaigns (Transactional), API-triggered campaigns and orchestrated campaigns. The page states that custom channels are not supported in Transactional campaigns (action or API-triggered). Where: "Channels in journeys & campaigns".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Check the table to see the availability of each channel across journeys and campaigns.

+++

<!-- ai-section-version: 1 | source-hash: b352f345 -->
