---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Enable record-based Adobe Experience Platform datasets for the lookup service so that their data can be used with Journey Optimizer personalization, Decisioning, and journey orchestration capabilities.

**Intents:**

* Enable a dataset for lookup in the dataset management interface by using the toggle.
* Enable or disable a dataset for lookup with an API call.
* Review the status of ingestion into the lookup service from the Monitoring menu, in the Journey Optimizer tab.
* Review the guardrails and the entitlement limits of the lookup service before enabling a dataset for lookup.
* Use the data of a dataset enabled for lookup with Journey Optimizer personalization and Decisioning capabilities.

**Glossary:**

* **Enable for lookup** *(product-specific)*: Enabling a record-based dataset for the lookup service, so that its data can be used with Journey Optimizer personalization, Decisioning, and journey orchestration capabilities.
* **Data lookup capability** *(product-specific)*: It is in Limited Availability and is available to all Journey Optimizer customers.

**Guardrails:**

* Datasets enabled for lookup should not contain any Personally Identifiable Information (PII).
* Datasets used in personalization are not protected from deletion. You must keep track of which datasets are being used to ensure they are not removed.
* Datasets enabled for lookup are available for inbound edge-based activation only in the region where the sandbox of the dataset resides (for example, NLD2 or VA7). The sandbox region is shown in the UI next to the sandbox name.
* Removing a batch of data from a dataset completely removes all matching keys from the lookup service.
* Enabled Lookup Datasets: max 10 per organization (default), at any given time. This limit applies to the total combined number of lookup datasets across both production and development sandboxes within the customer instance.
* Dataset Record Count: up to 2 million records per dataset (default), calculated as the total count across all batches within that dataset.
* Record Size: up to 2 KB per record (default).
* Dataset Size: up to 4 GB (default), for an individual dataset, not the combined size across all datasets in a sandbox. The record count and dataset size limits are independent guardrails, and both must be satisfied.
* Dataset Frequency Updates: up to 5 updates per day per dataset (default).
* If additional volumes are needed beyond these guardrails, contact your Adobe representative.

**Prerequisites and permissions:**

* The schema associated with the dataset must be of record-type. It must not be of Profile or Event type.
* The schema must have a primary identity defined. For the API method, this primary identity must be able to act as the lookup key.
* If a custom namespace was not yet defined, ensure that the identity is a non-person identifier.
* For the API method, the developer project must have the Adobe Journey Optimizer and Adobe Experience Platform APIs added to it.
* For the API method, you must have the manage datasets permission as part of your role.

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Personally Identifiable Information — Acronym: PII

**FAQ:**

* **How can I enable a dataset for lookup?** Either in the dataset management interface, with the toggle, or with an API call.
* **How many datasets can be enabled for lookup?** A maximum of 10 per organization at any given time, combined across production and development sandboxes. For additional volumes, contact your Adobe representative.
* **What happens if I delete a batch of data from a dataset enabled for lookup?** All matching keys are completely removed from the lookup service.
* **Where can I see when new batches of data are available in the lookup service?** In the Monitoring menu, in the Journey Optimizer tab, which shows the status of ingestion into the lookup service.
* **What can I do if the API call to enable a dataset returns an "Api Key is invalid" error?** Try removing the Adobe Journey Optimizer APIs from your developer console project and then re-adding them.

**Troubleshooting:**

* `"error_code": "403003"`, `"message": "Api Key is invalid"` when attempting an API call to enable datasets: try removing the Adobe Journey Optimizer APIs from your developer console project and then re-adding them.

**Examples:**

* API call structure to enable or disable a dataset for lookup: `curl -s -XPATCH "https://platform.adobe.io/data/core/entity/lookup/dataSets/${DATASET_ID}/${ACTION}"` with the headers `Authorization: Bearer ${ACCESS_TOKEN}`, `x-api-key: ${API_KEY}`, `x-gw-ims-org-id: ${IMS_ORG}` and `x-sandbox-name: ${SANDBOX_NAME}`. The action is enable or disable. The access token and the API key can be retrieved from the developer console.
* Batch deletion: a dataset contains Batch 1 (Sku1, Sku2, Sku3), Batch 2 (Sku1, Sku2, Sku3, Sku4, Sku5, Sku6) and Batch 3 (Sku7, Sku8, Sku9, Sku10). If you delete Batch 1, Sku1, Sku2, and Sku3 are removed from the lookup store, and the resulting lookup data contains Sku4, Sku5, Sku6, Sku7, Sku8, Sku9, Sku10.

**Best practices:**

* Avoid repeatedly turning datasets on and off for lookup: doing so can lead to unexpected indexing behavior. The best practice is to leave the dataset enabled for as long as you plan to use it for lookups.

**Related pages:**

* To access and work with datasets: [Get started with datasets](/help/using/data/get-started-datasets.md)
* To use the data of a dataset enabled for lookup for personalization: [Use Adobe Experience Platform data for personalization](/help/using/personalization/aep-data-perso.md)
* To use the data of a dataset enabled for lookup for decisioning: [Use Adobe Experience Platform data for decisioning](/help/using/experience-decisioning/aep-data-exd.md)
* To use the data of a dataset enabled for lookup for journey orchestration: [Use Adobe Experience Platform data for journey orchestration](/help/using/building-journeys/dataset-lookup.md)

**Personas:**

* **developer:** Can enable or disable a dataset for lookup with a PATCH call to `https://platform.adobe.io/data/core/entity/lookup/dataSets/${DATASET_ID}/${ACTION}`, where the action is enable or disable. Can send the access token, API key, IMS Org ID and sandbox name as headers of the call. The page states that the manage datasets permission must be part of the role of the person making the API call. Where: "API Method".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** In the dataset management interface, use the toggle to enable the dataset for lookup.
* **Success check:** You can review the status of ingestion into the lookup service in the Monitoring menu, in the Journey Optimizer tab.
* **Next:** After a dataset has been enabled for lookup, to use the data with personalization: [Use Adobe Experience Platform data for personalization](/help/using/personalization/aep-data-perso.md); After a dataset has been enabled for lookup, to use the data with Decisioning: [Use Adobe Experience Platform data for decisioning](/help/using/experience-decisioning/aep-data-exd.md)

+++

<!-- ai-section-version: 1 | source-hash: fc52bc4d -->
