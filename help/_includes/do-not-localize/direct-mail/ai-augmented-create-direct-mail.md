---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to add a direct mail message to a scheduled campaign or a journey and how to configure the extraction file that direct mail providers require to send mail to your customers.

**Intents:**

* Add a direct mail message to a journey with an Action activity with the Direct mail channel selected, from the Actions section of the palette.
* Add a direct mail message to a Scheduled - Marketing campaign by choosing Direct mail in the Actions section of the campaign.
* Configure the extraction file properties: Filename, Append timestamp to export filename and Notes (as header or footer).
* Add, sort, reorder and remove the columns of the extraction file in the Data Fields section and the Formatting pane.
* Add a decision policy to a direct mail message from the Decision policies menu of the personalization editor and use decision item attributes as column data in the extraction file.
* Preview the extraction file content in a journey using Simulate content.

**Glossary:**

* **Extraction file** *(product-specific)*: The file that direct mail providers require to send mail to your customers. You define its properties and its columns with Edit content.
* **File routing configuration** *(product-specific)*: A configuration which specifies the server where the extraction file should be uploaded and stored.
* **Direct mail message configuration** *(product-specific)*: A configuration which references the file routing configuration.
* **Simulate content** *(product-specific)*: The way to preview the content of the extraction file once it has been defined in a journey.

**Guardrails:**

* In a direct mail campaign, audience selection supports up to 100 million profiles.
* You can add up to 50 columns to an extraction file.
* Each column of the extraction file must have a Label.
* Direct Mail supports the Holdout functionality but does not currently support Treatments.

**Prerequisites and permissions:**

* Before creating a direct mail message, make sure you have configured a file routing configuration, which specifies the server where the extraction file should be uploaded and stored.
* Before creating a direct mail message, make sure you have configured a direct mail message configuration, which will reference the file routing configuration.

**Terminology:**

* Canonical name: Direct mail configuration — variants: direct mail message configuration
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform

**FAQ:**

* **When are journey direct mail extraction files generated?** Journey direct mail extraction files are generated according to the file routing frequency. Profiles are included in the next export after they reach the Action activity with the Direct mail channel selected.
* **Why can a journey produce multiple direct mail files during a day?** With a file routing frequency shorter than 24 hours, profiles can arrive in different export windows and produce multiple files during a day. To ensure one file per day, use a 24-hour routing frequency.
* **When are campaign direct mail extraction files generated?** Campaign direct mail extraction files are generated when the campaign starts. For recurring campaigns, a file is generated for each campaign execution.
* **Where is the extraction file written on the server?** By default, the file is written to the root directory on the server. The Filename field also accepts the format "/your/path/here/Filename.csv", where the specified path is the target directory on the selected server.
* **Which configuration is used by default when adding a direct mail message to a journey?** The configuration field is pre-filled, by default, with the last configuration used for that channel by the user.
* **How do I sort the extraction file using a column?** Select the column and toggle on the Sort by option. The Sort By icon displays next to the column's label in the Data Fields section.

**Related pages:**

* To create the file routing configuration and the direct mail configuration, and to understand export timing and file generation: [Configure direct mail channel](/help/using/direct-mail/direct-mail-configuration.md)
* For more information on how to configure a journey: [Create your first journey](/help/using/building-journeys/journey-gs.md)
* To preview and test the extraction file content: [Learn how to preview and test content](/help/using/content-management/preview-test.md)
* To define the target audience of the campaign: [About Adobe Experience Platform audiences](/help/using/audience/about-audiences.md)
* To select the identity namespace: [Configure a unitary event](/help/using/event/about-creating.md)
* To work with Holdout: [Learn how to work with experiments](/help/using/content-management/get-started-experiment.md)
* To configure the schedule of the campaign: [Schedule the Action campaign](/help/using/campaigns/campaign-schedule.md)
* To add a decision policy in direct mail: [Learn how to add a decision policy in direct mail](/help/using/experience-decisioning/create-decision-policy.md)
* For batch decisioning workflows and examples (personalized direct mail or export to downstream systems): [Batch decisioning in direct mail](/help/using/experience-decisioning/batch-decisioning-direct-mail.md)
* To select the profile attributes of a column: [personalization editor](/help/using/personalization/personalization-build-expressions.md)
* To test the direct mail message and send it to your audience: [Learn how to test & send direct mail messages](/help/using/direct-mail/test-send-direct-mail.md)
* For common questions about direct mail: [Get started with direct mail](/help/using/direct-mail/get-started-direct-mail.md)
* Related topic: [Content authoring errors](/help/using/content-management/content-authoring-errors.md)

**Personas:**

* **marketer:** Can add a direct mail message to a journey with an Action activity with the Direct mail channel selected, from the Actions section of the palette. Can add a direct mail message to a Scheduled - Marketing campaign by choosing Direct mail in the Actions section and selecting a Direct mail configuration. Can set the Filename, enable Append timestamp to export filename and add Notes as header or footer of the extraction file. Can add columns with a Label and Data from the personalization editor, up to 50 columns. Can sort the extraction file with the Sort by option, reorder columns by drag and drop and remove them. Can preview the extraction file content in a journey using Simulate content. Where: "Add a Direct mail message".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Access the Campaigns menu, then select Create campaign.
* **Previous:** Before creating a direct mail message, make sure you have configured a file routing configuration which specifies the server where the extraction file should be uploaded and stored: [file routing configuration](/help/using/direct-mail/direct-mail-configuration.md); Before creating a direct mail message, make sure you have configured a direct mail message configuration which will reference the file routing configuration: [direct mail message configuration](/help/using/direct-mail/direct-mail-configuration.md)
* **Next:** When the extraction file is ready, complete the configuration of the journey to send it: [Create your first journey](/help/using/building-journeys/journey-gs.md); Once the extraction file is configured, test the direct mail message and send it to your audience: [Learn how to test & send direct mail messages](/help/using/direct-mail/test-send-direct-mail.md)

+++

<!-- ai-section-version: 1 | source-hash: e8d299c4 -->
