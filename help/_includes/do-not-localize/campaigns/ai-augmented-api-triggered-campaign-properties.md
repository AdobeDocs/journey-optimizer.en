---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to create an API triggered campaign and define its properties: campaign type, name, description, tags and access labels.

**Intents:**

* Create an API triggered campaign from the API triggered tab of the Campaigns menu.
* Choose between the API triggered - Marketing and API triggered - Transactional campaign types.
* Enable High Throughput mode for a transactional API triggered campaign.
* Enter a name and a description for the campaign in the Properties tab.
* Assign Adobe Experience Platform Unified Tags to classify the campaign and improve search from the campaigns list.
* Limit access to the campaign with access labels from the Manage access button.

**Glossary:**

* **API triggered - Marketing** *(product-specific)*: the API triggered campaign type used to send personalized marketing communications to targeted audiences.
* **API triggered - Transactional** *(product-specific)*: the API triggered campaign type aimed at sending transactional messages, that is, messages sent out following an action performed by an individual.
* **High Throughput mode** *(product-specific)*: a mode you can enable for transactional API triggered campaigns, designed for large-scale, real-time messaging, that provides higher availability with lower latency.
* **Tags** *(product-specific)*: the field used to assign Adobe Experience Platform Unified Tags to the campaign, to classify it and improve search from the campaigns list.
* **Access labels** *(product-specific)*: labels used to limit access to the campaign, added from the Manage access button.

**Guardrails:**

* High Throughput mode supports up to 5000 transactions per second.
* High Throughput mode is currently available only for the email channel, across all regions except Switzerland.
* When High Throughput mode is enabled, only High Throughput channel configurations can be selected.

**Prerequisites and permissions:**

* High Throughput mode: only available for organizations that have purchased the Adobe High throughput transactional messaging add-on offering. Contact your Adobe representative for more details.

**Terminology:**

* Canonical name: API triggered campaign. Campaign types: API triggered - Marketing, API triggered - Transactional.
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform.
* Canonical name: Object Level Access Control — Acronym: OLAC.
* Do not confuse: "API triggered - Marketing" (personalized marketing communications to targeted audiences) ≠ "API triggered - Transactional" (messages sent out following an action performed by an individual).
* Do not confuse: "High Throughput mode" (a mode of transactional API triggered campaigns) ≠ "High Throughput channel configurations" (the only channel configurations that can be selected when the mode is enabled).

**FAQ:**

* **Where do I create an API triggered campaign?** Browse to the Campaigns menu, select the API triggered tab, then select Create campaign and choose the campaign type.
* **Which campaign type should I select?** Select API triggered - Marketing to send personalized marketing communications to targeted audiences, or API triggered - Transactional to send messages following an action performed by an individual.
* **Why assign tags to an API triggered campaign?** Adobe Experience Platform Unified Tags let you easily classify the campaign and improve search from the campaigns list.
* **Why can I not select my usual channel configuration with High Throughput mode?** When High Throughput mode is enabled, only High Throughput channel configurations can be selected.
* **How do I restrict who can access the campaign?** Add access labels from the Manage access button, and make sure to select only labels you have permission for.
* **What do I do after defining the campaign properties?** Once your campaign configuration and content are ready, you can configure its action.

**Examples:**

* API triggered - Transactional: messages sent following a password reset request or a cart purchase.

**Best practices:**

* Access labels: make sure to select only labels you have permission for.

**Related pages:**

* To work with High Throughput mode and set up High Throughput resources: [Learn how to work with the High Throughput mode](/help/using/campaigns/api-triggered-high-throughput.md)
* For other guardrails and limitations of API triggered campaigns: [API triggered campaign guardrails](/help/using/campaigns/api-triggered-campaigns.md)
* To work with tags: [Learn how to work with tags](/help/using/start/search-filter-categorize.md)
* To add access limitations with access labels: [Learn more about Object Level Access Control](/help/using/administration/object-based-access.md)

**Personas:**

* **developer:** Can create an API triggered campaign from the API triggered tab of the Campaigns menu, as API triggered - Marketing or API triggered - Transactional. Can enter its name and description, assign Adobe Experience Platform Unified Tags, and limit access with access labels from the Manage access button. The page states that High Throughput mode supports up to 5000 transactions per second and is currently available only for the email channel. Where: "Define the API triggered campaign properties".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Browse to the Campaigns menu and select the API triggered tab.
* **Next:** Once your campaign configuration and content are ready, you can configure its action: [Configure the API triggered campaign action](/help/using/campaigns/api-triggered-campaign-action.md)

+++

<!-- ai-section-version: 1 | source-hash: a81ceafe -->
