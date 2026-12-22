---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page compares Journeys, Action campaigns, and API-triggered campaigns by execution style, data needs, and use case, with a decision guide, so you can choose the right approach for each marketing use case in Adobe Journey Optimizer.

**Intents:**

* Choose between Journeys, Action campaigns, and API-triggered campaigns for a given marketing use case.
* Decide between an API-triggered campaign (single message) and a Unitary event journey (multi-step orchestration) when an external system triggers the message.
* Compare the channels available in Journeys, Action campaigns, and API-triggered campaigns.
* Compare advanced capabilities such as wait activities, conditional branching, send-time optimization, and A/B testing across the three approaches.
* Identify when a complex batch workflow with advanced segmentation, multi-entity data, or exact pre-send counts calls for Orchestrated campaigns.

**Glossary:**

* **Journeys** *(product-specific)*: Real-time, multi-step 1:1 orchestration driven by customer behavior, where each profile moves at its own pace and maintains individual state and context. Entry is through events, audiences, qualifications, or business events.
* **Action campaigns** *(product-specific)*: Scheduled or recurring activations to audiences, one-time or recurring, with batch execution in which the audience is processed together at send time. Also used for inbound, edge-based personalization.
* **API-triggered campaigns** *(product-specific)*: On-demand delivery of event-driven or transactional messages, triggered by an API call from an external system with payload data.
* **Unitary event journey** *(product-specific)*: A journey in which an external system sends a unitary event via API; the event is ingested via Experience Platform ingestion and the journey orchestrates follow-up steps.
* **Orchestrated campaigns** *(product-specific)*: Campaigns with Hub-side batch execution and multi-entity relational data. They are not included in the comparison tables of this page and have dedicated guidance.
* **Stateless execution**: Execution of Action campaigns and API-triggered campaigns (per call), in which no context is maintained, as opposed to Journeys, which maintain customer state for real-time actions.
* **Active listening** *(product-specific)*: Built-in Journeys behavior in which inaction for a defined period can also trigger the next step, not just explicit events.

**Guardrails:**

* In-app, Web, Code-based, Content cards, Direct mail, LINE, and WhatsApp are not available in API-triggered campaigns. Email, Push, and Mobile messages are available in Journeys, Action campaigns, and API-triggered campaigns. Custom channels are available in API-triggered campaigns for Marketing only. iOS Live activities are available in API-triggered campaigns only.
* Multi-step workflows, wait activities, conditional branching, and send-time optimization are available in Journeys and not in Action campaigns or API-triggered campaigns.
* Real-time triggers are not available in Action campaigns. A/B testing is not available in API-triggered campaigns.
* In Journeys, API triggering is available for unitary event journeys only (event sent via API). API triggering is not available in Action campaigns.
* Multi-entity data, exact pre-send counts, and on-demand segmentation are not available in Journeys, Action campaigns, or API-triggered campaigns.
* In a single campaign, you can add up to 10 inbound channel actions (Code-based experience, In-app, Content Card, Web), using targeting rules to create message variants based on audience membership or profile attributes.

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Experience Platform, Platform
* Canonical name: Federated Audience Composition — Acronym: FAC
* Canonical name: Unitary event journey — variants: Unitary (event-based) Journeys, Journeys (Unitary event), unitary journeys
* Canonical name: Send-Time Optimization — Acronym: STO — variants: Send-time optimization

**FAQ:**

* **Can I combine journeys and campaigns in my marketing strategy?** Yes. Many organizations use Journeys for behavioral, real-time engagement, Action campaigns for scheduled communications or inbound activations, API-triggered campaigns for transactional messages, and Orchestrated campaigns for complex, data-intensive batch campaigns. Use the right tool for each use case rather than forcing one approach for everything.
* **Can I convert a campaign to a journey or vice versa?** No, you must rebuild the experience in the appropriate format. You can reuse content, audiences, and logic concepts.
* **Which approach is easier to build?** Action campaigns are typically the simplest, followed by API-triggered campaigns, then Journeys (more complex with multi-step logic).
* **Which scales better for large audiences?** All three can scale well. Read Audience Journeys and Action campaigns are optimized for large batch audiences, while Unitary (event-based) Journeys process profiles individually as events occur, so scale depends on event volume and throughput.
* **Can I use the same audience across journeys and campaigns?** Yes. Audiences created in Adobe Experience Platform can be used in Journeys, Action campaigns, and Orchestrated campaigns. API-triggered campaigns are payload-driven and do not use pre-built audiences the same way.
* **What should I use when an external system triggers a message?** Use API-triggered campaigns for a single message, or a Unitary event journey if you need multi-step orchestration after the API-sent event.

**Examples:**

* Journeys: welcome new customers with multi-step onboarding, cart abandonment with a reminder sequence, loyalty tier upgrade, re-engagement of inactive users triggered by audience qualification, and a flash sale triggered by a business event (Journeys with Business Event).
* Journeys, cart abandonment flow: Customer A abandons a cart, waits 2 hours, has no purchase, receives a reminder, then goes through a Purchased? check and ends; Customer B abandons a cart, waits 2 hours, has already purchased, and ends immediately.
* Action campaigns: monthly newsletters, promotional announcements, product launches, and seasonal greetings. For example, on Monday at 9 AM a newsletter is sent to 100,000 subscribers, who all receive it simultaneously.
* API-triggered campaigns: order confirmations triggered by an e-commerce system after purchase, shipping notifications triggered by a logistics system, account alerts triggered by a fraud detection system, and password resets triggered by user action in an application.

**Related pages:**

* For Orchestrated campaigns, which are not part of this comparison: [Get started with Orchestrated campaigns](/help/using/orchestrated/gs-orchestrated-campaigns.md)
* For how unitary journeys ingest the event: [Experience Platform ingestion](/help/using/event/additional-steps-to-send-events-to-journey.md)
* For ad-hoc audience composition in Orchestrated campaigns: [Learn how to build your first rule](/help/using/orchestrated/build-query.md)
* For querying an enterprise data warehouse without importing sensitive data: [Learn about Federated Audience Composition](/help/using/audience/federated-audience-composition.md)
* For wait activities and active listening in Journeys: [Learn about wait activities](/help/using/building-journeys/wait-activity.md)
* For frequency capping in Journeys: [Learn about journey capping](/help/using/conflict-prioritization/journey-capping.md)
* For percentage-based audience splitting in Journeys: [Learn about percentage split](/help/using/building-journeys/condition-activity.md)
* For validating journey logic with test profiles before publishing: [Learn about test mode](/help/using/building-journeys/testing-the-journey.md)
* For multi-surface inbound delivery in campaigns: [Add multiple inbound actions](/help/using/delivery/multiple-inbound-actions.md)
* To start building Journeys: [Get started with Journeys](/help/using/building-journeys/journey.md)
* To choose a journey type: [Journey types: choose the right one](/help/using/building-journeys/journey-types-selection.md)
* To start building Action and API-triggered campaigns: [Get started with Campaigns](/help/using/campaigns/get-started-with-campaigns.md)
* For Orchestrated campaigns channel availability: [Channels in journeys & campaigns](/help/using/channels/gs-channels.md)
* For common journey questions: [Journey FAQ](/help/using/building-journeys/journey-faq.md)
* For common Orchestrated campaigns questions: [Orchestrated campaigns FAQ](/help/using/orchestrated/orchestrated-campaigns-faq.md)

**Personas:**

* **marketer:** Can follow the decision tree to choose Journeys, Action campaigns, API-triggered campaigns, or Orchestrated campaigns based on the execution requirement. Can choose API-triggered campaigns for a single message, or a Unitary event journey for multi-step orchestration, when an external system triggers the message. Can validate the choice in the table that maps each need to a recommended approach. Where: "Decision guide".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Follow the decision tree to choose the right approach for each use case.
* **Next:** When you are ready to start building Journeys: [Get started with Journeys](/help/using/building-journeys/journey.md); When you are ready to start building Action and API-triggered campaigns: [Get started with Campaigns](/help/using/campaigns/get-started-with-campaigns.md)

+++

<!-- ai-section-version: 1 | source-hash: a62960dc -->
