---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Each time Decision management makes a decision for a given profile, information related to these events is automatically sent to Adobe Experience Platform, where you can access it in datasets for analysis and reporting.

**Intents:**

* Gain insights on your decisions from the Decision management events sent to Adobe Experience Platform.
* Identify the key data points that each decision event contains for analysis and reporting purposes.
* Access the datasets containing Decision management events from the Adobe Experience Platform Datasets menu.
* Export the Decision management event data to analyze it in your own reporting system.
* Use Adobe Experience Platform Query Service in combination with other tools for enhanced analysis and reporting purposes.

**Glossary:**

* **Decision management event:** The information sent automatically to Adobe Experience Platform each time Decision management makes a decision for a given profile. *(product-specific)*
* **Fallback:** Key data point of a decision event: name and ID of the fallback offer, if no personalized offer was selected. *(product-specific)*
* **Placement:** Key data point of a decision event: name, ID and channel of the placement used to deliver the offer. *(product-specific)*
* **Selections:** Key data point of a decision event: name and ID of the offer selected for the profile. *(product-specific)*
* **Activity:** Key data point of a decision event: name and ID of the decision. *(product-specific)*
* **identityMap:** Field you can leverage to retrieve information on the profile.
* **Timestamp:** Field you can leverage to retrieve the time at which the offer was delivered.
* **ODE DecisionEvents:** The schema the Decision management event datasets are based on. It contains all the XDM fields that are required to send information from Decision Management to Adobe Experience Platform. *(product-specific)*

**Guardrails:**

* ODE DecisionEvents datasets are non-profile datasets: they cannot be ingested into Experience Platform for use by Real-time Customer Profile.

**Applicability:**

* Applies to Decision Management events for the legacy Decision Management capability.

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Experience Platform
* Canonical name: Experience Data Model — Acronym: XDM
* Canonical name: Decision Management — variants: Decision management

**FAQ:**

* **What key data points does each decision event contain?** Four key data points: Fallback, Placement, Selections and Activity.
* **Where are the datasets containing Decision management events?** They are accessible from the Adobe Experience Platform Datasets menu.
* **How many Decision management event datasets are created?** One dataset is automatically created on provisioning for each of your instances.
* **How can I retrieve information on the profile and the time at which the offer was delivered?** Leverage the identityMap and Timestamp fields.
* **Can ODE DecisionEvents datasets be used by Real-time Customer Profile?** No. They are non-profile datasets, so they cannot be ingested into Experience Platform for use by Real-time Customer Profile.

**Examples:**

* Use Decision management events to know which offer was presented to a given profile.

**Related pages:**

* For reporting with the new Decisioning capability: [Report on Decisioning](/help/using/experience-decisioning/cja-reporting.md)
* To find out which capability you are using: [Learn about Decisioning](/help/using/experience-decisioning/gs-experience-decisioning.md)
* For all the XDM fields that are sent with each decision: [Access events XDM fields](/help/using/offers/reports/xdm-fields.md)

**Personas:**

* **marketer:** Can access the datasets containing Decision management events from the Adobe Experience Platform Datasets menu. Can find the dataset that is automatically created on provisioning for each instance. Where: "Access datasets".
* **developer:** Can leverage the four key data points that each decision event contains for analysis and reporting purposes. Can leverage the identityMap and Timestamp fields to retrieve information on the profile and the time at which the offer was delivered. The page states that ODE DecisionEvents datasets are non-profile datasets, so they cannot be ingested into Experience Platform for use by Real-time Customer Profile. Where: "Key information available in datasets".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Access the datasets containing Decision management events from the Adobe Experience Platform Datasets menu.

+++

<!-- ai-section-version: 1 | source-hash: 3f06e76c -->
