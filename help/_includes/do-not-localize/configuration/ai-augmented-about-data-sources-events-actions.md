---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page is the starting point for journey configuration: it explains how to configure Data Sources, Events, and (when using external systems) Actions so that journeys can look up data, be triggered by events, and send messages or call external systems in Adobe Journey Optimizer.

**Intents:**

* Use the configuration checklist to make sure schemas, datasets and identities, the Experience Platform data source, events, custom actions (if you must call third-party systems) and test profiles are in place before you design journeys.
* Configure Data Sources from Configurations > Data sources > Manage, to use additional data in journey conditions, message content, custom action payloads, custom waits or time zone logic.
* Choose the data pattern that best fits the use case: Custom actions only, Non-profile dataset or Profile-enabled dataset.
* Configure unitary or business events from Configurations > Events > Manage > Create event, defining the schema and fields, the profile identification, the Event ID condition and optional timeouts.
* Send messages on built-in channels with the Action activity, without configuring an Action object in the Configuration menu.
* Configure custom actions from Configurations > Actions > Manage > Create action, to connect journeys to third-party systems.

**Glossary:**

* **Data Sources** *(product-specific)*: Allow journeys to look up additional data at run time.
* **Adobe Experience Platform data source** *(product-specific)*: The built-in data source that reads Real-time Customer Profile attributes and behavioral history.
* **External data sources** *(product-specific)*: Data sources that call external APIs and use their responses in the journey.
* **Events** *(product-specific)*: Tell Journey Optimizer when to start a journey or advance a person through a path. Events are based on Experience Events ingested into Adobe Experience Platform.
* **Unitary event** *(product-specific)*: An event linked to a single profile that describes an individual's behavior or a fact related to that person. Journeys can start or branch when a unitary event occurs.
* **Business event** *(product-specific)*: An event not tied to a single profile (for example, "flight canceled"). A business event can be used with an audience so that multiple profiles who care about that event can react when it happens.
* **Audience qualification event** *(product-specific)*: An event triggered when a profile enters or exits an audience. You select it on the journey canvas, not in the Events configuration.
* **Event ID condition** *(product-specific)*: The condition in the event configuration that filters which incoming events should trigger journeys.
* **Actions** *(product-specific)*: Define how a journey sends a message or calls another system.
* **Action activity** *(product-specific)*: The single activity that covers all native channels: Email, SMS, Push notifications, In-app and Web, Content cards, and Code-based experiences. You drag and drop it onto the journey canvas and select the channel and content from there.
* **Custom actions** *(product-specific)*: Actions that let a journey call an external HTTP service via a REST API with a JSON payload. A custom action configuration includes the target URL and HTTP method, authentication (for example, API key, OAuth), headers and payload structure, and optional throttling and capping settings.
* **Custom actions only (data pattern)**: Used for one-off API calls, with no need to store data in the Adobe Experience Platform Data Lake.
* **Non-profile dataset (data pattern)**: Used to persist contextual events for lookup without contributing to Real-time Customer Profile.
* **Profile-enabled dataset (data pattern)**: Used for data needed for segmentation, personalization across channels, and identity stitching.
* **Display name of Adobe Experience Platform fields**: When defining event payload and field group payload and when selecting fields in the expression editor, the display name is shown alongside the technical field name. It is retrieved from the schema definition in the Experience Data Model. With a friendly name defined, the field appears as `<friendly-name>(<name>)`; with only a display name available, as `<display-name>(<name>)`; with neither defined, as `<name>`.
* **Friendly name descriptors**: Descriptors you can provide when setting up schemas (using the `xdm:alternateDisplayInfo` property) to replace generic technical names with user-friendly labels. You can configure them via the Schema Registry.

**Guardrails:**

* Business events cannot be combined with unitary events or audience qualification activities in the same journey.
* A single XDM schema can be referenced by a maximum of 100 events across active journeys at one time (hard limit).
* For new external lookups, use custom actions instead of external data sources.
* Friendly names are not retrieved when you select fields from a union of schemas.
* Legacy channel-specific activities (Email, Push, SMS, etc.) are deprecated as of March 2026. Existing journeys using them continue to work without migration. New journeys should use the Action activity.

**Prerequisites and permissions:**

* A technical user must configure custom actions.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Experience Platform
* Canonical name: Experience Data Model — Acronym: XDM
* Do not confuse: "Action activity" (added to the journey canvas; covers the built-in channels, and custom actions become available as Action activities once created) ≠ "Action object in the Configuration menu" (configured only for custom actions that call third-party systems).

**FAQ:**

* **Do I always need to configure a Data Source?** No. If your journey only uses fields present in the event payload, and you do not need additional profile attributes or external lookups, you can rely on the event alone. Configure Data Sources when you want to use additional profile attributes or history from Real-time Customer Profile or call external APIs during the journey.
* **Do I need to configure an Action for built-in channels?** No. For built-in channels (Email, SMS, Push, In-app, Web, Content cards, Code-based experiences), you only need to configure the channel itself (for example, channel surfaces, subdomains, IPs) and add an Action activity to your journey canvas to select the channel from there.
* **Where do events come from?** Events are Experience Events ingested into Adobe Experience Platform through Streaming Ingestion APIs, the Adobe Experience Platform Web SDK, Adobe Mobile SDK, and Adobe Analytics and other source connectors. In the Events configuration, you define how Journey Optimizer interprets those events (schema, identity, and conditions) so that they can trigger journeys.
* **What is the difference between a unitary event and a business event?** A unitary event is tied to a single profile and triggers a journey for that individual profile. A business event is not tied to a single profile; business events are used to re-engage multiple profiles at once, typically combined with an audience to determine who should enter the journey.
* **Can I use the same custom action in multiple journeys?** Yes. Once a custom action is configured and saved in the Configuration menu, it becomes available as an Action activity in the journey canvas for all journeys in that sandbox. If you update the custom action configuration (for example, the endpoint URL or authentication), the change applies to all journeys using it, so test any updates carefully before publishing.
* **Who is responsible for configuring Data Sources, Events, and Actions?** These objects are typically configured by technical users (Data Admins, Data Engineers, or Developers) before journey practitioners start building journeys.

**Examples:**

* Order confirmation journey (goal: send an order confirmation email when a customer completes a purchase): configure a unitary event based on your purchase Experience Event schema (for example, `commerce.order.orderID`), set the profile identifier (for example, email) and define an Event ID condition that matches "order placed" events; in the Experience Platform data source, enable profile fields such as `person.name.firstName`, `commerce.order.orderID` and `commerce.order.priceTotal`; drag and drop an Action activity onto the journey canvas, select Email as the channel, and personalize the message with data from the event and data source.
* Data Sources in conditions: for example, "if loyaltyTier = gold and weather = rainy".
* Custom action use cases: sending messages through a third-party provider, writing to internal systems (for example, CRM, ticketing, Order Management), and posting webhooks to other applications.

**Related pages:**

* If you are new to Adobe Journey Optimizer: [quick start guide](/help/using/start/quick-start.md)
* If you are new to Adobe Journey Optimizer: [journey configuration overview](/help/using/configuration/get-started-configuration.md)
* To connect to external systems via custom Data Sources and custom actions: [integrate Journey Optimizer with external systems](/help/using/configuration/external-systems.md)
* For data sources: [Get started with data sources](/help/using/datasource/about-data-sources.md)
* To configure data sources: [Configure data sources](/help/using/datasource/configure-data-sources.md)
* For events: [Get started with events](/help/using/event/about-events.md)
* To create a unitary event: [Create a unitary event](/help/using/event/about-creating.md)
* For events from Adobe Analytics: [Work with Adobe Analytics data](/help/using/event/about-analytics.md)
* For experience event lookup: [Experience event lookup in journeys](/help/using/building-journeys/exp-event-lookup.md)
* For sources of events: [Get started with source connectors](/help/using/data/get-started-sources.md)
* For built-in channels: [Action activity](/help/using/building-journeys/journey-action.md)
* For custom actions: [Get started with custom actions](/help/using/action/action.md)
* To use custom actions in journeys: [Use custom actions](/help/using/building-journeys/using-custom-actions.md)
* To pass collections with custom actions: [Pass collections dynamically with custom actions](/help/using/building-journeys/collections.md)
* To limit throughput: [Limit throughput with External Data Sources and Custom Actions](/help/using/building-journeys/limit-throughput.md)
* For current guardrail values: [Journey guardrails and limitations](/help/using/start/guardrails.md)
* To test journeys and messages: [Create test profiles](/help/using/audience/creating-test-profiles.md)
* To build and publish a first journey: [Create your first journey](/help/using/building-journeys/journey-gs.md)
* For selecting fields with display names: [expression editor](/help/using/building-journeys/expression/expressionadvanced.md)
* For role-specific guidance: [Get started as a Data Engineer](/help/using/start/path/data-engineer.md)
* For role-specific guidance: [Get started as a Marketer](/help/using/start/path/marketer.md)
* For end-to-end examples: [Send multi-channel messages](/help/using/building-journeys/journeys-uc.md)
* For all use cases: [Browse all use cases](/help/using/building-journeys/jo-use-cases.md)

**Personas:**

* **admin:** Can use the configuration checklist to make sure the most important configuration pieces are in place before journeys are designed. Can expose profile fields and history via the Experience Platform data source under Configurations > Data sources. Can configure the events that trigger journeys under Configurations > Events. Can configure custom actions under Configurations > Actions, if third-party systems must be called. The page states that a single XDM schema can be referenced by a maximum of 100 events across active journeys at one time. Where: "Before you build journeys: configuration checklist".
* **developer:** Can define, in the event configuration, which schema and fields are used. Can define how to identify the profile, with an identity namespace and field. Can define the Event ID condition that filters which incoming events should trigger journeys. Can define optional timeouts, for example when listening for subsequent events later in the journey. The page states that business events cannot be combined with unitary events or audience qualification activities in the same journey. Where: "Events".

**Onboarding:**

* **Level:** Beginner, Intermediate
* **First minimal step:** Prepare schemas, datasets, and identities in Adobe Experience Platform.
* **Previous:** If you are new to Adobe Journey Optimizer: [quick start guide](/help/using/start/quick-start.md); If you are new to Adobe Journey Optimizer: [journey configuration overview](/help/using/configuration/get-started-configuration.md)
* **Next:** To configure and manage your data sources once you understand how Data Sources, Events, and Actions work together: [Get started with data sources](/help/using/datasource/about-data-sources.md); To build and publish your first journey once you understand how Data Sources, Events, and Actions work together: [Create your first journey](/help/using/building-journeys/journey-gs.md)

+++

<!-- ai-section-version: 1 | source-hash: 1da4d6e4 -->
