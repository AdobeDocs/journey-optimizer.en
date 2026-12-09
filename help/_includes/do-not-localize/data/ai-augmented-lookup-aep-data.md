---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Enable record-based Adobe Experience Platform datasets for lookup so that their data can be used with Journey Optimizer personalization, Decisioning and journey orchestration capabilities.

**Intents:**

* Enable a record-based dataset for lookup with the toggle in the dataset management interface.
* Enable or disable a dataset for lookup with an API call.
* Check that the dataset schema meets the prerequisites for lookup.
* Review the guardrails and entitlement limits of the lookup service before enabling datasets.
* Review the status of ingestion into the lookup service once a dataset is enabled.

**Glossary:**

* **Enable for lookup** *(product-specific)*: Enabling a dataset for the lookup service, either with the toggle in the dataset management interface or with an API call, so that its data can be used with Journey Optimizer personalization, Decisioning and journey orchestration capabilities.
* **Dataset monitoring** *(product-specific)*: Reviewing the status of ingestion into the lookup service, once a dataset has been enabled for lookup, in the Monitoring menu, Journey Optimizer tab. This process indicator helps in understanding when new batches of data are available in the lookup service.
* **Limited Availability**: The data lookup capability is in Limited Availability and is available to all Journey Optimizer customers.

**Guardrails:**

* Datasets enabled for lookup should not contain any Personally Identifiable Information (PII).
* Datasets used in personalization are not protected from deletion. You must keep track of which datasets are being used to ensure they are not removed.
* Datasets enabled for lookup are available for inbound edge-based activation only in the region where the dataset's sandbox resides (for example, NLD2 or VA7). The sandbox region is shown in the UI next to the sandbox name.
* Removing a batch of data from a dataset completely removes all matching keys from the lookup service.
* Enabled Lookup Datasets: max 10 per organization (default) at any given time. This limit applies to the total combined number of lookup datasets across both production and development sandboxes within the customer instance.
* Dataset Record Count: up to 2 million records per dataset (default), calculated as the total count across all batches within that dataset.
* Record Size: up to 2 KB per record (default).
* Dataset Size: up to 4 GB per individual dataset (default), not the combined size across all datasets in a sandbox. The record count and dataset size limits are independent guardrails: both must be satisfied.
* Dataset Frequency Updates: up to 5 updates per day per dataset (default).
* If additional volumes are needed beyond these guardrails, contact your Adobe representative.

**Prerequisites and permissions:**

* The schema associated with the dataset must be of record-type. The schema must NOT be of Profile or Event type.
* The schema must have a primary identity defined.
* If a custom namespace was not yet defined, ensure that the identity is a non-person identifier.
* API method: your environment is configured to send API commands, following the directions in the linked developer documentation.
* API method: the developer project must have the Adobe Journey Optimizer and Adobe Experience Platform APIs added to it.
* API method: you must have manage datasets permission as part of your role.
* API method: the schema on which the dataset is based must contain a primary identity that can act as the lookup key.

**Terminology:**

* Canonical name: data lookup capability — variants: data lookup.
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform.
* Canonical name: Personally Identifiable Information — Acronym: PII.

**FAQ:**

* **How can a dataset be enabled for lookup?** Either in the dataset management interface, with the toggle, or with an API call.
* **Can a dataset based on a Profile or Event schema be enabled for lookup?** No. The schema must be of record-type and must NOT be of Profile or Event type.
* **How many datasets can be enabled for lookup?** Max 10 per organization at any given time, combined across production and development sandboxes.
* **What if additional volumes are needed beyond the guardrails?** Contact your Adobe representative.
* **What happens when a batch of data is deleted from a dataset?** All matching keys are completely removed from the lookup service.
* **Where can the status of ingestion into the lookup service be reviewed?** In the Monitoring menu, Journey Optimizer tab.

**Troubleshooting:**

* `"error_code": "403003"`, `"message": "Api Key is invalid"`: encountered when attempting an API call to enable datasets. Try removing the Adobe Journey Optimizer APIs from your developer console project and then re-adding them.

**Examples:**

* Batch deletion: Batch 1 contains Sku1, Sku2, Sku3; Batch 2 contains Sku1, Sku2, Sku3, Sku4, Sku5, Sku6; Batch 3 contains Sku7, Sku8, Sku9, Sku10. Deleting Batch 1 removes Sku1, Sku2 and Sku3 from the lookup store. The resulting lookup data contains Sku4, Sku5, Sku6, Sku7, Sku8, Sku9, Sku10.
* API call to enable or disable a dataset: a `PATCH` request to `https://platform.adobe.io/data/core/entity/lookup/dataSets/${DATASET_ID}/${ACTION}`, where the action is enable or disable, with the headers `Authorization: Bearer ${ACCESS_TOKEN}`, `x-api-key: ${API_KEY}`, `x-gw-ims-org-id: ${IMS_ORG}` and `x-sandbox-name: ${SANDBOX_NAME}`. The access token and API key can be retrieved from the developer console; the sandbox name is the sandbox the dataset is in (for example prod or dev).

**Best practices:**

* Recommendation: avoid repeatedly turning datasets on and off, as doing so can lead to unexpected indexing behavior. Leave the dataset enabled for as long as you plan to use it for lookups.

**Related pages:**

* To access and work with datasets: [Get started with datasets](/help/using/data/get-started-datasets.md)
* To use the data for personalization once the dataset is enabled: [Use Adobe Experience Platform data for personalization](/help/using/personalization/aep-data-perso.md)
* To use the data for decisioning once the dataset is enabled: [Use Adobe Experience Platform data for decisioning](/help/using/experience-decisioning/aep-data-exd.md)
* To use the data for journey orchestration once the dataset is enabled: [Use Adobe Experience Platform data for journey orchestration](/help/using/building-journeys/dataset-lookup.md)

**Personas:**

* **developer:** Can enable or disable a dataset for lookup with a PATCH call to `https://platform.adobe.io/data/core/entity/lookup/dataSets/${DATASET_ID}/${ACTION}`, where the action is enable or disable. The page states that the schema on which the dataset is based must contain a primary identity that can act as the lookup key. Where: "API Method".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** In the dataset management user interface, use the toggle to enable the dataset for lookup.
* **Success check:** You can review the status of ingestion into the lookup service in the Monitoring menu, Journey Optimizer tab.
* **Next:** After a dataset has been enabled for lookup, to use the data with personalization: [Use Adobe Experience Platform data for personalization](/help/using/personalization/aep-data-perso.md); After a dataset has been enabled for lookup, to use the data with Decisioning: [Use Adobe Experience Platform data for decisioning](/help/using/experience-decisioning/aep-data-exd.md)

+++

<!-- ai-section-version: 1 | source-hash: c88a5355 -->
