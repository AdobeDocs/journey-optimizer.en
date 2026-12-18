---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page introduces Live activities as persistent, real-time updates on the iPhone Lock Screen and Dynamic Island, and as Live Updates on Android, and explains that in Adobe Journey Optimizer they are sent only through API-triggered campaigns.

**Intents:**

* Understand what Live activities are and how state-based engagement differs from push notifications
* Determine when to use API-triggered Marketing (broadcast) versus API-triggered Transactional (individual) campaigns
* Plan the quick start steps: create a mobile configuration, integrate the Mobile SDK, create a Live activity, and track campaigns

**Glossary:**

* **Live activity**: A persistent, glanceable UI element on the device lock screen that presents real-time, up-to-date information throughout an ongoing event *(product-specific)*
* **State-based engagement**: A continuous, contextual presence that updates dynamically as events evolve, in contrast to one-time alerts
* **Dynamic Island**: The iPhone display area where Live activities appear alongside the Lock Screen
* **API-triggered Marketing**: The campaign type used for broadcast use cases, sending audience-based updates at scale *(product-specific)*
* **API-triggered Transactional**: The campaign type used for individual use cases, sending 1:1 real-time updates per user *(product-specific)*

**Guardrails:**

* Live activities can only be initiated via API-triggered campaigns, and all personalization is performed through your own payload.
* Broadcast use cases require an API-triggered Marketing campaign; individual use cases require an API-triggered Transactional campaign.

**Terminology:**

* Canonical name: Live activity — Acronym: n/a — variants: Live activities
* Synonyms: "broadcast use cases" = "audience-based updates sent at scale"
* Synonyms: "individual use cases" = "1:1 real-time updates per user"
* Do not confuse: "API-triggered Marketing" (broadcast, audience-based) ≠ "API-triggered Transactional" (individual, 1:1)
* Do not confuse: "Live activity" (persistent, continuously updatable presence) ≠ "traditional push notifications" (deliver one-time alerts)

**FAQ:**

* **Q: Which devices show Live activities?** — The page describes Live activities on the iPhone Lock Screen and Dynamic Island, and as Live Updates on Android.
* **Q: How are Live activities initiated?** — Only via API-triggered campaigns, with all personalization performed through your own payload.
* **Q: When should I use API-triggered Marketing versus API-triggered Transactional?** — Marketing for broadcast, audience-based use cases such as sports scores or flight status; Transactional for individual 1:1 use cases such as order tracking or booking confirmations.
* **Q: What are the quick start steps?** — Create a mobile configuration for your iOS or Android app, integrate the Adobe Experience Platform Mobile SDK on iOS (Android uses the standard FCM registration token), create a Live activity through an API-triggered campaign, then track the impact with built-in reports.

**Personas:**

* **marketer:** Can start, update, and end Live activities programmatically through API-triggered campaigns in Adobe Journey Optimizer. Can select API-triggered Marketing for broadcast use cases, such as sports scores and flight status updates. Can select API-triggered Transactional for individual use cases, such as order tracking and booking confirmations. Where: "Guardrails".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Set up your environment by creating a mobile configuration.
* **Success check:** You can start measuring the impact of your Live activity with built-in reports.
* **Next:** Integrate with the Adobe Experience Platform Mobile SDK to enable real-time, dynamic updates on the Lock Screen and Dynamic Island on iOS (Android uses the standard FCM registration token): [Configure the Live activities channel](/help/using/mobile-live/mobile-live-configuration-sdk.md); Use API-triggered campaigns in Journey Optimizer to start your Live activity: [Create a Live activity message](/help/using/mobile-live/create-mobile-live.md)

+++

<!-- ai-section-version: 1 | source-hash: c6be65ca -->
