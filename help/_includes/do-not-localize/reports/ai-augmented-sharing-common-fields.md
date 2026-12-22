---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page describes each common field shared by the journeyStepEvent and journeyStepProfileEvent events, with its type and, for some fields, its possible values.

**Intents:**

* Look up the type and values of a common field that Journey Optimizer sends to Adobe Experience Platform for a journey step.
* Read the type of a processed step from stepType and its status from stepStatus.
* Identify the journey, the journey version and the instance of a processed step with journeyID, journeyVersionID, journeyVersionName, journeyVersion and instanceID.
* Find the parent step and the parent transition of a processed step with parentStepID, parentStepName, parentTransitionID and parentTransitionName.
* Tell batch instances from unitary instances with instanceType, and identify a unitary instance triggered from a batch instance with isBatchToUnitary.
* Get the processing time of a step with processingTime.

**Glossary:**

* Common fields: the XDM fields that Journey Optimizer sends to Adobe Experience Platform for every step that is processed in a journey. More specific fields are used for custom actions and enrichments.
* entrance *(product-specific)*: type boolean, values true/false. Indicates if the user has entered the journey. If the field is not present, the value is assumed to be false.
* reentrance *(product-specific)*: type boolean, values true/false. Indicates if the user has reentered the journey with the same instance. If the field is not present, the value is assumed to be false.
* instanceEnded *(product-specific)*: type boolean. Indicates if the instance has ended (successfully or not).
* eventID *(product-specific)*: type string. Event id in processing, for the step processing. If the event is an external one, the value is its eventId. If the event is an internal one, the value is the internal eventId (such as scheduledNotificationReceived, executedAction, etc.).
* nodeID *(product-specific)*: type string. Client node id (from the canvas).
* stepID *(product-specific)*: type string. Unique id of the step that is currently being processed.
* stepType *(product-specific)*: type string. Type of the step. Possible values: Condition, Action, Scheduler, Timer.
* stepStatus *(product-specific)*: type string. Status of the step when its processing has been done (and the step event fired). Values: ended (the step has no transition and its processing has ended successfully), error (the step processing has raised an error), transitions (the step is waiting for an event to transition to another step), capped (the step has failed on a capping error, raised during an action or enrichment), timedout (the step has failed on a timeout error, raised during an action or enrichment), instanceTimedout (the step has stopped its processing, because the instance has reached its timeout).
* journeyVersionID *(product-specific)*: type string. ID of the journey version. In the case of the journeyStepEvent, the journeyVersionID represents the identity reference to the journey.
* instanceID *(product-specific)*: type string. Internal ID of the journey instance.
* externalKey *(product-specific)*: type string. External key extracted from the event to process it.
* parentStepID *(product-specific)*: type string. Step ID of the parent of the current processed step in the instance.
* parentTransitionID *(product-specific)*: type string. Id of the transition which has brought the instance to the processed step.
* inTest *(product-specific)*: type boolean. Indicates if the journey is in test mode or not.
* processingTime *(product-specific)*: type long. Total amount of time in milliseconds from the instance step entrance to the end of the processing.
* instanceType *(product-specific)*: type string, values batch/unitary. Indicates the instance type, if it is batch or unitary.
* recurrenceIndex *(product-specific)*: type long. Index of the recurrence if the journey is batch and recurring.
* isBatchToUnitary *(product-specific)*: type boolean. Indicates if the unitary instance has been triggered from a batch instance.
* batchUnitaryBranchID *(product-specific)*: type string. If the instance has been triggered from a batch instance, the unitary branch ID.
* exitCriteriaID *(product-specific)*: type string. ID of the exitCriteria.

**Guardrails:**

* Some of the common fields are only available in specific processing patterns (action execution, data fetch, etc.) in order to limit the size of events.

**Terminology:**

* Canonical name: Experience Data Model — Acronym: XDM
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: common journey step event fields — variants: journeysteps events common fields

**FAQ:**

* **Which events share the common fields that Journey Optimizer sends for every step processed in a journey?** The field group is shared by the journeyStepEvent and journeyStepProfileEvent events.
* **What value is assumed when the entrance or reentrance field is not present?** The value is assumed to be false.
* **What is the difference between the timedout and instanceTimedout step statuses?** With timedout, the step has failed on a timeout error, raised during an action or enrichment. With instanceTimedout, the step has stopped its processing because the instance has reached its timeout.
* **Why are some common fields only available in specific processing patterns?** In order to limit the size of events.
* **How is the first run of a batch and recurring journey identified?** The first run has recurrenceIndex = 1.
* **Which field is recommended when querying journeys for troubleshooting purposes?** journeyVersionID, instead of journeyVersionName.

**Best practices:**

* Recommendation: for troubleshooting purposes, use journeyVersionID instead of journeyVersionName when querying journeys.

**Related pages:**

* To learn more about journey properties attributes: [Journey properties attributes, List of fields](/help/using/building-journeys/expression/journey-properties.md)

**Personas:**

* **developer:** Can identify the journey with journeyVersionID, which represents the identity reference to the journey in the case of the journeyStepEvent. The page states that for troubleshooting purposes, journeyVersionID is recommended instead of journeyVersionName when querying journeys. Where: "journeyVersionID".
* **admin:** Can read the status of a step from the stepStatus field when its processing has been done, including the capped, timedout and instanceTimedout statuses. The page states that some fields are only available in specific processing patterns (action execution, data fetch, etc.) to limit the size of events. Where: "stepStatus".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** For troubleshooting purposes, use journeyVersionID instead of journeyVersionName when querying journeys.

+++

<!-- ai-section-version: 1 | source-hash: 430d7c94 -->
