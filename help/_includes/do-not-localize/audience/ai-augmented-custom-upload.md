---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to import an audience from a CSV file with custom upload in the Adobe Experience Platform Audience Portal, and how the identity column of the file maps to profiles.

**Intents:**

* Import an audience from a CSV file using the Adobe Experience Platform Audience Portal.
* During the custom upload process, specify the CSV attribute to use as the identity and the profile identity it maps to.
* Select one column of the CSV file as the primary identity and specify its identity namespace.
* Use the other columns of the CSV file as attributes of the audience for personalization.
* Set a custom expiration for an audience imported from a CSV file.

**Glossary:**

* **Custom upload** *(product-specific)*: The process of importing an audience from a CSV file in the Adobe Experience Platform Audience Portal. It establishes a link between the audience data and the profile.
* **Primary identity**: The one column of the CSV file that you select as the identity, with its identity namespace.
* **Attributes of the audience**: All the columns of the CSV file other than the primary identity column. You can use them for personalization. They are not connected to the profile.
* **Incremental read** *(product-specific)*: An option available in the recurring options of the Read audience activity that normally processes only the profiles that entered the audience since the last run.

**Guardrails:**

* The file must be in CSV format, have 26 columns or fewer, and be 1 GB or smaller.
* The column names in the first row of the CSV file cannot contain spaces or dashes.
* A sandbox can contain up to 50 audiences imported from CSV files. Federated Audience Composition audiences are not counted.
* An imported audience expires after 30 days (default). The expiration is reset if you update the audience, and you can set a custom expiration.
* Custom upload audiences (CSV upload) cannot be used to target inbound channel actions, including in-app messages and web or code-based experiences.
* For custom upload audiences (CSV upload) and other external audiences, Incremental read is not functionally supported today: the entire audience is retrieved on each recurrence, regardless of the Incremental read toggle setting.

**Terminology:**

* Canonical name: Custom upload audiences — variants: CSV upload, audiences imported from CSV files
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Federated Audience Composition — Acronym: FAC
* Do not confuse: "Custom upload" (the import process) ≠ "custom upload audiences" (the audiences imported from a CSV file).

**FAQ:**

* **What happens if the CSV file contains an identity value not found in the profile?** A new profile is created with that identity value.
* **Are the columns other than the primary identity connected to the profile?** No. They become attributes of the audience, which you can use for personalization, and they are not connected to the profile.
* **When does an audience imported from a CSV file expire?** By default, it expires after 30 days. The expiration is reset if you update the audience, and you can set a custom expiration.
* **Do Federated Audience Composition audiences count toward the 50 audiences imported from CSV files in a sandbox?** No. Federated Audience Composition audiences are not counted.
* **Can custom upload audiences target in-app messages?** No. Custom upload audiences (CSV upload) cannot be used to target inbound channel actions, including in-app messages and web or code-based experiences.
* **Does Incremental read in the Read audience activity work with custom upload audiences?** Incremental read is not functionally supported today for these audiences. The entire audience is retrieved on each recurrence, regardless of the Incremental read toggle setting.

**Related pages:**

* To use the attributes of the audience for personalization: [Learn how to use enrichment attributes](/help/using/audience/enrichment-attributes.md)
* For the guardrails that apply to audiences: [Learn more about audience guardrails](/help/using/audience/target-audiences.md)
* For Incremental read in the Read audience activity: [Learn more about Incremental read](/help/using/building-journeys/read-audience.md)

**Personas:**

* **marketer:** Can import an audience from a CSV file using the Adobe Experience Platform Audience Portal. Can specify the CSV attribute to use as the identity and the profile identity it maps to. Can select one column as the primary identity and specify its identity namespace. Can use all the other columns as attributes of the audience for personalization. Can set a custom expiration for an imported audience. The page states that custom upload audiences (CSV upload) cannot be used to target inbound channel actions, including in-app messages and web or code-based experiences. Where: "Custom Upload".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Import an audience using a CSV file in the Adobe Experience Platform Audience Portal.

+++

<!-- ai-section-version: 1 | source-hash: 42680b0c -->
