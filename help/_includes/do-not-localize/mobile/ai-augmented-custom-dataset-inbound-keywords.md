---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Store inbound SMS keywords in a profile-enabled custom dataset by creating an Adobe Experience Platform schema and a dataset from that schema, then selecting the dataset in Journey Optimizer SMS API credentials.

**Intents:**

* Compose an Experience Event schema in Adobe Experience Platform (Standard schema) and enable it for Profile in Schema properties.
* Add the existing field groups Adobe CJM ExperienceEvent - Message interaction details, Adobe CJM ExperienceEvent - Message Execution Details and Adobe CJM ExperienceEvent - Message Profile Details to the inbound keyword schema.
* Create a dataset from the inbound keyword schema with Create dataset from schema, and enable data for Profile from the Data activity tab.
* Select the Data retention policy of the inbound keyword dataset appropriate to organizational governance requirements.
* Enable the Use custom dataset for inbound option in the SMS API credentials (Administration > Channels > SMS Settings > API Credentials) and select the custom inbound dataset.

**Glossary:**

* **Schema:** Defines the structure and validation rules that apply to ingested data.
* **Dataset:** The storage container for ingested data.
* **AJO Email Tracking Dataset** *(product-specific)*: The system dataset in which inbound keywords are stored by default when no custom dataset is configured.

**Guardrails:**

* Each dataset is associated with exactly one schema, and records written to the dataset must conform to that schema.
* When inbound keywords are stored in the default AJO Email Tracking Dataset, a profile must have at least one message sent from Journey Optimizer before incoming messages are captured in this dataset.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Experience Data Model — Acronym: XDM
* Canonical name: Mobile message — variants: SMS (the page and its UI labels, for example SMS Settings and SMS API credentials, use SMS)

**FAQ:**

* **Where are inbound keywords stored if no custom dataset is configured?** They are stored in the system AJO Email Tracking Dataset by default.
* **Which field groups does the inbound keyword schema use?** The existing field groups Adobe CJM ExperienceEvent - Message interaction details, Adobe CJM ExperienceEvent - Message Execution Details and Adobe CJM ExperienceEvent - Message Profile Details, added to an Experience Event schema enabled for Profile.
* **What happens when the SMS API credentials are saved?** Journey Optimizer validates that the inbound keyword dataset is configured correctly. If validation fails, an error message indicates the required correction.
* **Does a custom inbound dataset change messaging behavior?** After the credentials are saved, outbound and inbound messaging behavior is unchanged. Inbound keywords for that credential are recorded in the selected custom dataset.

**Related pages:**

* To configure credentials according to your SMS provider: [Get started with SMS / MMS / RCS configuration](/help/using/mobile/mobile-configuration.md)
* For the default system dataset: [Learn more about system datasets](/help/using/data/get-started-datasets.md)

**Personas:**

* **admin:** Can compose an Experience Event schema in Adobe Experience Platform and enable it for Profile in Schema properties. Can create a dataset from that schema and enable data for Profile from the Data activity tab. Can select the Data retention policy appropriate to organizational governance requirements. Can enable the Use custom dataset for inbound option in the SMS API credentials and select the custom inbound dataset. The page states that each dataset is associated with exactly one schema, and records written to the dataset must conform to that schema. Where: "Create a dataset".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** In Adobe Experience Platform, from Data management, access Schemas and select Create schema.
* **Success check:** After the credentials are saved, inbound keywords for that credential are recorded in the selected custom dataset.
* **Previous:** To configure credentials according to your SMS provider before selecting the custom inbound dataset: [Get started with SMS / MMS / RCS configuration](/help/using/mobile/mobile-configuration.md)

+++

<!-- ai-section-version: 1 | source-hash: 83b94534 -->
