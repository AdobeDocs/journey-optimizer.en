---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to create test profiles in Adobe Journey Optimizer by uploading a CSV file, using API calls, or using the test profiles in-product use case, after creating a schema and a dataset.

**Intents:**

* Create a schema with the Profile test details field group and a primary identity for test profile ingestion.
* Create a Profile-enabled dataset in which the test profiles are imported.
* Create test profiles with the test profiles in-product use case from the Adobe Journey Optimizer home page.
* Create test profiles by uploading a CSV file with the Map CSV to XDM schema workflow.
* Create test profiles, or update an existing profile, with API calls by passing `testProfile = true`.
* Fix test profiles that are not flagged correctly after ingestion.

**Glossary:**

* **Test profile** *(product-specific)*: A profile flagged as a test profile (`testProfile = true`). Test profiles are required when using the test mode in a journey, and to preview and test your content.
* **Profile test details** *(product-specific)*: The field group to add to the schema. The `testProfile` flag is part of this field group.
* **`testProfile`** *(product-specific)*: The flag that marks a profile as a test profile. When creating a profile, make sure you pass the value `testProfile = true`.
* **Test profiles in-product use case** *(product-specific)*: A use case available from the Adobe Journey Optimizer home page that facilitates the creation of test profiles used for testing journeys before publishing. It takes an identity namespace and a CSV file, and starts with the Begin button.
* **Identity namespace**: In the in-product use case, the namespace used to uniquely identify the test profiles, for example Email or Phone.
* **Identity descriptor**: The descriptor applied to the primary identity field of the schema (for example `/personID`) for the intended namespace.
* **Map CSV to XDM schema** *(product-specific)*: The Adobe Experience Platform workflow used to import a CSV file of profiles into a dataset.
* **Simulate content** *(product-specific)*: Tests content variations with sample input data or AI auto-generation, and does not require test profiles.
* **Simulate content (AEP profiles)** *(product-specific)*: The option selected from the Simulate content dropdown to preview with test profiles.

**Guardrails:**

* When you execute the in-product use case, test profiles may override existing profiles.
* The in-product use case expects a predefined CSV format: each row should include these fields in the correct order: Person Id, Email Address, First Name, Last Name, City, Country, Gender.
* In the in-product use case CSV file, the Person Id values should reflect the selected identity namespace (phone numbers for Phone, emails for Email).
* In the in-product use case CSV file, the available values for Gender are male, female and non_specified.

**Prerequisites and permissions:**

* To create profiles, you first need to create a schema and a dataset.
* When creating the schema, make sure you add the Profile test details field group.
* For API calls, you must use a Profile-enabled schema that contains the Profile test details field group.

**Terminology:**

* Canonical name: test profile; variant: "test profiles".
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: "Platform".
* Canonical name: Experience Data Model — Acronym: XDM.
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: "Journey Optimizer".
* Do not confuse: "Simulate content" (sample input data or AI auto-generation, does not require test profiles) ≠ "Simulate content (AEP profiles)" (preview with test profiles).
* Do not confuse: test mode in a journey (requires test profiles) ≠ Simulate content (does not require test profiles).

**FAQ:**

* **When are test profiles required?** When using the test mode in a journey, and to preview and test your content.
* **What do I need before creating test profiles?** A schema and a dataset. When creating the schema, make sure you add the Profile test details field group.
* **Which ways are there to create test profiles?** By uploading a CSV file, by using API calls, or with the test profiles in-product use case.
* **Can I update an existing profile with API calls?** Yes. You can update an existing profile to change its `testProfile` flag to `true`.
* **Which fields should the CSV file contain when I upload it to a dataset?** Make sure you add the primary identity field (for example, `personID`) and the `testProfile` field set to `true`.
* **How do I know when the in-product use case is done?** The use case might take a few minutes to complete. Once it completes processing and creating the test profiles, a notification is sent to the user.

**Troubleshooting:**

* **Test profiles not flagged correctly after ingestion** (not flagged as test profiles (`testProfile = true`), even if the ingestion process completes successfully): this may happen when the identity descriptor on the primary identity field is missing or incorrectly configured for the intended namespace. Review the schema associated with your dataset, confirm that the primary identity field has the correct identity descriptor for your namespace, and if the descriptor is missing, update the schema to add the identity descriptor and re-ingest your data.

**Examples:**

* In the in-product use case, if email is used to identify the test profiles, select the Email identity namespace; if the unique identifier is the phone number, select the Phone identity namespace.
* In the in-product use case CSV file, the Person Id field and the Email Address field could potentially contain the same values if Email is selected as the identity namespace.
* In the schema, if you want the primary identity to be an email address, choose the Email namespace.
* The page gives a sample API call (`xdmEntityCreate` message) that creates a test profile with `"testProfile":true` in the `xdmEntity`.

**Best practices:**

* Before executing the in-product use case, make sure the CSV contains test profiles only and that it is executed against the correct sandbox.
* When creating or replacing a dataset for test profile ingestion, ensure that the schema has the correct identity descriptor applied to the primary identity field for the intended namespace.
* When saving the spreadsheet as a CSV file, make sure commas are used as separators.

**Related pages:**

* To use test profiles when testing a journey: [test mode](/help/using/building-journeys/testing-the-journey.md)
* To preview and test your content with test profiles: [preview and test your content](/help/using/content-management/preview-test.md)
* To simulate content variations: [Learn how to simulate content variations](/help/using/test-approve/simulate-sample-input.md)
* To learn about the identity namespace used in the in-product use case: [identity namespace](/help/using/audience/get-started-identity.md)

**Personas:**

* **marketer:** Can create test profiles with the in-product use case by selecting an identity namespace, providing a CSV file and selecting Run. The page states that test profiles may override existing profiles. Where: "In-product use case".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Create a schema that includes the Profile test details field group, then create a dataset.
* **Success check:** Once the in-product use case completes processing and creating the test profiles, a notification is sent to the user.
* **Next:** To use your test profiles when testing a journey: [test mode](/help/using/building-journeys/testing-the-journey.md); To preview and test your content with test profiles: [preview and test your content](/help/using/content-management/preview-test.md)

+++

<!-- ai-section-version: 1 | source-hash: 8f51f845 -->
