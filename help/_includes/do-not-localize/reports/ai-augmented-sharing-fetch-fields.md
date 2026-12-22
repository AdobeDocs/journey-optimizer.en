---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The journeyStep events data fetch fields are added to journey step events when data is enriched from Adobe Experience Platform or a custom source during step processing, in a field group shared by journeyStepEvent and journeyStepProfileEvent.

**Intents:**

* Read the time spent in data fetch during a step processing: in total (`fetchTotalTime`), from Adobe Experience Platform (`fetchPlatformTotalTime`) and for custom data (`fetchCustomTotalTime`).
* Read how many times the data is fetched: regardless of the type of source (`fetchCount`), from Adobe Experience Platform (`fetchPlatformCount`) and from external systems for custom data (`fetchCustomCount`).
* Identify whether a fetch in error is on Adobe Experience Platform or on a custom data source (`fetchTypeInError`).
* Identify the type of error that happens when the data fetch is processed (`fetchError`) and the code of that error (`fetchErrorCode`).

**Glossary:**

* `fetchTotalTime` *(product-specific)*: Total amount of time spent in data fetch in millis during the step processing. Type: long.
* `fetchTypeInError` *(product-specific)*: Defines if the fetch in error is on Adobe Experience Platform or on a custom data source. Type: string. Values: `aep`, `custom`.
* `fetchError` *(product-specific)*: Type of error that happens when the data fetch is processed. Type: string. Values: `http`, `capping`, `timedout`, `error`.
* `fetchErrorCode` *(product-specific)*: Code for fetch error, present if the error has a code, such as an HTTP one. Type: string.
* `fetchCount` *(product-specific)*: How many times the data is fetched, regardless of the type of source. Type: long.
* `fetchPlatformTotalTime` *(product-specific)*: The total amount of time taken to fetch the data from Adobe Experience Platform in millis, computed from the time the engine sends the enrichment event to the enrichment service and receives the response. Type: long.
* `fetchPlatformCount` *(product-specific)*: How many times the data is fetched from Adobe Experience Platform. Type: long.
* `fetchCustomTotalTime` *(product-specific)*: Amount of time to fetch the custom data in millis, computed from the time the engine sends the enrichment event to the enrichment service and receives the response. Type: long.
* `fetchCustomCount` *(product-specific)*: How many times the custom data is fetched from external systems. Type: long.

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform

**FAQ:**

* **Which events share the journeyStep events data fetch fields?** The field group is shared by journeyStepEvent and journeyStepProfileEvent.
* **How many data fetches can happen during a step processing?** During a step processing, there can be N data fetches on field groups.
* **Which field gives how many times the data is fetched, regardless of the type of source?** `fetchCount`. `fetchPlatformCount` gives how many times the data is fetched from Adobe Experience Platform, and `fetchCustomCount` how many times the custom data is fetched from external systems.
* **How is the amount of time in `fetchPlatformTotalTime` and `fetchCustomTotalTime` computed?** From the time the engine sends the enrichment event to the enrichment service and receives the response.
* **In which cases can a timeout occur?** In two cases: at the first attempt, when the execution is not finished, so there is no underlying error; or on a retry, after an error was encountered on the attempt before the retry.

**Examples:**

* Data is being fetched from Unified Profile Service and an HTTP 500 error is returned at the first attempt. The fetch is retried, but the duration of the 2 attempts exceeds the timeout. In this case, the fields include `fetchTypeInError` set to `aep` and `fetchError` set to `timedout`.

**Personas:**

* **developer:** Can read the data fetch fields of the field group shared by journeyStepEvent and journeyStepProfileEvent. Can read the total amount of time spent in data fetch in millis during the step processing with `fetchTotalTime`. Can read how many times the data is fetched, regardless of the type of source, with `fetchCount`. Where: "journeyStep events data fetch fields".
* **admin:** Can identify whether a fetch in error is on Adobe Experience Platform or on a custom data source with `fetchTypeInError`. Can identify the type of error that happens when the data fetch is processed with `fetchError`, whose values are `http`, `capping`, `timedout` and `error`. Can read the code for fetch error with `fetchErrorCode`, present if the error has a code, such as an HTTP one. Where: "Intents".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Read `fetchTotalTime` to get the total amount of time spent in data fetch in millis during the step processing.

+++

<!-- ai-section-version: 1 | source-hash: 6950abcf -->
