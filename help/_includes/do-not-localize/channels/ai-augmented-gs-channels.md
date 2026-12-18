---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page gives an overview of the native outbound and inbound communication channels in Adobe Journey Optimizer and shows in which journeys and campaign types each channel is supported.

**Intents:**

* Understand the difference between outbound channels for message delivery and inbound Mobile App and Web experiences.
* See which outbound channels are supported: Email, Push notifications, iOS Live activities, Mobile messages, Direct mail, WhatsApp, LINE and custom channels.
* See which inbound channels are supported: In-app messaging, Web, Code-based Experience and Content cards.
* Check whether a channel is supported in journeys, Action campaigns (Marketing), Action campaigns (Transactional), API-triggered campaigns or orchestrated campaigns.
* Find the starting page for each channel, for journeys and for campaigns.

**Glossary:**

* **Native channels** *(product-specific)*: The communication channels Adobe Journey Optimizer offers to engage with your audience. You can combine outbound message delivery and inbound experiences.
* **Outbound channels for message delivery**: Channels that send messages to customers without prior interaction, where you proactively reach out to your audience (for example email campaigns and push notifications).
* **Mobile App and Web experiences (inbound channels)**: Inbound experiences where customers initiate interactions and engage with content on their own terms (for example in-app messaging and web-based experiences).
* **Journeys**: One of the two primary contexts for channels. Journeys create customer experiences across multiple touchpoints and automate interactions based on user behavior and preferences.
* **Campaigns**: The other primary context for channels. Campaigns deploy specific marketing campaigns that use a given channel to achieve targeted objectives, such as promoting a new product or driving seasonal sales.
* **Custom channels** *(product-specific)*: An outbound channel that brings any outbound HTTP endpoint into Journey Optimizer as a channel for campaigns and journeys, using the Channel Builder.
* **iOS Live activities** *(product-specific)*: An outbound channel that delivers persistent, real-time updates on the iPhone Lock Screen and Dynamic Island, powered from API-triggered campaigns for individual use cases or broadcast use cases.

**Guardrails:**

* Currently, in custom channel configurations, you cannot select a message type, so all messages sent through custom channels are treated as Marketing messages at send time.

**Applicability:**

The channel availability table marks supported contexts with a check mark and the other contexts with a dash.

* **Journeys**: applies to Email, Mobile message, Push notification, In-app, Direct mail, Custom channels, Web, Code-based exp., Content cards, WhatsApp and LINE. Does not apply to iOS Live activities.
* **Action campaigns (Marketing)**: applies to Email, Mobile message, Push notification, In-app, Direct mail, Custom channels, Web, Code-based exp., Content cards, WhatsApp and LINE. Does not apply to iOS Live activities.
* **Action campaigns (Transactional)**: applies to Email, Mobile message and Push notification only. Custom channels are not supported in Transactional campaigns (action or API-triggered).
* **API-triggered campaigns**: applies to Email, Mobile message, Push notification and iOS Live activities. Custom channels: Marketing only.
* **Orchestrated campaigns**: applies to Email, Mobile message, Push notification, Direct mail, LINE and Custom channels.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer.
* Canonical name: Mobile message — variants: Mobile messages, SMS.
* Canonical name: Push notification — variants: Push notifications, Push Notification Channel.
* Canonical name: Code-based Experience — variants: Code-based exp.
* Canonical name: In-app messaging — variants: In-app, In-app notifications.
* Canonical name: Mobile App and Web experiences — variants: inbound experiences, inbound channels.
* Do not confuse: "Outbound channels for message delivery" (you proactively reach out, without prior interaction) ≠ "Mobile App and Web experiences" (customers initiate interactions).
* Do not confuse: "Action campaigns (Marketing)" ≠ "Action campaigns (Transactional)". They are separate columns in the availability table with different channel support.
* Do not confuse: "Journeys" ≠ "Campaigns". They are the two primary contexts in which you use communication channels.

**FAQ:**

* **Which channels can I use in Transactional Action campaigns?** Email, Mobile message and Push notification.
* **Can I use custom channels in Transactional campaigns?** No. All messages sent through custom channels are treated as Marketing messages at send time, so custom channels are not supported in Transactional campaigns (action or API-triggered).
* **Where can I use iOS Live activities?** Only in API-triggered campaigns.
* **Which channels are supported in orchestrated campaigns?** Email, Mobile message, Push notification, Direct mail, LINE and Custom channels.
* **What is the difference between outbound and inbound channels?** Outbound channels send messages to customers without prior interaction. With Mobile App and Web inbound experiences, customers initiate interactions.

**Related pages:**

* To deliver real-time updates on the iPhone Lock Screen and Dynamic Island: [Learn more about iOS Live activities](/help/using/mobile-live/get-started-mobile-live.md)
* To create, manage and configure Mobile messages: [Learn more about Mobile messages](/help/using/mobile/get-started-mobile.md)
* To bring an outbound HTTP endpoint into Journey Optimizer as a channel: [Learn more about custom channels](/help/using/custom-channel/get-started-custom-channel.md)
* To configure a custom channel: [custom channel configurations](/help/using/custom-channel/custom-channel-configuration.md)
* To create and execute a journey: [Learn how to create and execute a journey](/help/using/building-journeys/journey-gs.md)
* To create and execute a campaign: [Learn how to create and execute a campaign](/help/using/campaigns/get-started-with-campaigns.md)

**Personas:**

* **marketer:** Can compare the outbound channels for message delivery with the inbound Mobile App and Web experiences. Can check in the availability table whether a channel is supported in journeys, Action campaigns (Marketing), Action campaigns (Transactional), API-triggered campaigns or orchestrated campaigns. The page states that custom channels are not supported in Transactional campaigns (action or API-triggered). Where: "Channels in journeys & campaigns".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Check the channel availability table to see where each channel is supported in journeys and campaigns.
* **Next:** To create and execute a journey that uses communication channels: [Learn how to create and execute a journey](/help/using/building-journeys/journey-gs.md); To create and execute a campaign that uses a given channel: [Learn how to create and execute a campaign](/help/using/campaigns/get-started-with-campaigns.md)

+++

<!-- ai-section-version: 1 | source-hash: 88ad643b -->
