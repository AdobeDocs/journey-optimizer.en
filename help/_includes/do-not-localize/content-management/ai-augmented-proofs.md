---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to send email proofs using test profile data so recipients can review rendering, content, and personalization before the message goes to the main audience.

**Intents:**

* Send email proofs with test profiles by selecting Send proof in the Simulate screen.
* Add proof recipients by typing a recipient's email in the Send proof window and selecting Add, to send the proof to yourself or members of your organization.
* Select the Test profiles to use to personalize the content of the proof message.
* Add a prefix to the subject line of the proof if needed.
* Check the status of sent proofs by selecting View proofs in the Simulate screen.
* For API-triggered and Action (scheduled) campaigns, send proofs programmatically using the Simulations API.

**Glossary:**

* **Proof** *(product-specific)*: A specific message that allows you to test a message before sending it to the main audience. Recipients of the proof are in charge of approving the message: rendering, content, personalization settings, configuration.
* **Simulate content (AEP profiles)** *(product-specific)*: The simulation method selected from the Simulate content dropdown to send proofs with test profiles.
* **Simulate content** *(product-specific)*: The simulation method used to send proofs for content variations created with sample input data or AI auto-generation.

**Guardrails:**

* All existing frequency capping rules apply to proofs, for example maximum sends per profile.
* The link to the mirror page in a proof is not active. The link only activates once the final message is sent.
* You can add up to ten recipients for a proof delivery.
* Only alphanumeric characters and special characters such as . - _ ( ) [ ] are allowed as prefix to the subject line of a proof.
* Sending proofs programmatically using the Simulations API is not supported for Orchestrated campaigns.
* Assets and images are accessible in delivered content or proof content for up to 2 years (730 days) since their first publication in any fragment or inline message.
* Re-publishing assets and images is required after the expiry period (any time after 730 days) to keep them accessible for another 2 years.
* Any re-publication of assets and images done within 730 days of the first publication does not extend their expiry to the next 730 days.

**Prerequisites and permissions:**

* To send email proofs using test profiles data, you must first select test profiles.

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform

**FAQ:**

* **How many recipients can I add to a proof?** You can add up to ten recipients for your proof delivery.
* **How many proof messages does each recipient receive?** Each recipient of the proof receives as many messages as the number of selected test profiles.
* **What happens when a test profile has already reached the frequency cap limit?** Proofs show as finished but no email is delivered.
* **Is the mirror page link active in a proof?** No. The link to the mirror page in a proof is not active; it only activates once the final message is sent.
* **How can I confirm mirror page rendering before launch?** Send the final message to a small, controlled internal audience rather than to your live customer list.
* **How do I check the status of the proofs I sent?** Back in the Simulate screen, select View proofs.

**Troubleshooting:**

* Proofs show as finished but no email is delivered, when a test profile has already reached the frequency cap limit: for repeated testing, consider using unique test profiles or adjusting frequency caps for proofing scenarios as needed.

**Examples:**

* If you added five recipient emails and selected ten test profiles, you send fifty proof messages, and each recipient receives ten of them.

**Best practices:**

* Recommendation: it is recommended to send proofs after each modification to the message content.

**Related pages:**

* To send proofs for content variations created with sample input data or AI auto-generation: [Learn how to send proofs for content variations](/help/using/test-approve/simulate-content-variations.md)
* For the frequency capping rules that also apply to proofs: [frequency capping rules](/help/using/conflict-prioritization/channel-capping.md)
* For more about mirror pages: [Learn more about mirror pages](/help/using/email/message-tracking.md)
* To select the test profiles required before sending email proofs: [test profiles](/help/using/content-management/test-profiles.md)
* If sending a proof returns an error code: [Proof and simulation errors](/help/using/content-management/proof-simulation-errors.md)

**Personas:**

* **marketer:** Can send email proofs using test profiles data by selecting Send proof in the Simulate screen. Can add up to ten recipients for the proof delivery by typing each recipient's email in the Send proof window and selecting Add. Can select the Test profiles to use to personalize the message content. Can add a prefix to the subject line of the proof, using only alphanumeric characters and special characters such as . - _ ( ) [ ]. Can check the status of proofs by selecting View proofs back in the Simulate screen. The page states that each recipient of the proof receives as many messages as the number of selected test profiles. Where: "Send proofs".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** In the Simulate screen, select Send proof.
* **Previous:** To send email proofs using test profiles data, you must first select test profiles: [test profiles](/help/using/content-management/test-profiles.md)

+++

<!-- ai-section-version: 1 | source-hash: 71e16e47 -->
