---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page guides Developers through implementing the SDKs, event streaming, custom action endpoints, and APIs that connect their applications to Adobe Journey Optimizer.

**Intents:**

* Implement the Adobe Experience Platform Mobile SDK in an iOS or Android app, or the Adobe Experience Platform Web SDK on a website.
* Implement code-based experiences with the Mobile SDK or the Web SDK.
* Send events from an application to Adobe Experience Platform to trigger journeys.
* Build and expose API endpoints that Journey Optimizer calls through custom actions.
* Call Journey Optimizer REST APIs, including the Interactive Message Execution REST API for API-triggered campaigns.
* Test and debug an implementation with Adobe Experience Platform Assurance, SDK debug logging, journey test mode, and SQL queries on the Data Lake.

**Glossary:**

* **Mobile SDK** *(product-specific)*: The Adobe Experience Platform Mobile SDK, a collection of libraries embedded in an iOS or Android app. It identifies users, collects behavioral events, and delivers instructions from Journey Optimizer, including push notifications, in-app messages, and personalized content.
* **Web SDK** *(product-specific)*: The Adobe Experience Platform Web SDK (`alloy.js`), a single JavaScript library that collects behavioral data, streams it to Adobe Experience Platform through a datastream, and receives personalization instructions back.
* **Code-based experiences** *(product-specific)*: Personalized content delivered to any surface of a native mobile app or a web page. For code-based experiences on the web, Journey Optimizer returns a JSON payload with the personalization data, and the developer's code decides where and how to display it.
* **Unitary events** *(product-specific)*: Events for person-specific actions, for example a button click or a purchase completion.
* **Business events** *(product-specific)*: Business-related events, for example inventory updates or price changes.
* **Custom action** *(product-specific)*: A journey step at which Journey Optimizer makes an outbound HTTP call to a URL the developer provides, such as a backend, a CRM, a loyalty platform, or any REST endpoint.
* **Contextual enrichment** *(product-specific)*: Lets a journey look up data at runtime from AEP datasets or carry it forward from a custom action response, without the data being stored permanently on the profile.
* **Capping** *(product-specific)*: Rejects calls to an external system that exceed the configured limit.
* **Throttling** *(product-specific)*: Queues calls to an external system that exceed the configured limit.
* **High Throughput mode** *(product-specific)*: A mode for high-volume scenarios of API-triggered campaigns. Standard and high-throughput campaigns use different endpoints.

**Guardrails:**

* Journey Optimizer applies a 5000 calls/second limit to custom action endpoints; the endpoint system should still be resilient.
* High Throughput mode for API-triggered campaigns handles up to 5000 TPS.
* Calls to the Interactive Message Execution REST API have a timeout of 60 seconds; internal retries handle unexpected timeouts.
* If campaign start and end dates are configured, API calls outside those dates fail.
* Throttling queues calls for up to 6 hours, in production sandboxes and for custom actions only.
* All integrations must use OAuth Server-to-Server authentication; the JWT method is deprecated.

**Prerequisites and permissions:**

* The System Administrator and the Data Engineer have granted access and prepared the environment.
* Ensure data schemas and events are configured before implementing mobile and web integrations.
* Technical skills: experience with JavaScript (for Web SDK) or Swift/Kotlin (for Mobile SDK), understanding of RESTful APIs and JSON, familiarity with asynchronous programming and event-driven architectures, and knowledge of the organization's application architecture.
* Access and tools: access to Adobe Developer Console for API credentials, a development environment with access to the application's codebase, testing tools like Postman, and browser developer tools or mobile debugging tools.
* From other team members: environment access from the Administrator, XDM schemas and event definitions from the Data Engineer, and requirements and use cases from the Marketers.
* An API-triggered campaign must be activated before the endpoint accepts calls.
* High Throughput mode requires an add-on license.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Experience Platform
* Canonical name: Experience Data Model — Acronym: XDM
* Canonical name: Apple Push Notification service — Acronym: APNs
* Canonical name: Adobe Experience Platform Web SDK — variants: Web SDK, `alloy.js`
* Canonical name: Adobe Experience Platform Mobile SDK — variants: Mobile SDK

**FAQ:**

* **When can a Developer start working with Journey Optimizer?** Once the System Administrator and the Data Engineer have granted access and prepared the environment. The implementation order is Administrator, Data Engineer, Developer, then Marketer.
* **Who defines the event schema and payload structure?** The Data Engineer. The payload must conform to the XDM schema the Data Engineer configured, so coordinate with them before coding.
* **Which authentication do Journey Optimizer REST API calls use?** OAuth Server-to-Server authentication. The JWT method is deprecated.
* **How do I build the payload for an API-triggered campaign?** Retrieve the generated sample cURL request from the cURL request section of the live campaign in the Journey Optimizer UI. It includes all personalization variables for that campaign.
* **What is the difference between capping and throttling for external endpoints?** Capping rejects calls that exceed the configured limit; throttling queues them for up to 6 hours (production sandboxes, custom actions only).
* **How can I analyze journey step events and custom action performance?** Use SQL queries on the Data Lake, for example for profile entry and exit tracking, custom action performance metrics, event delivery and error patterns, and journey instance states.

**Examples:**

* Sending an event: a `POST https://{DATACOLLECTION_ENDPOINT}/collection/{DATASTREAM_ID}` request with a JSON body whose `xdmEntity` contains `"_id"`, `"eventType": "purchase"` and `"timestamp"`.
* Custom actions can connect to third-party systems like Epsilon, Slack, Firebase, or your own services.
* A custom action use case: writing journey events to Experience Platform.
* Code-based experiences on the web work for surfaces such as hero banners, recommendation carousels, search result rankings, and A/B test variants.

**Best practices:**

* A custom action endpoint should accept JSON payloads, authenticate requests (OAuth, API key, or JWT), process requests within appropriate timeout limits, and return responses in expected format.
* Design the custom action API to return data that can be used in subsequent journey steps.

**Related pages:**

* For System Administrator tasks: [Get started for administrators](/help/using/start/path/administrator.md)
* For data schemas and event configurations: [Get started for data engineers](/help/using/start/path/data-engineer.md)
* For journey and content design: [Get started for marketers](/help/using/start/path/marketer.md)
* For the roles overview: [Roles and responsibilities overview](/help/using/start/quick-start.md)
* To understand the underlying architecture: [how Journey Optimizer works](/help/using/start/understanding-ajo.md)
* To learn about XDM schemas: [XDM schemas](/help/using/data/get-started-schemas.md)
* To configure and test the mobile setup: [mobile onboarding quick start workflow](/help/using/push/mobile-onboarding-wf.md)
* For detailed steps to configure push notifications: [Push notification configuration](/help/using/push/push-configuration.md)
* For web push: [Learn about web push configuration](/help/using/push/push-configuration-web.md)
* To choose a code-based implementation method: [implementation samples](/help/using/code-based/code-based-implementation-samples.md)
* To define surfaces: [surface configuration](/help/using/code-based/code-based-surface.md)
* To implement content rendering: [code-based implementation tutorials](/help/using/code-based/code-based-decisioning-implementations.md)
* To start with code-based experiences: [getting started with code-based experiences](/help/using/code-based/get-started-code-based.md)
* For event payload requirements: [event schema requirements](/help/using/event/experience-event-schema.md)
* To send events: [steps to send events](/help/using/event/additional-steps-to-send-events-to-journey.md)
* To troubleshoot event delivery: [event troubleshooting](/help/using/building-journeys/troubleshooting-inbound.md)
* For journey events: [working with journey events](/help/using/event/about-events.md)
* For custom action capabilities: [custom actions](/help/using/action/action.md)
* For custom action configuration: [custom action configuration](/help/using/action/about-custom-action-configuration.md)
* To return data for subsequent journey steps: [action responses](/help/using/action/action-response.md)
* To monitor custom action health: [custom action reporting](/help/using/action/reporting.md)
* For rate limits on external systems: [capping and throttling](/help/using/configuration/external-systems.md)
* For a custom action use case: [Writing journey events to Experience Platform](/help/using/building-journeys/custom-action-aep.md)
* To find the API for a task: [Work with Journey Optimizer APIs](/help/using/configuration/ajo-apis.md)
* To query campaigns, journeys, and offers from Claude Web, Claude Desktop, or Cursor without writing API calls: [Work with AI tools via MCP](/help/using/integrations/ajo-mcp.md)
* To confirm the API setup: [make your first API call](/help/using/configuration/first-api-call.md)
* For high-volume API-triggered campaigns: [High Throughput mode](/help/using/campaigns/api-triggered-high-throughput.md)
* For API-triggered campaigns: [Work with API-triggered campaigns](/help/using/campaigns/api-triggered-campaigns.md)
* For offer management and decisioning APIs: [Decision Management API guide](/help/using/offers/api-reference/getting-started.md)
* To migrate Decision Management entities to Decisioning: [Decisioning migration API guide](/help/using/experience-decisioning/decisioning-migration-api.md)
* For SMS inbound and feedback webhooks: [Configure your SMS Webhook](/help/using/mobile/mobile-webhook.md)
* To validate an implementation with test profiles: [test journeys](/help/using/building-journeys/testing-the-journey.md)
* For journey analysis queries: [query examples for journey analysis](/help/using/reports/query-examples.md)
* To display dynamic lists in messages: [iterating contextual data](/help/using/personalization/iterate-contextual-data.md)
* To enrich journey data from Adobe Experience Platform datasets: [dataset lookup](/help/using/building-journeys/dataset-lookup.md)
* To apply data usage policies to custom actions: [data governance](/help/using/action/action-privacy.md)
* To handle customer consent preferences: [consent](/help/using/action/consent.md)
* For journey best practices: [journey optimization](/help/using/building-journeys/optimize.md)
* For error handling: [error codes (building-journeys/error-codes-reference.md) and troubleshooting guides](/help/using/building-journeys/troubleshooting.md)
* To work with the Capping API: [Work with the Capping API](/help/using/configuration/capping.md)
* To work with the Throttling API: [Work with the Throttling API](/help/using/configuration/throttling.md)
* To review journey designs with Marketers: [Journey Optimizer](/help/using/building-journeys/journey.md)
* To measure content performance and user engagement: [content performance and user engagement](/help/using/reports/report-gs-cja.md)

**Personas:**

* **developer:** Can send XDM-structured JSON event payloads to the Experience Platform Streaming Ingestion API to trigger journeys. Can build RESTful API endpoints that Journey Optimizer calls through custom actions. Can call Journey Optimizer REST APIs, including the Interactive Message Execution REST API for API-triggered campaigns. Can use SQL queries on the Data Lake to analyze journey step events and custom action performance. The page states that calls to the Interactive Message Execution REST API have a timeout of 60 seconds. Where: "Intents".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Choose your first implementation area among Mobile SDK integration, Web SDK setup, Working with APIs, and Custom actions.
* **Previous:** Before starting, once the System Administrator has granted access and prepared the environment: [System Administrator](/help/using/start/path/administrator.md); Before implementing mobile and web integrations, once data schemas and events are configured: [Data Engineer](/help/using/start/path/data-engineer.md)
* **Next:** After setting up API authentication, to confirm the setup: [make your first API call](/help/using/configuration/first-api-call.md); After the Developer step in the implementation order, the Marketer step follows: [Marketer](/help/using/start/path/marketer.md)

+++

<!-- ai-section-version: 1 | source-hash: 4108a4a8 -->
