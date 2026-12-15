---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to browse Adobe Experience Platform audiences in the Audience Portal, describes the methods used to generate audiences, and explains how to target audiences in Journey Optimizer journeys and campaigns.

**Intents:**

* Open the Audience Portal from the Customer > Audiences menu to manage, find, and explore audiences.
* Use the Audience Portal dashboard to see overlaps between important audiences and explore audience trends, such as audience size changes across a given time period.
* Choose a method to generate audiences: segment definitions, custom upload, audience composition, or Federated Audience Composition.
* Select audiences when building journeys or creating campaigns.
* Monitor your Engageable Profiles count.

**Glossary:**

* **Audience:** A collection of people who share similar behaviors and/or characteristics, centrally configured and maintained on Adobe Experience Platform using the Adobe Experience Platform Segmentation Service, and accessible within Journey Optimizer to be activated in journeys and campaigns.
* **Audience Portal** *(product-specific)*: The place, available from the Customer > Audiences menu, where you can manage, find, and explore audiences with standardized labeling, governance controls, searchable folders, and tags. It includes a dashboard that visually shows overlaps between important audiences.
* **Segment definition:** A definition created using Adobe Experience Platform Segmentation Service, from which audiences are generated. Audiences generated from segment definitions are refreshed at different times depending on their evaluation type.
* **Streaming Segmentation:** An evaluation type in which audiences are updated in real time as new data flows in.
* **Batch Segmentation:** An evaluation type in which audiences are refreshed every 24 hours, capturing a snapshot of profiles at a fixed interval. When used in journeys, newly qualified segment members may not appear until the next snapshot.
* **Edge Segmentation:** An evaluation type in which audiences are evaluated instantaneously on the edge, allowing for real-time personalization.
* **Custom upload** *(product-specific)*: A method to import an audience using a CSV file.
* **Audience composition** *(product-specific)*: A composition workflow that combines existing audiences into a visual canvas and applies actions such as rank, split, join to create new audiences.
* **Federated Audience Composition** *(product-specific)*: A method to federate datasets directly from your existing data warehouse to build and enrich Adobe Experience Platform audiences and attributes all in one system.
* **Engageable Profiles** *(product-specific)*: A license metric of your organization. Profiles engaged through an audience activation, whether in a journey, campaign, or decisioning activity, count toward it.

**Guardrails:**

* Custom upload audiences are not supported for inbound channels (in-app messages, web and code-based experiences).
* Each profile engaged through an audience activation is counted once per sandbox over a rolling 12-month window toward the Engageable Profiles license metric.

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Federated Audience Composition — Acronym: FAC
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform Segmentation Service — variants: Segmentation Service, Adobe Experience Platform Segmentation service

**FAQ:**

* **Where do I find the Audience Portal?** The Audience Portal is available from the Customer > Audiences menu.
* **What methods can be used to generate audiences?** Audiences can be generated using segment definitions, custom upload (a CSV file), audience composition, or Federated Audience Composition.
* **How often are audiences generated from segment definitions refreshed?** It depends on their evaluation type: Streaming Segmentation updates audiences in real time as new data flows in, Batch Segmentation refreshes them every 24 hours, and Edge Segmentation evaluates them instantaneously on the edge.
* **Why might newly qualified segment members not appear in a journey right away?** With Batch Segmentation, newly qualified segment members may not appear until the next snapshot when the audience is used in journeys.
* **Can I use a custom upload audience with in-app messages?** No. Custom upload audiences are not supported for inbound channels (in-app messages, web and code-based experiences).
* **Do profiles engaged through an audience activation count toward the Engageable Profiles license metric?** Profiles engaged through an audience activation, whether in a journey, campaign, or decisioning activity, count toward your organization's Engageable Profiles license metric, once per sandbox over a rolling 12-month window.

**Related pages:**

* For the timing of segment membership when Batch Segmentation audiences are used in journeys: [Learn more about timing](/help/using/building-journeys/audience-qualification-events.md)
* To build segment definitions: [Learn how to build segment definitions](/help/using/audience/creating-a-segment-definition.md)
* To create audiences by importing a CSV file: [Learn how to create Custom Upload audiences](/help/using/audience/custom-upload.md)
* For audience activation in journeys and campaigns, including the guardrails for custom upload audiences: [Learn more about Audience activation in Journey Optimizer](/help/using/audience/target-audiences.md)
* To combine existing audiences in a composition workflow: [Learn how to work with audience composition](/help/using/audience/get-started-audience-orchestration.md)
* To build audiences from your data warehouse: [Learn how to work with Federated Audience Composition](/help/using/audience/federated-audience-composition.md)
* To check how many profiles count toward the Engageable Profiles license metric: [Monitor your Engageable Profiles count](/help/using/audience/license-usage.md)

**Personas:**

* **marketer:** Can open the Audience Portal from the Customer > Audiences menu to manage, find, and explore audiences. Can generate audiences using segment definitions, custom upload, audience composition, or Federated Audience Composition. Can import an audience using a CSV file with custom upload. Can select audiences when building journeys or creating campaigns. The page states that custom upload audiences are not supported for inbound channels (in-app messages, web and code-based experiences). Where: "Audience types".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Open the Audience Portal from the Customer > Audiences menu.

+++

<!-- ai-section-version: 1 | source-hash: 8b25a9d3 -->
