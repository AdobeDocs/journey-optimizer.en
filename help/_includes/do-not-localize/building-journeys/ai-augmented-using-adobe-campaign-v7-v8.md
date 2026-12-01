---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to use Adobe Campaign v7/v8 as an action in Journey Optimizer journeys to send emails, push notifications, and mobile messages via Campaign Transactional Messaging.

**Intents:**

* Add a Campaign v7/v8 action to a journey to send transactional messages
* Map journey event or datasource fields to the Campaign message payload parameters
* Combine Campaign v7/v8 actions with the native channels of the Action activity in the same journey
* Configure the dedicated action required for the Campaign v7/v8 integration

**Glossary:**

* **Campaign Transactional Messaging**: Adobe Campaign v7/v8 capability used to send emails, push notifications, and mobile messages from Journey Optimizer through a dedicated action *(product-specific)*
* **Action parameters**: The section where all the fields expected in the message payload are displayed and mapped to fields from the event or the data source *(product-specific)*

**Guardrails:**

* The connection between Journey Optimizer and the Campaign instance is set up by Adobe at provisioning time; contact Adobe to enable it.
* A dedicated action must be configured for the integration to work.
* Campaign v7/v8 actions cannot be used with Read Audience or Audience Qualification activities.
* Access to Campaign Transactional Messaging and the required permissions are prerequisites, along with a Campaign v7/v8 instance provisioned and connected to Journey Optimizer by Adobe.

**Terminology:**

* Canonical name: Adobe Campaign v7/v8 — Acronym: ACC (Adobe Campaign Classic v7/v8) — variants: Campaign v7, Campaign v8
* Do not confuse: "Campaign v7/v8 actions" (can be used alongside the native channels of the Action activity) ≠ "Campaign Standard actions" (cannot be combined with the native channels of the Action activity in the same journey)

**FAQ:**

* **Q: Who sets up the connection between Journey Optimizer and Campaign v7/v8?** — Adobe sets up the connection at provisioning time; you must contact Adobe to have it configured.
* **Q: Can Campaign v7/v8 actions be combined with the native channels of the Action activity in the same journey?** — Yes, Campaign v7/v8 actions can be used alongside the native channels of the Action activity; this is not the case for Campaign Standard actions.
* **Q: Can Campaign v7/v8 actions be used with Read Audience or Audience Qualification activities?** — No, Campaign v7/v8 actions cannot be used with Read Audience or Audience Qualification activities.
* **Q: How do I map journey data to the Campaign message payload?** — In the Action parameters, map each expected payload field to the corresponding field from the journey event or datasource, similar to custom actions.

**Personas:**

* **marketer:** Can use the integration available with Adobe Campaign v7 or v8 to send emails, push notifications and mobile messages using Adobe Campaign Transactional Messaging capabilities. Can configure the dedicated action that the Campaign v7/v8 integration needs to work. Can select a Campaign action in the Action section of the palette and add it to a journey that starts with an event. Can use Campaign v7/v8 actions alongside native channels of the Action activity in the same journey, but not with Read Audience or Audience Qualification activities. The page states that, in the Action parameters, each field expected in the message payload needs to be mapped with an event or data source field. Where: "Intents".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Design your journey, starting with an event.
* **Success check:** In the Action parameters, all the fields expected in the message payload are displayed.
* **Next:** When using Campaign v7/v8 actions alongside native channels of the Action activity in the same journey: [Campaign activity guardrails](/help/using/start/guardrails.md)

+++
