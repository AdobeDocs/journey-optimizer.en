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
* Assign Adobe Experience Platform Unified Tags to the campaign with the Tags field.
* Limit access to the campaign based on access labels from Manage access.

**Glossary:**

* API triggered - Marketing *(product-specific)*: The type of API triggered campaign used to send personalized marketing communications to targeted audiences.
* API triggered - Transactional *(product-specific)*: The type of API triggered campaign aimed at sending transactional messages, that is, messages sent out following an action performed by an individual, such as a password reset request or a cart purchase.
* High Throughput mode *(product-specific)*: A mode that can be enabled for transactional API triggered campaigns. It is designed for large-scale, real-time messaging (up to 5000 transactions per second) and provides higher availability with lower latency.
* Access labels: Labels used to limit the access to a campaign, added from Manage access at the top of the page.

**Guardrails:**

* Currently, High Throughput mode is available only for the email channel, across all regions except Switzerland.
* When High Throughput mode is enabled, only High Throughput channel configurations can be selected.
* When adding an access limitation to an API triggered campaign, make sure to select only labels you have permission for.

**Prerequisites and permissions:**

* High Throughput mode is only available for organizations that have purchased the Adobe High throughput transactional messaging add-on offering. Contact your Adobe representative for more details.

**Terminology:**

* Canonical name: Object level access control — Acronym: OLAC — variants: Object Level Access Control
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform

**FAQ:**

* **Which campaign types can I select when I create an API triggered campaign?** You can select API triggered - Marketing or API triggered - Transactional.
* **For which campaigns can I enable High Throughput mode?** For transactional API triggered campaigns, you can enable High Throughput mode.
* **Which channel and regions support High Throughput mode?** Currently, High Throughput mode is available only for the email channel, across all regions except Switzerland.
* **What do tags do for an API triggered campaign?** The Tags field assigns Adobe Experience Platform Unified Tags to the campaign, to classify campaigns and improve search from the campaigns list.
* **How do I limit who can access an API triggered campaign?** Add an access limitation based on access labels from Manage access at the top of the page, and make sure to select only labels you have permission for.

**Related pages:**

* To work with High Throughput mode: [Learn how to work with the High Throughput mode](/help/using/campaigns/api-triggered-high-throughput.md)
* To work with tags: [Learn how to work with tags](/help/using/start/search-filter-categorize.md)
* To learn about access labels: [Learn more about Object Level Access Control](/help/using/administration/object-based-access.md)
* To configure the campaign action once the campaign configuration and content are ready: [Configure the API triggered campaign action](/help/using/campaigns/api-triggered-campaign-action.md)

**Personas:**

* **developer:** Can create an API triggered campaign from the API triggered tab of the Campaigns menu, with the API triggered - Marketing or API triggered - Transactional type. Can enable High Throughput mode for transactional API triggered campaigns, designed for large-scale, real-time messaging up to 5000 transactions per second. Can enter a name and a description for the campaign in the Properties tab. Can assign Adobe Experience Platform Unified Tags to the campaign with the Tags field.The page states that High Throughput mode is currently available only for the email channel, across all regions except Switzerland. Where: "Define the API triggered campaign properties".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Browse to the Campaigns menu and select the API triggered tab.

+++

<!-- ai-section-version: 1 | source-hash: bd08646b -->
