---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains when Integrations in Adobe Journey Optimizer can call an external system over HTTP, lists operational guardrails and limitations, and links to sample, Adobe-tested configurations for third-party vendors.

**Intents:**

* Check whether an external system can be used with Integrations in Adobe Journey Optimizer.
* Apply the operational guardrails when you configure an integration with a vendor from this guide or a similar vendor.
* Review the limitations and exclusions of Integrations before you design a vendor integration.
* Find the vendor pattern for a content management system, a loyalty and rewards platform, a templates, personalization and recommendations platform, a data, weather, and operations platform, or a reviews, consent, and social platform.

**Glossary:**

* **Integrations** *(product-specific)*: The Adobe Journey Optimizer feature used to call external systems over HTTP when each system exposes an API endpoint that suits your use case and is compatible with how Integrations issues requests and consumes responses.

**Guardrails:**

* Integrations supports mapping from JSON and HTML responses only. Responses in any other format are not supported. Design calls so the API returns JSON or HTML suitable for mapping at authoring time.
* Write-back and batch exports are not supported.
* The vendor patterns of this guide assume read-oriented calls suitable for personalization.
* Request and map only the attributes you need. Smaller responses reduce latency and limit exposure of sensitive data.
* Prefer stable, single-resource retrieval (for example one entry, product, or member) over broad list or pagination endpoints when the product expects targeted lookups.
* Respect the vendor's rate limits. Configure timeout, retry, and cache policy for your channel (for example batch email vs transactional sends) and validate under load.
* Store and rotate tokens, API keys, and OAuth credentials according to your organization's policies. Do not embed secrets in message content.
* Vendor APIs, hosts, rate limits, and JSON or HTML response shapes can change. Confirm endpoints, authentication, and field mapping with the vendor's current documentation and your subscription.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO

**FAQ:**

* **Can Integrations be used with a third-party platform that is not listed on the page?** The list of third-party solutions is illustrative, not exhaustive. Other platforms may be used where they satisfy product requirements.

**Related pages:**

* For the complete workflow of Integrations: Work with Integrations (integrations/integrations.md)
* For content management system vendor patterns: Contentful, Sitecore, Salsify, Contentstack, Akeneo, Magnolia (integrations/vendor-integration.md)
* For loyalty and rewards vendor patterns: Voucherify, Talon.One, Antavo, Salesforce Loyalty, Capillary (integrations/vendor-integration.md)
* For templates, personalization and recommendations vendor patterns: Stensul, Marigold, Adobe Target Recommendations (integrations/vendor-integration.md)
* For data, weather, and operations vendor patterns: AccuWeather, ShipStation, RevenueCat, Databricks (integrations/vendor-integration.md)
* For reviews, consent, and social vendor patterns: Bynder, Trustpilot, Bazaarvoice, OneTrust, Meta, Aprimo, Epsilon (Epsilon3) (integrations/vendor-integration.md)

**Personas:**

* **marketer:** Can use the grouped links to jump to the vendor pattern for a content management system, a loyalty and rewards platform, or a templates, personalization and recommendations platform. Can use the grouped links to jump to the vendor pattern for a data, weather, and operations platform, or a reviews, consent, and social platform. The page states that the third-party solutions list is illustrative, not exhaustive. Where: "Quick navigation".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Use the grouped links to jump to the relevant vendor pattern.

+++

<!-- ai-section-version: 1 | source-hash: 008a4d12 -->
