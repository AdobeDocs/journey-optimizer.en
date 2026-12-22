---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page helps you find the Journey Optimizer REST API you need by task, set up authentication, and go to the API reference and the matching user guide.

**Intents:**

* Find the Journey Optimizer REST API that matches a task, such as triggering a message from your own system.
* Set up authentication for Journey Optimizer APIs, starting with a project in Adobe Developer Console.
* Know which values to send with each API call, including the sandbox name.
* Go from an API reference to the matching user guide.
* Find where to look for authentication, permission, and area-specific API errors.

**Glossary:**

* **Journey Optimizer REST APIs** *(product-specific)*: APIs that let you automate operations that you would otherwise perform in the user interface, such as triggering a message from your own system or managing content and suppression lists programmatically.
* **Journey Optimizer API portal**: where the complete reference is, with request and response schemas and an interactive console.
* **Adobe Developer Console**: where you create the project for your integration.
* **Product profile**: the profile linked to your integration.
* **Decision Management APIs** *(product-specific)*: legacy APIs to manage offers, placements, and decisions.
* **Object Copy API** *(product-specific)*: a deprecated API; to copy objects between sandboxes, the page points to sandbox tooling.

**Guardrails:**

* All Journey Optimizer APIs use OAuth Server-to-Server authentication. The JWT method is deprecated.
* API calls run against one sandbox.

**Prerequisites and permissions:**

* A project in Adobe Developer Console with the Journey Optimizer API added to it.
* The permissions required by each endpoint, added by your administrator to the product profile linked to your integration.
* The access token, API key, organization ID, and sandbox name, sent with each call.

**Applicability:**

* Simulations API: not supported for Orchestrated campaigns. Use the preview and proof workflow in the Orchestrated campaigns user interface instead.

**Terminology:**

* Canonical name: Journey Optimizer REST APIs — variants: Journey Optimizer APIs. Acronym: AJO (Adobe Journey Optimizer).
* Do not confuse: "Interactive Message Execution API" (trigger a transactional or marketing message from your system) ≠ "Campaigns API" (retrieve and filter Action campaigns) ≠ "Orchestrated campaigns API" (listed with Dataset validation to validate datasets, trigger, and monitor Orchestrated campaigns).
* Do not confuse: "Decisioning API" (manage decision items, collections, strategies, and rules, Experience Decisioning) ≠ "Offer Library API reference" (manage offers, placements, and decisions, Decision Management, legacy) ≠ "Decisioning migration API" (migrate Decision Management entities to Decisioning).
* Do not confuse: "Capping and throttling API" (protect external systems called by journeys) ≠ "Journeys API" (list and retrieve journeys).

**FAQ:**

* **Which authentication method do Journey Optimizer APIs use?** All Journey Optimizer APIs use OAuth Server-to-Server authentication. The JWT method is deprecated.
* **What do I send with each call?** The access token, API key, organization ID, and sandbox name.
* **Can I use the Simulations API for Orchestrated campaigns?** No. The Simulations API is not supported for Orchestrated campaigns. Use the preview and proof workflow in the Orchestrated campaigns user interface instead.
* **How do I copy objects between sandboxes?** The Object Copy API is deprecated. Use sandbox tooling.
* **Where is the complete API reference?** On the Journey Optimizer API portal, with request and response schemas and an interactive console.
* **Where do I find help for authentication and permission errors?** See Fix common errors in Make your first API call.

**Best practices:**

* Use a development sandbox while you test.
* If you use the Decisioning capability, use the Experience Decisioning APIs instead of the legacy Decision Management APIs.

**Related pages:**

* To walk through your first call: [Make your first API call](/help/using/configuration/first-api-call.md)
* To trigger a message from your system: [Work with API-triggered campaigns](/help/using/campaigns/api-triggered-campaigns.md)
* To trigger a message from your system: [High throughput mode](/help/using/campaigns/api-triggered-high-throughput.md)
* To retrieve and filter Action campaigns: [Get started with campaigns](/help/using/campaigns/get-started-with-campaigns.md)
* To list and retrieve journeys: [Journeys](/help/using/building-journeys/journey.md)
* To protect external systems called by journeys: [Capping](/help/using/configuration/capping.md)
* To protect external systems called by journeys: [Throttling](/help/using/configuration/throttling.md)
* To protect external systems called by journeys: [External systems](/help/using/configuration/external-systems.md)
* For content templates: [Content templates](/help/using/content-management/content-templates.md)
* For fragments: [Fragments](/help/using/content-management/fragments.md)
* To exclude email addresses or domains from sending: [Manage the suppression list](/help/using/configuration/manage-suppression-list.md)
* For Orchestrated campaigns: [Get started with Orchestrated campaigns](/help/using/orchestrated/gs-orchestrated-campaigns.md)
* To validate datasets for Orchestrated campaigns: [Enable datasets](/help/using/orchestrated/manual-schema.md)
* To manage loyalty challenges and their state: [Loyalty challenges APIs](/help/using/loyalty-challenges/loyalty-challenges-api.md)
* To manage decision items, collections, strategies, and rules: [Decisioning API](/help/using/experience-decisioning/api-reference/getting-started.md)
* For Experience Decisioning: [Get started with Experience Decisioning](/help/using/experience-decisioning/gs-experience-decisioning.md)
* For Decision Management (legacy): [Decision Management API developer guide](/help/using/offers/api-reference/getting-started.md)
* To migrate Decision Management entities to Decisioning: [Decisioning migration API](/help/using/experience-decisioning/decisioning-migration-api.md)
* For the benefits of migrating Decision Management entities to Decisioning: [Benefits of migrating to Decisioning](/help/using/experience-decisioning/migrate-to-decisioning.md)
* To copy objects between sandboxes: [sandbox tooling](/help/using/configuration/copy-objects-to-sandbox.md)
* For the full implementation path, including SDKs, events, and custom actions: [Get started for developers](/help/using/start/path/developer.md)
* For API-triggered campaign and Action campaign errors: [Campaign errors](/help/using/campaigns/campaign-errors.md)
* For journey errors: [Error codes reference](/help/using/building-journeys/error-codes-reference.md)
* For custom action errors: [Troubleshoot custom actions](/help/using/action/troubleshoot-custom-action.md)
* For content template errors: [Content authoring errors](/help/using/content-management/content-authoring-errors.md)
* For fragment and AEM content errors: [Fragments and AEM content errors](/help/using/content-management/fragments-errors.md)
* For simulation and proof errors: [Proof and simulation errors](/help/using/content-management/proof-simulation-errors.md)
* For Orchestrated campaign errors: [Orchestrated campaign errors](/help/using/orchestrated/orchestrated-campaign-errors.md)
* For Experience Decisioning errors: [Understand and troubleshoot item selection](/help/using/experience-decisioning/decisioning-troubleshooting.md)
* To integrate with other solutions: [Integrate with other solutions](/help/using/integrations/ajo-integrations.md)
* For custom actions in journeys: [Custom actions in journeys](/help/using/action/about-custom-action-configuration.md)
* To manage custom channel API credentials: [Manage custom channel API credentials](/help/using/custom-channel/custom-channel-api-credentials.md)
* To configure SMS webhooks: [Configure SMS webhooks](/help/using/mobile/mobile-webhook.md)

**Personas:**

* **developer:** Can authenticate Journey Optimizer API calls with OAuth Server-to-Server, after creating a project in Adobe Developer Console and adding the Journey Optimizer API to it. Can send the access token, API key, organization ID, and sandbox name with each call. The page states that API calls run against one sandbox and that the JWT method is deprecated. Where: "Before you start".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Create a project in Adobe Developer Console and add the Journey Optimizer API to it.
* **Next:** To walk through your first call: [Make your first API call](/help/using/configuration/first-api-call.md)

+++

<!-- ai-section-version: 1 | source-hash: 99144820 -->
