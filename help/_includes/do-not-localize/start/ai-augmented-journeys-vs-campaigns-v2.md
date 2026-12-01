---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page compares Journeys, Action campaigns and API-triggered campaigns in Adobe Journey Optimizer so you can choose the right approach for each marketing use case.

**Intents:**

* Use a Journey when each customer needs to move at their own pace, receiving messages based on what they do, waiting, then reacting to their next action.
* Use an Action campaign to send a message to a group of people on a schedule, or for inbound channel activations (in-app, web, content cards, code-based) for low-latency edge personalization.
* Use an API-triggered campaign when an external system needs to trigger a single on-demand message immediately.
* Use a Unitary event journey when a trigger from an external system needs to kick off a multi-step flow.
* Go to the Orchestrated campaigns documentation for a complex batch workflow with advanced segmentation, multi-entity data, or exact pre-send counts.
* Compare channel and capability availability across Journeys, Action campaigns and API-triggered campaigns.

**Glossary:**

* **Journey** *(product-specific)*: A canvas where each profile travels their own path at their own pace. Journey Optimizer tracks where each person is in the flow and reacts in real time to their behavior: an action they take, a period of inactivity, or a change in their profile. Execution style: 1:1 orchestration.
* **Campaign** *(product-specific)*: Executes a single action, either to everyone in an audience at once, or on demand when called by an external system. There is no canvas and no per-profile state: all profiles are processed identically.
* **Action campaign** *(product-specific)*: A campaign that delivers to a scheduled audience (one-time or recurring) and also supports multi-surface inbound delivery, with targeting rules to create message variants based on audience membership or profile attributes. Execution style: batch execution, with the audience processed together at send time.
* **API-triggered campaign** *(product-specific)*: A campaign that fires immediately when an external system calls the API, with message personalization driven by the payload data sent in that call. Execution style: on-demand execution.
* **Unitary event journey** *(product-specific)*: A journey that processes profiles individually as events occur, so scale depends on event volume and throughput.
* **Orchestrated campaigns** *(product-specific)*: Campaigns with distinct architectural characteristics (Hub-side batch execution, multi-entity relational data). They are not included in the comparison on this page.

**Guardrails:**

* Action campaigns: up to 10 inbound channel actions per campaign.
* Email, push, mobile messages, LINE and WhatsApp are supported by Journeys, Action campaigns and API-triggered campaigns.
* In-app is available in Journeys, Action campaigns and API-triggered campaigns. Web, Code-based, Content cards and Direct mail are available in Journeys and Action campaigns, and not in API-triggered campaigns.
* Multi-step workflows, wait activities, conditional branching and send-time optimization are available in Journeys only, not in Action campaigns or API-triggered campaigns.
* Real-time triggers are available in Journeys and API-triggered campaigns, not in Action campaigns.
* API triggering is available in API-triggered campaigns and in Journeys (unitary event only), not in Action campaigns.
* A/B testing is available in Journeys and Action campaigns, not in API-triggered campaigns.
* Approval workflows are available in Journeys, Action campaigns and API-triggered campaigns.
* Multi-entity data and exact pre-send counts are not available in Journeys, Action campaigns or API-triggered campaigns.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Send-Time Optimization — Acronym: STO — variants: Send-time optimization
* Canonical name: Unitary event journey — variants: Unitary (event-based) Journeys, Journeys (Unitary event)

**FAQ:**

* **Can I combine journeys and campaigns in my marketing strategy?** Yes. Many organizations use all approaches for different scenarios: Journeys for behavioral, real-time engagement, Action campaigns for scheduled communications or inbound activations, API-triggered campaigns for transactional messages, and Orchestrated campaigns for complex, data-intensive batch campaigns.
* **Can I convert a campaign to a journey or vice versa?** No, you must rebuild the experience in the appropriate format. However, you can reuse content, audiences, and logic concepts.
* **Which approach is easiest to build?** Action campaigns are typically the simplest (a single touchpoint delivered to an audience), followed by API-triggered campaigns, then Journeys, which require more design work due to multi-step logic.
* **Which scales better for large audiences?** All three can scale well; the right choice depends on your pattern. Read Audience Journeys and Action campaigns are optimized for large batch audiences. Unitary (event-based) Journeys process profiles individually as events occur, so scale depends on event volume and throughput.
* **Can I use the same audience across journeys and campaigns?** Yes. Audiences created in Adobe Experience Platform can be used in Journeys, Action campaigns, and Orchestrated campaigns. API-triggered campaigns are payload-driven and do not use pre-built audiences the same way.

**Examples:**

* Journeys, cart abandonment: Customer A abandoned a cart; after a 2-hour wait with no purchase, Customer A receives a reminder, then the journey checks whether a purchase was made before it ends. Customer B abandoned a cart, waits 2 hours, has already purchased, and ends immediately. Each customer experiences a different timeline based on what they actually do.
* Campaigns: Monday 9 AM, send a newsletter to 100,000 subscribers; all receive it simultaneously.
* Recommended approach per use case:
  * Welcome new customers with multi-step onboarding: Journeys (real-time entry, multiple touchpoints, conditional paths).
  * Cart abandonment with reminder sequence: Journeys (real-time trigger, wait times, conditional follow-up).
  * Re-engage inactive users based on behavior: Journeys (triggered by audience qualification, personalized path).
  * Flash sale triggered by a business event: Journeys (Business Event), a real-time trigger affecting multiple customers.
  * Monthly newsletter to subscribers: Action campaigns (scheduled message to audience).
  * Promotional announcement to all customers: Action campaigns (one-time message, immediate delivery).
  * Order confirmation or shipping alert: API-triggered campaigns (external system trigger, immediate one-shot delivery).
  * API-triggered multi-step flow: Journeys (Unitary event); the external system sends an event via API and the journey orchestrates follow-up steps.
  * Complex batch workflow with multi-entity data: Orchestrated campaigns.

**Best practices:**

* Use the right tool for each use case rather than forcing one approach for everything.

**Related pages:**

* For Orchestrated campaigns, including complex batch workflows with multi-entity data: Get started with Orchestrated campaigns (orchestrated/gs-orchestrated-campaigns.md)
* For journey types, the designer, and the workflow: Get started with Journeys (building-journeys/journey.md)
* For Action and API-triggered campaigns: Get started with Campaigns (campaigns/get-started-with-campaigns.md)
* For Orchestrated campaigns channel availability: Channels in journeys & campaigns (channels/gs-channels.md)
* To compare journey types: Journey types comparison (building-journeys/journey.md)
* To compare campaign types: Campaign types comparison (campaigns/get-started-with-campaigns.md)
* For journey questions: Journey FAQ (building-journeys/journey-faq.md)
* For Orchestrated campaigns questions: Orchestrated campaigns FAQ (orchestrated/orchestrated-campaigns-faq.md)

**Personas:**

* **marketer:** Can use a Journey for multi-step experiences like onboarding sequences, cart abandonment flows, or loyalty programs. Can use an Action campaign to send a message to a group of people on a schedule. Can use an API-triggered campaign when an external system needs to trigger a single on-demand message immediately. Can use a Unitary event journey if that trigger needs to kick off a multi-step flow. Where: "Which approach should you use?".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Compare journeys with Action campaigns and API-triggered campaigns to choose the right approach for each marketing use case.
* **Next:** When ready to start building with Journeys, for journey types, the designer, and the workflow: Get started with Journeys (building-journeys/journey.md); When ready to start building Action or API-triggered campaigns: Get started with Campaigns (campaigns/get-started-with-campaigns.md)

+++

<!-- ai-section-version: 1 | source-hash: 14b7c994 -->
