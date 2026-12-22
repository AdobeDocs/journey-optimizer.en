---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to preview the direct mail extraction file, validate and activate a direct mail campaign or journey, understand export timing, and manage postal mail consent in Journey Optimizer.

**Intents:**

* Preview the direct mail extraction file with Simulate content or with Simulate content (AEP profiles) and a test profile.
* Check the alerts in the upper section of the editor before activating a direct mail campaign or journey.
* Understand when direct mail export files are generated and why several files can be generated in one day.
* Choose an option when one direct mail file per day is needed.
* Manage the postal mail consent of a profile in Experience Platform.
* Measure the impact of a direct mail campaign or journey in the reports.

**Glossary:**

* **Simulate content** *(product-specific)*: Preview method that tests content variations of the extraction file with sample input data or AI auto-generation.
* **Simulate content (AEP profiles)** *(product-specific)*: Preview method, selected from the Simulate content dropdown, that uses a test profile to check how the extraction file renders.
* **Warnings** *(product-specific)*: Alerts in the upper section of the editor that refer to recommendations and best practices.
* **Errors** *(product-specific)*: Alerts in the upper section of the editor that prevent you from publishing the campaign as long as they are not resolved.
* **Export cycle** *(product-specific)*: One of the fixed 4-hour UTC cycles at which direct mail exports run.
* **consents.marketing.postalMail.val** *(product-specific)*: The Experience Platform profile attribute whose value is `n` when a profile has opted out from receiving direct mail.

**Guardrails:**

* Direct mail exports run on fixed 4-hour UTC cycles at 02:01, 06:01, 10:01, 14:01, 18:01, and 22:01.
* Profiles are included in the next export cycle after they reach the Action activity with the Direct mail channel selected. File creation is based on when profiles arrive there, not on when the campaign or journey was first activated.
* If profiles reach the Action activity with the Direct mail channel selected in different 4-hour windows, Journey Optimizer generates separate export files for each window.
* In Journey Optimizer, consent is handled by the Experience Platform Consent schema. By default, the value for the consent field is empty and treated as consent to receive your communications.
* A profile whose `consents.marketing.postalMail.val` value is `n` is excluded from subsequent deliveries.

**Prerequisites and permissions:**

* Before you test and send a direct mail message, create the message and configure the extraction file.
* Direct mail channel configuration is completed.
* If your campaign is subject to an approval policy, you will need to request approval in order to be able to send your direct mail campaign.

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Experience Platform

**FAQ:**

* **Why can I receive multiple direct mail files in one day?** If profiles reach the Action activity with the Direct mail channel selected in different 4-hour windows, Journey Optimizer generates separate export files for each window. This is expected behavior.
* **Do multiple export files in one day duplicate profiles?** No. Journey Optimizer does not duplicate profiles; it batches them by arrival window.
* **Does the Update profile activity wait for the direct mail export cycle?** No. In journeys, the Update profile activity executes immediately at journey runtime when a profile reaches that activity.
* **What happens when the consent field of a profile is empty?** By default, an empty value is treated as consent to receive your communications.
* **How do I enable direct mail again for a profile that has opted out?** Change the profile attribute back to `consents.marketing.postalMail.val` : `y`. To manage a profile's attributes, go to Experience Platform and access the profile by selecting an identity namespace and a corresponding identity value.
* **Does the exported direct mail file end with a newline?** Yes. By default, the exported file ends with a newline, which ensures compatibility with standard data-processing tools.

**Examples:**

* Export windows: profiles arriving before 14:01 are exported at 14:01, and profiles arriving from 14:02 to 18:01 are exported at 18:01.

**Best practices:**

* If you need one direct mail file per day, consider the following options:
  * 24-hour routing frequency: guarantees one file per day, but introduces delivery latency.
  * Wait Until Time of Day: can align profiles into the same export window, but results depend on journey timing.
  * 4-hour routing frequency: provides the lowest latency, but may generate multiple files per day.

**Related pages:**

* To create the message and configure the extraction file before testing: [create the message and configure the extraction file](/help/using/direct-mail/create-direct-mail.md)
* To complete the channel setup before testing: [direct mail channel configuration](/help/using/direct-mail/direct-mail-configuration.md)
* To test content variations with sample input data or AI auto-generation: [Learn how to simulate content variations](/help/using/test-approve/simulate-sample-input.md)
* For detailed information on how to preview and test content: [Content Management](/help/using/content-management/preview-test.md)
* When your campaign is subject to an approval policy: [Get started with journeys & campaigns approval](/help/using/test-approve/gs-approval.md)
* To complete the configuration of your journey and send it: [journey](/help/using/building-journeys/journey-gs.md)
* To complete the configuration of your campaign and send it: [campaign](/help/using/campaigns/create-campaign.md)
* To measure the impact of a direct mail campaign: [Direct mail campaign report](/help/using/reports/campaign-global-report-cja-direct.md)
* To measure the impact of a direct mail journey: [Direct mail journey report](/help/using/reports/journey-global-report-cja-direct.md)
* To learn more about managing opt-out in Journey Optimizer: [Manage opt-out](/help/using/privacy/opt-out.md)
* For common questions about direct mail: [Get started with direct mail](/help/using/direct-mail/get-started-direct-mail.md)

**Personas:**

* **marketer:** Can preview the extraction file with Simulate content, or with Simulate content (AEP profiles) and a test profile. Can check the warnings and errors in the upper section of the editor before activating the direct mail campaign. The page states that errors prevent you from publishing the campaign, as long as they are not resolved. Where: "Validate & activate the direct mail campaign".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Once the content of the extraction file has been defined, preview it with Simulate content.
* **Previous:** Before you test and send a direct mail message, create the message and configure the extraction file: [create the message and configure the extraction file](/help/using/direct-mail/create-direct-mail.md); Before you test and send a direct mail message, complete the direct mail channel configuration: [direct mail channel configuration](/help/using/direct-mail/direct-mail-configuration.md)
* **Next:** Once sent, measure the impact of your direct mail campaign within the reports: [Direct mail campaign report](/help/using/reports/campaign-global-report-cja-direct.md); Once sent, measure the impact of your direct mail journey within the reports: [Direct mail journey report](/help/using/reports/journey-global-report-cja-direct.md)

+++

<!-- ai-section-version: 1 | source-hash: 438ae13e -->
