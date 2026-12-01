---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to use dynamic fragments in Journey Optimizer, from publishing the fragment and referencing its ID in a message to proofing the result and debugging resolution failures.

**Intents:**

* Create a fragment from Content Management > Fragments with Create fragment, publish it with Publish, and confirm that its status changes to Live (publication is asynchronous and may take a few seconds).
* Insert the dynamic fragment placeholder `{{fragment id=dynamic_fragment_id}}` in the personalization editor.
* Resolve the fragment ID from a dataset lookup with the `datasetLookup` helper function, from context data with the `context` namespace, or from a profile attribute stored in Adobe Experience Platform.
* For the dataset lookup approach, add a column (for example, `fragmentId`) to a recommendations or mapping dataset and populate it with the corresponding fragment ID for each style or variant.
* Before activating the campaign, trigger a proof job with `POST /campaigns/{id}/proofs`, poll `GET /campaigns/{id}/proofs/{proofId}` until the status is `Submitted` or `Failed`, and check the delivered email to verify that the correct fragment content is rendered.

**Glossary:**

* **Dynamic fragment resolution** *(product-specific)*: Selection, at runtime, of which published fragment is injected into a message, based on profile attributes, dataset lookups, or context data passed at send time. It enables highly personalized content without duplicating campaign or journey logic.
* **Static fragment** *(product-specific)*: A fragment embedded in a message at design time; the same fragment is used for every recipient.
* **Dynamic fragment** *(product-specific)*: A fragment whose ID is resolved at runtime per recipient; different profiles can receive entirely different content blocks within the same campaign or journey.
* **`dynamic_fragment_id`**: The variable name used in the dynamic fragment placeholder. Its value must be resolved before the fragment lookup occurs, using a dataset lookup expression, a profile attribute, or context data.
* **`datasetLookup`** *(product-specific)*: The helper function used to resolve the fragment ID when the fragment ID is stored in an AEP dataset.
* **`context.audiencePayload`** *(product-specific)*: The required prefix for all attributes sourced from a CSV audience file or passed via the API request context. The column name from the CSV (for example, `fragmentId`) follows the prefix, and attributes nested under this key map directly to columns in the CSV audience file when running the live campaign.

**Guardrails:**

* Dynamic fragments are currently available to all customers as a limited availability release.
* OLAC is not enforced for fragments in the dynamic fragment model. Ensure your access control requirements are accounted for at the campaign and audience level.
* Fragment-related validations are skipped in the dynamic fragment flow. Incorrect or unpublished fragment IDs surface as runtime delivery failures rather than validation errors shown in the UI. Always verify that referenced fragment IDs are valid and published before activating a campaign.
* The fragment is chosen at runtime per profile, and the profile attributes required by the dynamic fragment are not known in advance. If the dynamic fragment relies on a profile attribute that was not present in the original message or in any static fragment referenced in the message, that field may render empty in the export path.
* Ensure all attributes used inside the dynamic fragment are captured in the message or in static fragments to prevent empty rendering in the export path.
* For the dataset approach, the lookup-by-ID path requires updating the dataset schema to store and pass the fragment ID, plus the plumbing needed to feed that into the message pipeline.

**Prerequisites and permissions:**

* You have the required permissions to create and publish fragments in Journey Optimizer.
* The fragment you intend to reference is published (status: Live). Draft fragments cannot be resolved at runtime.
* If resolving the fragment ID from a dataset, the dataset schema includes a field that stores the fragment ID, and the dataset is ingested into Adobe Experience Platform and enabled for lookup.
* All profile attributes that the dynamic fragment itself references are included in the message export path or are available in the profile at send time.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Object level access control — Acronym: OLAC — variants: Object-Level Access Control

**FAQ:**

* **Can a Draft fragment be resolved at runtime?** No. The fragment you reference must be published, with the status Live.
* **Where can I find the fragment ID?** In the fragment detail view or in the Fragments API response. You can retrieve all published fragment IDs programmatically using the `GET /fragments` API.
* **Are invalid fragment IDs reported before the campaign is activated?** No. Fragment-related validations are skipped in the dynamic fragment flow, and invalid fragment IDs surface as runtime delivery failures rather than upfront validation errors.
* **When can a field render empty in the export path?** When the dynamic fragment relies on a profile attribute that was not present in the original message or in any static fragment referenced in the message.
* **What happens if a dynamic fragment fails to resolve at runtime?** An exclusion event is generated for the affected profile.
* **How do I test a specific fragment ID before activating the campaign?** Trigger a proof job with the campaign proofing API and pass the fragment ID you want to test under `context.audiencePayload.fragmentId`.

**Troubleshooting:**

* **A dynamic fragment fails to resolve at runtime:** An exclusion event is generated for the affected profile. Currently, all fragment rendering failures are categorized as a single blanket error type. To debug, check the campaign delivery reports for exclusion events, verify that the fragment ID passed at runtime matches a published fragment, confirm that all profile attributes required by the fragment are present in the profile at send time, and use the proofing API to test specific fragment IDs before activating the campaign.
* **The fragment content is missing or incorrect in the proof:** Verify that the fragment ID is valid, the fragment is published, and all required profile attributes are present.

**Examples:**

* Dataset lookup: the page combines the expression `{{ {datasetLookup datasetId="<your-dataset-id>" key=profile.style attribute="fragmentId"} }}` with `{{fragment id=dynamic_fragment_id}}`. The dataset contains rows keyed by a style value (such as `style1`); for a given profile, the lookup retrieves the corresponding `fragmentId` column value and assigns it to `dynamic_fragment_id`.
* Context data: `{{fragment id=context.audiencePayload.fragmentId}}`.
* Profile attribute: `{{fragment id=profile.mi.fragmentId}}`.
* Campaign proofing API request: next to `recipients` and `inChannelData`, the `context` object contains `audiencePayload` with `fragmentId` (`<published-fragment-id>`) and `systemSource` (`<optional-system-value>`).

**Related pages:**

* For the permissions to create and publish fragments: Journey Optimizer built-in Roles (administration/ootb-product-profiles.md)
* To create the fragment: Learn how to create fragments (content-management/create-fragments.md)
* To enable the dataset for lookup: enabled for lookup (data/lookup-aep-data.md)
* For more on dataset lookups in personalization: Use Adobe Experience Platform data (data/lookup-aep-data.md)
* For more guardrails applying to fragments: Journey Optimizer guardrails and limitations (start/guardrails.md)

**Personas:**

* **marketer:** Can create a fragment from Content Management > Fragments with Create fragment, publish it with Publish, and confirm that its status changes to Live. Can note the fragment ID from the fragment detail view. The page states that draft fragments cannot be resolved at runtime. Where: "Step 1: Create and publish the fragment".
* **developer:** Can trigger a proof job with the `POST /campaigns/{id}/proofs` endpoint and pass the fragment ID to test under `context.audiencePayload.fragmentId`. Can poll the proof job status with the `GET /campaigns/{id}/proofs/{proofId}` endpoint until the status is `Submitted` or `Failed`. The page states that incorrect or unpublished fragment IDs surface as runtime delivery failures rather than validation errors shown in the UI. Where: "Step 5: Proof and validate".

**Onboarding:**

* **Level:** Intermediate, Experienced
* **First minimal step:** In Journey Optimizer, navigate to Content Management > Fragments and select Create fragment to author the content.
* **Success check:** In the delivered email, the correct fragment content is rendered.
* **Previous:** If resolving the fragment ID from a dataset, the dataset is enabled for lookup before you use dynamic fragments: enabled for lookup (data/lookup-aep-data.md)

+++

<!-- ai-section-version: 1 | source-hash: 9ba74372 -->
