---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The built-in Adobe Experience Platform data source defines the connection to Adobe Real-time Customer Profile, and you add field groups to it to retrieve and use Real-time Customer Profile Service data in journeys.

**Intents:**

* Select the built-in Adobe Experience Platform data source from the list of data sources to open its configuration pane.
* Add a new field group to the built-in data source by selecting Add a New Field Group, selecting a schema from the Schema drop-down and selecting the fields to use.
* Edit the pre-configured field group named "ProfileFieldGroup".
* Duplicate or delete a field group by hovering over the name of the field group and using the Duplicate or Delete icon.
* Check the Used in field of a field group to see if the field group is used in any Live, Draft or Finished journey.

**Glossary:**

* **Adobe Experience Platform data source** *(product-specific)*: The data source that defines the connection to Adobe Real-time Customer Profile. It is built-in and pre-configured, and is designed to retrieve and use data from the Real-time Customer Profile Service (for example, check if the person who entered a journey is a female).
* **ProfileFieldGroup** *(product-specific)*: The pre-configured field group of the built-in Adobe Experience Platform data source.
* **Field group** *(product-specific)*: A series of fields to retrieve from the data source, defined from a schema.

**Guardrails:**

* The Adobe Experience Platform data source cannot be deleted.
* You can only use the Adobe Experience Platform data source if your journeys start with an event containing a key and a namespace. The key identifies a person and the namespace contextualizes the key.
* Only XDM Individual Profile-based schemas are supported in the Journey Optimizer Data Source configuration.
* Schema creation is performed in Adobe Experience Platform, not in Adobe Journey Optimizer.
* You can remove a field group only if it is not used in any live, draft, or finished journeys. The Delete icon is only available if the field group is not used in any Live, Draft or Finished journey.
* Using experience events in journey expressions/conditions is not supported.

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Experience Data Model — Acronym: XDM — variants: XDM
* Canonical name: Real-time Customer Profile — variants: Adobe Real-time Customer Profile, Real-time Customer Profile Service

**FAQ:**

* **Can I delete the Adobe Experience Platform data source?** No. This data source is built-in and pre-configured, and cannot be deleted.
* **When can I use the Adobe Experience Platform data source in a journey?** You can only use this data source if your journeys start with an event containing a key and a namespace.
* **Which schemas can I select for a field group?** Only XDM Individual Profile-based schemas are supported in the Journey Optimizer Data Source configuration. Schema creation is performed in Adobe Experience Platform.
* **Why is the Delete icon not available for a field group?** The Delete icon is only available if the field group is not used in any Live, Draft or Finished journey. Refer to the Used in field to check if this is the case.
* **Can I use experience events in journey expressions or conditions?** No. Using experience events in journey expressions/conditions is not supported. If your use case requires the use of experience events, consider alternative methods.

**Related pages:**

* For journeys that start with an event containing a key and a namespace: [Get started with journeys](/help/using/building-journeys/journey.md)
* To define a new series of fields to retrieve in a field group: [new series of fields to retrieve](/help/using/datasource/configure-data-sources.md)
* For alternative methods when your use case requires experience events: [Experience events lookup in journeys](/help/using/building-journeys/exp-event-lookup.md)

**Personas:**

* **developer:** Can retrieve and use data from the Real-time Customer Profile Service in journeys through the built-in Adobe Experience Platform data source. Can select a schema from the Schema drop-down and select the fields to use in a field group. The page states that only XDM Individual Profile-based schemas are supported in the Journey Optimizer Data Source configuration. Where: "Adobe Experience Platform data source".
* **admin:** Can edit the pre-configured field group named "ProfileFieldGroup", add new field groups and remove the ones that are not used in any live, draft, or finished journeys. Can duplicate or delete a field group by hovering over its name. Can refer to the Used in field to check if a field group is used in any Live, Draft or Finished journey. The page states that this data source is built-in and pre-configured, and cannot be deleted. Where: "Guardrails".

**Onboarding:**

* **Level:** Intermediate, Experienced
* **First minimal step:** From the list of data sources, select the built-in Adobe Experience Platform data source.

+++

<!-- ai-section-version: 1 | source-hash: eb44556c -->
