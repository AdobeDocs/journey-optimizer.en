---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Create test profiles in Adobe Journey Optimizer, after creating a schema and a dataset, with the test profiles in-product use case, by uploading a csv file in Adobe Experience Platform, or with API calls.

**Intents:**

* Create the schema and the dataset into which test profiles are imported.
* Create test profiles with the test profiles in-product use case available from the Adobe Journey Optimizer home page.
* Create test profiles by uploading a csv file through the Map CSV to XDM schema workflow in Adobe Experience Platform Workflows.
* Create test profiles with API calls, passing the value `testProfile = true`.
* Fix test profiles that are not flagged correctly after ingestion.

**Glossary:**

* **Test profile:** A profile that is required when using the test mode in a journey, and to preview and test content. Creating a test profile is similar to creating regular profiles in Adobe Experience Platform.
* **Profile test details:** *(product-specific)* The field group that contains the `testProfile` flag.
* **testProfile:** *(product-specific)* The flag of the Profile test details field group that is set to `true` for a test profile.
* **Test profiles in-product use case:** *(product-specific)* A use case available from the Adobe Journey Optimizer home page that facilitates the creation of test profiles used for testing journeys before publishing.
* **Identity namespace:** In the test profiles in-product use case, the identity namespace used to uniquely identify the test profiles.
* **Simulate content:** *(product-specific)* Tests content variations with sample input data or AI auto-generation, and does not require test profiles.
* **Simulate content (AEP profiles):** *(product-specific)* Selected from the dropdown after Simulate content, previews content with test profiles.

**Guardrails:**

* In the test profiles in-product use case, test profiles may override existing profiles. Before executing the use case, make sure the CSV contains test profiles only and that it is executed against the correct sandbox.
* The test profiles in-product use case expects a predefined format for the CSV file: each row should include these fields in this order: Person Id, Email Address, First Name, Last Name, City, Country, Gender.
* In the CSV file of the test profiles in-product use case, the available values for Gender are male, female and non_specified.

**Prerequisites and permissions:**

* To create profiles, you first need to create a schema and a dataset into which the profiles are imported.
* When creating the schema, make sure you add the Profile test details field group.
* To create test profiles via API calls, you must use a Profile-enabled schema that contains the Profile test details field group.
* When creating or replacing a dataset for test profile ingestion, ensure that the schema has the correct identity descriptor applied to the primary identity field (for example, `/personID`) for the intended namespace.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Experience Data Model — Acronym: XDM

**FAQ:**

* **When are test profiles required?** Test profiles are required when using the test mode in a journey, and to preview and test your content.
* **Does Simulate content require test profiles?** Simulate content, which tests content variations with sample input data or AI auto-generation, does not require test profiles. Simulate content (AEP profiles) previews with test profiles.
* **What is the easiest method to create test profiles?** In Adobe Experience Platform, uploading a csv file containing the different profile fields into your dataset is the easiest method.
* **What should a csv file uploaded through the Map CSV to XDM schema workflow contain?** Make sure you add the primary identity field (for example, `personID`) and the `testProfile` field set to `true`, and that commas are used as separators.
* **How long does the test profiles in-product use case take?** The use case might take a few minutes to complete. Once the use case completes processing and creating the test profiles, a notification is sent to notify the user.
* **Can an existing profile be changed into a test profile with API calls?** Yes. You can update an existing profile to change its `testProfile` flag to `true`.

**Troubleshooting:**

* **Test profiles not flagged correctly after ingestion (`testProfile = true`):** If the identity descriptor of the primary identity field is missing or incorrectly configured, profiles ingested into the dataset may not be flagged as test profiles, even if the ingestion process completes successfully. Review the schema associated with your dataset, confirm that the primary identity field has the correct identity descriptor for your namespace, and, if the descriptor is missing, update the schema to add the identity descriptor and re-ingest your data.

**Examples:**

* In the test profiles in-product use case, if email is used to identify the test profiles, the identity namespace Email should be selected; if the unique identifier is the phone number, the identity namespace Phone should be selected.
* In the CSV file of the test profiles in-product use case, the Person Id field and the Email Address field could potentially contain the same values if Email is selected as the identity namespace.
* The API call example to create a test profile is a POST request to `https://dcs.adobedc.net/collection/xxxxxxxxxxxxxx` whose header has `"msgType": "xdmEntityCreate"` and whose `xdmEntity` body contains `"testProfile":true`.

**Related pages:**

* For the journey test mode, which requires test profiles: [test mode](/help/using/building-journeys/testing-the-journey.md)
* To preview and test content, which requires test profiles: [preview and test your content](/help/using/content-management/preview-test.md)
* To simulate content variations: [Learn how to simulate content variations](/help/using/test-approve/simulate-sample-input.md)
* For the identity namespace used to uniquely identify test profiles: [identity namespace](/help/using/audience/get-started-identity.md)

**Personas:**

* **marketer:** Can create test profiles with the test profiles in-product use case from the Adobe Journey Optimizer home page, starting it with Begin. Can select the identity namespace used to uniquely identify the test profiles, for example Email or Phone, provide the CSV file, and select Run. Can provide a CSV file where each row should include Person Id, Email Address, First Name, Last Name, City, Country and Gender in this order. The page states that test profiles may override existing profiles. Where: "In-product use case".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** In the DATA MANAGEMENT menu section, select Schemas and then Create schema.
* **Success check:** The data import status moves from Processing to Success.

+++

<!-- ai-section-version: 1 | source-hash: 91ecbd76 -->
