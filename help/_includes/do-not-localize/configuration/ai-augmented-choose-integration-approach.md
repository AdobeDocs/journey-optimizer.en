---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page compares the ways to connect Journey Optimizer to your applications and systems, so you can pick the approach that fits the direction of the data and the way you want to use it.

**Intents:**

* Call a REST API from a journey, send a message through a third-party system, or use the response in the journey with a custom action.
* Retrieve data from a REST API at journey runtime with a custom action with a response or an external data source.
* Start a journey when something happens in your application with an event sent through streaming ingestion.
* Trigger a message or manage content and configuration from your own system with the Journey Optimizer API.
* Load customer data from a CRM, cloud storage, or database with a source connector, and keep it available for audiences and profiles.
* Protect the external systems that journeys call before you go live.

**Glossary:**

* **Custom action** *(product-specific)*: An approach where data goes from Journey Optimizer to your system; a custom action with a response retrieves data from a REST API at journey runtime, from your system to a journey. A technical user sets it up in Journey Optimizer.
* **External data source** *(product-specific)*: An approach where data goes from your system to a journey; a technical user sets it up in Journey Optimizer.
* **Event** *(product-specific)*: An approach where the event is sent through streaming ingestion and data goes from your system to Journey Optimizer; it is set up in Journey Optimizer and Experience Platform.
* **Journey Optimizer API**: An approach where data goes from your system to Journey Optimizer; it is set up in Adobe Developer Console.
* **Source connector**: An approach where data goes from your system to Experience Platform; it is set up in Experience Platform.
* **Adobe solution integration** *(product-specific)*: An approach to send transactional messages through Adobe Campaign or sync data to Marketo Engage from a journey, where data goes from Journey Optimizer to the solution; it is set up in Journey Optimizer.

**Guardrails:**

* Only streamed events can trigger a journey. To use batch-ingested data, build an audience and use a Read Audience activity instead.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Experience Platform, Platform
* Canonical name: Customer Journey Analytics — Acronym: CJA
* Canonical name: Adobe Experience Manager — Acronym: AEM — variants: Experience Manager

**FAQ:**

* **Should I use a custom action or an external data source when I need data from an external API?** Use a custom action rather than an external data source. Custom actions now support responses, so they are the recommended option for external API use cases.
* **Can batch-ingested data trigger a journey?** No. Only streamed events can trigger a journey. To use batch-ingested data, build an audience and use a Read Audience activity instead.
* **Where is the Journey Optimizer API set up?** In Adobe Developer Console.
* **What should I do before I go live with journeys that call external systems?** Review the guardrails for external systems and set limits with the Capping API and the Throttling API.
* **How do I use Adobe solutions such as Customer Journey Analytics, Experience Manager, or Workfront with Journey Optimizer?** See Integrate with other solutions. The direction of data and where it is set up depend on the solution.

**Best practices:**

* Recommendation: for external API use cases, use a custom action rather than an external data source, because custom actions now support responses.

**Related pages:**

* To call a REST API from a journey or send a message through a third-party system: [Custom action](/help/using/action/action.md)
* To retrieve data from a REST API at journey runtime with a custom action: [Custom action with a response](/help/using/action/action-response.md)
* To retrieve data from a REST API at journey runtime with an external data source: [external data source](/help/using/datasource/external-data-sources.md)
* To start a journey when something happens in your application: [Event](/help/using/event/about-events.md)
* To trigger a message or manage content and configuration from your own system: [Journey Optimizer API](/help/using/configuration/ajo-apis.md)
* To load customer data from a CRM, cloud storage, or database: [Source connector](/help/using/data/get-started-sources.md)
* To use Adobe solutions such as Customer Journey Analytics, Experience Manager, or Workfront with Journey Optimizer: [Integrate with other solutions](/help/using/integrations/ajo-integrations.md)
* To choose between calling an API at runtime and ingesting the data first: [Choose your data access strategy](/help/using/datasource/about-data-sources.md)
* For the event constraints of journeys: [Journey guardrails - Events](/help/using/start/guardrails.md)
* Before you go live with journeys that call external systems: [guardrails for external systems](/help/using/configuration/external-systems.md)
* To set limits on calls to external systems: [Capping API](/help/using/configuration/capping.md)
* To set limits on calls to external systems: [Throttling API](/help/using/configuration/throttling.md)
* Next step: [Use and assign sandboxes](/help/using/administration/sandboxes.md)

**Personas:**

* **developer:** Can use a custom action to call a REST API from a journey, send a message through a third-party system, or use the response. Can retrieve data from a REST API at journey runtime with a custom action with a response or an external data source. Can start a journey when something happens in their application with an event sent through streaming ingestion. Can trigger a message or manage content and configuration from their own system with the Journey Optimizer API, set up in Adobe Developer Console. Can load customer data from a CRM, cloud storage, or database with a source connector, set up in Experience Platform. The page states that only streamed events can trigger a journey. Where: "Compare the approaches".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Find what you need to do in the I want to column of the comparison table, then pick the matching approach.
* **Next:** Before you go live with journeys that call external systems: [guardrails for external systems](/help/using/configuration/external-systems.md); As a next step, to work with the Journey Optimizer APIs: [Work with Journey Optimizer APIs](/help/using/configuration/ajo-apis.md)

+++

<!-- ai-section-version: 1 | source-hash: 68099a8f -->
