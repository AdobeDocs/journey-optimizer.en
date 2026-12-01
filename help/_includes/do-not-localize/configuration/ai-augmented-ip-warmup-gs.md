---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The page explains how the IP warmup plan feature of Journey Optimizer lets you progressively increase the volume of emails sent to avoid being marked as spam, and lists the key steps to implement an IP warmup plan.

**Intents:**

* Understand why Internet service providers (ISPs) can mark emails sent from a new platform as spam.
* Create one or more campaigns with the IP warmup option enabled.
* Create an IP warmup plan in Journey Optimizer and upload the Excel sheet prepared with the help of your deliverability consultant.
* Select a campaign for each phase of the IP warmup plan and activate the corresponding runs.
* Watch the how-to video to learn how to create and execute an IP warmup plan.

**Glossary:**

* **IP warmup plan** *(product-specific)*: A feature, available in the Administration menu, that lets you progressively increase the volume of emails sent, automates volume management and simplifies the warmup process without requiring complex journey configurations.

**Guardrails:**

* The IP warmup plan capability can only be enabled on production-type sandboxes.

**Terminology:**

* Canonical name: Internet service provider — Acronym: ISP — variants: Internet service providers, ISPs
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: IP warmup plan — variants: IP warm-up plan

**FAQ:**

* **Why can emails sent from a new platform be marked as spam?** When emails are sent using a new platform, ISPs are suspicious of IP addresses that are not recognized, and if large volumes of emails are suddenly sent, the ISPs often mark them as spam.
* **How can I avoid being marked as spam when sending from a new platform?** You can progressively increase the volume sent using the IP warmup plan feature.
* **Where is the IP warmup plan feature in Journey Optimizer?** It is an option in the Administration menu.
* **On which sandboxes can the IP warmup plan capability be enabled?** It can only be enabled on production-type sandboxes.
* **What do I upload when I create an IP warmup plan?** The Excel sheet prepared with the help of your deliverability consultant.
* **Do I need complex journey configurations to warm up IPs?** No. The IP warmup plan feature simplifies the warmup process without requiring complex journey configurations.

**Related pages:**

* Before implementing an IP warmup plan, to learn about deliverability fundamentals, reputation building, and best practices: [IP warmup deliverability guide](/help/using/configuration/ip-warmup-deliverability-guide.md)
* To create campaigns with the IP warmup option enabled: [Create IP warmup campaigns](/help/using/configuration/ip-warmup-campaign.md)
* To create an IP warmup plan and upload the Excel sheet: [Create an IP warmup plan](/help/using/configuration/ip-warmup-plan.md)
* To select a campaign for each phase and activate the corresponding runs: [Run the IP warmup plan](/help/using/configuration/ip-warmup-execution.md)

**Personas:**

* **admin:** Can progressively increase the volume sent using the IP warmup plan feature, an option in the Administration menu. Can create an IP warmup plan and upload the Excel sheet prepared with the help of your deliverability consultant. Can select a campaign for each phase of the plan and activate the corresponding runs. The page states that this capability can only be enabled on production-type sandboxes. Where: "Get started with IP warmup plans".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Create one or more campaigns with the IP warmup option enabled.
* **Previous:** Before implementing your IP warmup plan, to learn about deliverability fundamentals, reputation building, and best practices: [IP warmup deliverability guide](/help/using/configuration/ip-warmup-deliverability-guide.md)

+++

<!-- ai-section-version: 1 | source-hash: 6d02cbbb -->
