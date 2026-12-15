---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Data sources define a connection to a system to retrieve additional information used in journeys, and the page explains the two types of data sources and three options to choose a data access strategy.

**Intents:**

* Understand what a data source is used for in journeys: condition definition, parameter and personalization data in actions, custom wait definition and time zone definition.
* Decide whether a data source is needed, or whether the journey only leverages local data coming from an event payload.
* Tell the pre-configured Adobe Experience Platform data source apart from external data sources.
* Define the information to retrieve from a data source using field groups.
* Choose a data access strategy among Option 1, Option 2 and Option 3 before configuring a data source.

**Glossary:**

* **Data source** *(product-specific)*: A configuration that defines a connection to a system to retrieve additional information that will be used in journeys. Data Sources are one of three building blocks of journey configuration, alongside Events and Actions.
* **Pre-configured Adobe Experience Platform data source** *(product-specific)*: The built-in data source that defines the connection to the Real-time Customer Profile Service.
* **External data source** *(product-specific)*: A data source that defines a connection to an external system. External data sources are the ones you can create.
* **Field group** *(product-specific)*: A set of fields that can be retrieved from a data source. For each data source, you define the information to retrieve using field groups.
* **Option 1 — Access external data via Custom Actions (no Data Lake)**: Connect directly to an external API at journey runtime without persisting data in the Experience Platform Data Lake. Data is not persisted in the Data Lake and is not enabled for Profile.
* **Option 2 — Dataset in Data Lake, not enabled for Profile**: Ingest data into a dataset to trigger and personalize journeys based on contextual event data, without contributing to the Real-time Customer Profile. Data is persisted in the Data Lake and the dataset is not enabled for Profile.
* **Option 3 — Profile-enabled dataset in Data Lake**: Ingest data into a profile-enabled dataset to create audiences, enrich identity graphs, and leverage data across multiple journeys and RT-CDP destinations. Data is persisted in the Data Lake and the dataset is enabled for Profile.

**Guardrails:**

* Schema relationships are not supported for data sources.
* For Option 3, Profile-specific guardrails apply in addition to the general data ingestion guardrails for Experience Platform.

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Experience Platform
* Canonical name: Pre-configured Adobe Experience Platform data source — variants: built-in data source
* Canonical name: Experience Platform Data Lake — variants: Data Lake

**FAQ:**

* **Who performs the data source configuration?** The data source configuration is always performed by a technical user.
* **Is a data source required for every journey?** No. This configuration is not required if your journeys only leverage local data coming from an event payload. For example, if a journey is composed of an event followed by an Action activity with a channel selected that only uses data from the event, there is no need to configure a data source.
* **Which data source types can I create?** External data sources are the ones you can create. The pre-configured Adobe Experience Platform data source is a built-in data source.
* **Should I use a data source or a custom action for external data sources use-cases?** As responses are now supported, you should use custom actions instead of data sources for external data sources use-cases.
* **What if the data is also needed for audiences or other channels?** Consider Options 2 or 3 instead of Option 1.
* **What if the external system is not accessible through an API endpoint that returns the required attributes?** You will need to ingest the data into the Data Lake first.
* **What happens with Option 2 if records do not contain an identity field that can be used to access profiles already stored in Experience Platform?** Journeys will not be able to access and deliver to profiles.

**Best practices:**

* Before configuring a data source, consider which data access strategy best fits your use case. The three options have different trade-offs in terms of persistence, profile enrichment, and reusability.
* Option 1 is best suited when the data is only useful within the journey context and not needed elsewhere, and when the external system is accessible through an API endpoint that returns the attributes needed.
* Option 2 is best suited when records contain an identity field usable to access profiles already stored in Experience Platform, and when the data is not needed for audience creation or identity stitching outside of Journey Optimizer. If the data is needed for audience creation or identity stitching outside of Journey Optimizer, use Option 3 instead.
* Option 3 is best suited when the data is useful for audience definitions used in channels beyond Journey Optimizer, and when the data contains multiple identities that contribute to richer, stitched profile fragments.
* Before you enable a dataset for Profile, assess data synchronization: external databases must be synchronized, with alerts in place to identify ingestion failures.
* Before you enable a dataset for Profile, assess identity integrity: identity data in your source systems must be carefully planned to maintain healthy identity graphs.
* Before you enable a dataset for Profile, assess Data Lake utilization: overall storage consumption, table relationships, and addressable profiles must be assessed before ingestion.

**Related pages:**

* To understand schemas, datasets, identities, and how data flows before configuring data sources: [Get started with data management](/help/using/data/gs-data.md)
* For condition definition with data source information: [condition definition](/help/using/building-journeys/conditions.md)
* For parameter and personalization data in actions, and to access external data via custom actions: [custom actions](/help/using/action/action.md)
* For custom wait definition with data source information: [custom wait definition](/help/using/building-journeys/wait-activity.md#custom)
* For time zone definition with data source information: [time zone definition](/help/using/building-journeys/timezone-management.md)
* For a complete overview and configuration checklist of Data Sources, Events, and Actions: [Configure journeys: Data Sources, Events, and Actions](/help/using/configuration/about-data-sources-events-actions.md)
* For the pre-configured Adobe Experience Platform data source: [Adobe Experience Platform data source](/help/using/datasource/adobe-experience-platform-data-source.md)
* For external data sources: [External data sources](/help/using/datasource/external-data-sources.md)
* To define field groups for a data source: [Configure a data source](/help/using/datasource/configure-data-sources.md#define-field-groups)
* For more information on responses: [custom action responses](/help/using/action/action-response.md)
* For audience creation: [audience](/help/using/audience/about-audiences.md)

**Personas:**

* **developer:** Can access external data via Custom Actions at journey runtime without persisting data in the Experience Platform Data Lake. Can ingest data into a dataset not enabled for Profile to trigger and personalize journeys based on contextual event data. Can ingest data into a profile-enabled dataset to create audiences, enrich identity graphs, and leverage data across multiple journeys and RT-CDP destinations. Where: "Choose your data access strategy".
* **admin:** Can configure a data source to define a connection to a system that retrieves additional information used in journeys. Can create external data sources that define a connection to external systems. Can define the information to retrieve for each data source using field groups. The page states that schema relationships are not supported for data sources. Where: "Get started with data sources".

**Onboarding:**

* **Level:** Intermediate, Experienced
* **First minimal step:** Consider which data access strategy best fits your use case before configuring a data source.
* **Previous:** When new to data management in Journey Optimizer, to understand schemas, datasets, identities, and how data flows before configuring data sources: [Get started with data management](/help/using/data/gs-data.md)

+++

<!-- ai-section-version: 1 | source-hash: 3dbc610a -->
