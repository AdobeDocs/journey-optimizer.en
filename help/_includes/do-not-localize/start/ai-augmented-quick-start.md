---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page describes the four roles of an Adobe Journey Optimizer implementation (Administrator, Data Engineer, Developer, Marketer), their responsibilities, the typical implementation order between them, and where each role starts.

**Intents:**

* Prepare a Journey Optimizer implementation by aligning the team on use cases, teams involved, a shared customer identifier, data privacy compliance, testing before go-live and brand content.
* Identify the primary responsibilities, key skills and typical tasks of the Administrator, Data Engineer, Developer and Marketer roles.
* Follow the typical implementation order of the roles and understand the dependencies between them.
* Find the first tasks to start with for each role.
* Understand how each role works with the other roles.
* Open the getting-started guide of a role.

**Glossary:**

* **Administrator:** The role responsible for environment setup and access management, with typical tasks such as setting up sandboxes, managing user permissions, and configuring channels and message presets.
* **Data Engineer:** The role responsible for customer profile data and data sources, with typical tasks such as modeling profile and business data into schemas, configuring source connectors and monitoring data ingestion.
* **Developer:** The role responsible for technical implementation and integrations, with typical tasks such as integrating SDKs, implementing events and building custom action endpoints.
* **Marketer:** The role responsible for journey design and personalized experiences, with typical tasks such as designing customer journeys, creating and personalizing messages, managing offers and decision components, and defining audiences.
* **Sandboxes:** Created and managed by the Administrator to partition data and journeys for different user groups (development, testing, production).
* **Shared customer identifier:** A common identifier (such as a CRM ID or email address) that exists across all your data sources; it is the foundation of unified customer profiles.
* **Campaign Orchestration** *(product-specific)*: Designs and automates complex, multi-step batch campaigns at scale using a visual canvas, for brand-initiated campaigns such as seasonal promotions, product launches and account-based communications.
* **Modern Message Designer** *(product-specific)*: Designs and personalizes email and mobile messages with a drag-and-drop interface.
* **Quiet hours** *(product-specific)*: Time-based exclusions that, with conflict management, help respect customer preferences and prevent over-communication.

**Guardrails:**

* Components and capabilities available in your environment depend on your permissions and on your licensing package.
* Adobe CX Enterprise general privacy guidelines and procedures apply to Journey Optimizer.
* The Administrator setup (sandboxes, access controls and channel configurations) must happen first to enable other teams to work. While the implementation sequence is typical, some activities can occur in parallel: for instance, Developers may work on app integrations while Data Engineers configure schemas.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Object level access control — Acronym: OLAC — variants: object-level access control
* Canonical name: Marketer — variants: Business Practitioner
* Canonical name: Data Engineer — variants: Data Architect

**FAQ:**

* **Can one person perform several roles?** Yes. A single individual can perform multiple roles or all roles, depending on your organization's structure.
* **Which role starts the implementation?** The Administrator sets up the environment first, which enables the other teams to work. The typical sequence is then Data Engineer, Developer and Marketer, although some activities can occur in parallel.
* **What should the team align on before configuring Journey Optimizer?** Define and prioritize use cases, involve all teams that touch the customer experience, establish a shared customer identifier, verify data privacy compliance of the data sources before ingestion, plan for testing in a development or staging sandbox before go-live, and prepare brand content and the asset library.
* **Where does a Data Engineer start?** Review the Get started with data management overview, then model a first customer profile schema and configure a source connector to begin ingesting data.
* **Where does a Developer start?** Integrate the Mobile or Web SDK, then implement a first event to trigger a journey.
* **Where does a Marketer start?** With use case templates and wizards to create and deploy new customer journeys, and with Coworker to create journeys from natural language prompts.

**Best practices:**

* Hold regular cross-functional meetings to align on priorities, share progress, and address blockers across teams.

**Related pages:**

* If you are new to Journey Optimizer: [What is Journey Optimizer](/help/using/start/get-started.md)
* For the permissions that determine the available components and capabilities: [permissions](/help/using/administration/permissions.md)
* For schemas, datasets, identities, and the data readiness checklist: [Get started with data management](/help/using/data/gs-data.md)
* For channel setup: [channel setup](/help/using/configuration/get-started-configuration.md)
* For unified customer profiles: [unified customer profiles](/help/using/audience/get-started-profiles.md)
* For data privacy compliance before ingestion: [privacy regulations](/help/using/privacy/get-started-privacy.md)
* To validate journey behavior before go-live: [event triggers, journey conditions, and channel actions](/help/using/building-journeys/journey-gs.md)
* To load digital assets before launch: [built-in asset library](/help/using/integrations/assets.md)
* For programmatic access as a Developer: [Work with Journey Optimizer APIs](/help/using/configuration/ajo-apis.md)
* For the Administrator guide: [Get started for administrators](/help/using/start/path/administrator.md)
* For the Data Engineer guide: [Get started for data engineers](/help/using/start/path/data-engineer.md)
* For the Developer guide: [Get started for developers](/help/using/start/path/developer.md)
* For the Marketer guide: [Get started for marketers](/help/using/start/path/marketer.md)
* For practical examples and implementation patterns: [Journey Use Cases Library](/help/using/building-journeys/jo-use-cases.md)
* To learn about AI, send-time optimization, and content generation: [AI & Intelligent Features](/help/using/start/ai-features.md)
* To navigate Journey Optimizer: [User Interface Guide](/help/using/start/user-interface.md)
* For the latest features, improvements, and fixes: [Release Notes](/help/using/rn/release-notes.md)
* To track recent documentation changes: [Documentation Updates](/help/using/rn/documentation-updates.md)
* To subscribe to email and in-product alerts for Journey Optimizer updates: [Product Notifications](/help/using/rn/releases.md)

**Personas:**

* **admin:** Can create and manage sandboxes to partition data and journeys for different user groups (development, testing, production). Can set up user groups and permissions to control access to different functionality. Can apply object-level access control (OLAC), configure consent policies, and implement data governance policies. Can delegate subdomains, create IP pools, and manage suppression lists and allowed lists. Can configure delivery channels and message presets to ensure consistent branding across messages and assets. Where: "For Administrators".
* **developer:** Can integrate Adobe Experience Platform Mobile SDK (iOS/Android). Can implement Web SDK for web experiences and web push notifications. Can configure push notification credentials and certificates. Can send events from applications to trigger journeys. Can build API endpoints that Journey Optimizer calls via custom actions. Can work with Journey Optimizer APIs for programmatic access. Can test and debug implementations with Adobe Experience Platform Assurance. Where: "For Developers".
* **marketer:** Can use the unified Action activity for all channel actions in journeys. Can use the Content decision activity to integrate offers into journeys. Can use Coworker to create journeys from natural language prompts. Can design and personalize email and mobile messages with a drag-and-drop interface in Modern Message Designer. Can use use case templates and wizards to create and deploy new customer journeys. Where: "For Marketers".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Identify which customer scenarios you will address and prioritize them.
* **Previous:** If you are new to Journey Optimizer: [What is Journey Optimizer](/help/using/start/get-started.md)
* **Next:** When starting as a Data Engineer, to understand schemas, datasets, identities, and the full data setup checklist: [Get started with data management](/help/using/data/gs-data.md)

+++

<!-- ai-section-version: 1 | source-hash: 0844c3a6 -->
