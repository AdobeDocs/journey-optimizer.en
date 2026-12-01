---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to select test profiles by identity namespace in Adobe Journey Optimizer so that you can preview and test your content against different profile data variants.

**Intents:**

* Start selecting test profiles from the edit content screen of a message or in the Email Designer by selecting Simulate content, then Simulate content (AEP profiles) from the dropdown.
* Select the Manage test profiles button, then select the namespace used to identify test profiles (for example, Email) with the Identity namespace selection icon.
* Add a test profile by entering its value (for example, an email address) in the Identity value field and selecting Add profile.
* Add other test profiles to a message with personalization so that you can test different variants of the message depending on profile data.
* Review the list of added test profiles, which displays data for each test profile in the related columns, based on the message personalization elements.

**Glossary:**

* **Test profiles** *(product-specific)*: Additional recipients who do not match the defined targeting criteria.
* **Sample input data** *(product-specific)*: Data uploaded from a CSV / JSON file, or added manually, that Journey Optimizer allows you to use to test different variants of your content by previewing it and sending proofs, in addition to test profiles.

**Guardrails:**

* Before selecting test profiles, ensure the identity namespace you plan to use matches the namespace under which your test profiles are stored in Adobe Experience Platform (for example, Email or Phone). A mismatch prevents test profiles from being correctly resolved in the search field.

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer

**FAQ:**

* **What are test profiles?** Test profiles are additional recipients who do not match the defined targeting criteria.
* **Where do I start selecting test profiles?** From the edit content screen of your message or in the Email Designer, select Simulate content, then select Simulate content (AEP profiles) from the dropdown.
* **What happens if the identity namespace does not match the namespace under which test profiles are stored?** A mismatch prevents test profiles from being correctly resolved in the search field.
* **Why add more than one test profile?** If you added personalization to your message, adding other profiles lets you test different variants of the message depending on profile data.
* **What does the list of test profiles display?** Based on the message personalization elements, the list displays data for each test profile in the related columns.
* **Can I test content variants with something other than test profiles?** Yes. Journey Optimizer also allows you to test different variants of your content by previewing it and sending proofs using sample input data uploaded from a CSV / JSON file, or added manually.

**Related pages:**

* To create test profiles: [Learn how to create test profiles](/help/using/audience/creating-test-profiles.md)
* For more about identity namespaces: [Learn more about Adobe Experience Platform identity namespaces](/help/using/audience/get-started-identity.md)
* To test content variations with sample input data: [Learn how to simulate content variations](/help/using/test-approve/simulate-sample-input.md)

**Personas:**

* **marketer:** Can select test profiles from the edit content screen of a message or in the Email Designer, using Simulate content, then Simulate content (AEP profiles). Can select the Manage test profiles button, then select the namespace to identify test profiles, such as Email, with the Identity namespace selection icon. Can enter a value, such as an email address, in the Identity value field and select Add profile to add a test profile. Can add other profiles, if personalization was added to the message, to test different variants of the message depending on profile data. Can review the list of test profiles, which displays data for each test profile in the related columns based on the message personalization elements. Where: "Select test profiles".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** From the edit content screen of your message or in the Email Designer, select Simulate content, then select Simulate content (AEP profiles) from the dropdown.
* **Success check:** Once added, profiles are listed under the selected fields.

+++

<!-- ai-section-version: 1 | source-hash: fbff464b -->
