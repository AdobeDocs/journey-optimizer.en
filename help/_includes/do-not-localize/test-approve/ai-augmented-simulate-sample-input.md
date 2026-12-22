---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** In the classic experience of Simulate content variations, you can create content variants manually, from a file, with AI auto-generation or from simulated users, then preview your content with them and send email proofs.

**Intents:**

* Add variants manually with the Edit and Create sample buttons, or from a CSV, JSON or JSONLINES file with the Upload data button.
* Auto-generate content variants with AI with the Generate button to cover personalization fields and conditional branches.
* Select variants from existing simulated users with the Select variants button.
* Preview your content in the preview pane by selecting a variant from the list.
* Send email proofs to one or more recipients for one or more selected variants with the Send Proof button.
* Track the proof sending with the View proofs button in the simulate content screen.

**Glossary:**

* **Variant:** A version of the content with different values for its attributes. *(product-specific)*
* **Classic experience:** The experience you open by selecting Simulate content from your content, then Old experience in the bottom action bar. *(product-specific)*
* **Auto-generate content variants:** AI-based simulation in Journey Optimizer that analyzes your content, identifies personalization fields and conditional branches, and creates as many variants as needed to cover them with meaningful values. *(product-specific)*
* **Simulated users:** Temporary, profile-like entities created for testing without using persistent profiles in Adobe Experience Platform. Simulated users are saved and can be reused across journeys and by other users, and are created and managed from the journey Simulation feature. *(product-specific)*

**Guardrails:**

* Variants are not stored within Adobe Experience Platform but in your user browser session: they do not display when you log off or when you work from another device.
* Only the following data types are supported when entering data for your variants: number (integer and decimal), string, boolean and date type. Any other data type shows an error.
* You can add up to 30 variants when adding them using a file or manually.
* When using AI auto-generation, the system determines how many variants to create based on your content (personalization fields and conditional branches), up to a maximum of 40 variants (hard limit).
* To upload multiple variants in a single file, you must use the JSONLINES (JSONL) format, with one variant per line. Other file formats do not support multiple variants.
* Selecting Generate replaces all existing content variants in the list, including any you added manually or from a file, with the AI-generated variants.
* Changes you make manually to the values of a variant based on a simulated user are not saved back to the simulated user.
* You can add up to 10 proof recipients.
* The mirror page link is not active in proofs sent for variants. It only activates in the final message.

**Applicability:**

* Simulating content variations applies to the Email, Mobile messages and Push notification channels.
* Simulating content variations applies to all inbound channels (Web, Code-based experience, In-app, Content cards).
* Simulating content variations applies to Orchestrated campaigns.
* Simulating content variations applies to Journey Optimizer multilingual content and content experiment capabilities, and to testing your content templates.
* Simulating content variations applies to both profile and contextual attributes.
* Inbox rendering and spam reports do not apply to the classic experience. They are available in the new experience and with Simulate content (AEP profiles), which you select from the Simulate content dropdown.

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: JSONLINES — Acronym: JSONL
* Canonical name: classic experience
* Do not confuse: "classic experience" ≠ "new experience" (the redesigned simulation experience, with all variants in a scrollable side-by-side grid and a consolidated bottom action bar)

**FAQ:**

* **How many variants can I add?** Up to 30 when adding them using a file or manually. With AI auto-generation, the system determines the number based on your content, up to a maximum of 40 variants.
* **Are my variants saved?** Variants are not stored within Adobe Experience Platform but in your user browser session, so they do not display when you log off or when you work from another device. Simulated users, by contrast, are saved and can be reused.
* **What happens to my manual variants when I select Generate?** Generate replaces all existing content variants in the list, including any you added manually or from a file, with the AI-generated variants.
* **Which file format do I use to upload several variants in one file?** The JSONLINES (JSONL) format, with one variant per line.
* **Are inbox rendering and spam reports available in the classic experience?** No. They are available in the new experience and with Simulate content (AEP profiles).
* **What happens when I select several variants for a proof?** The email includes as many proofs as selected variants.

**Examples:**

* In Add variants manually or from a file, an email that contains the two personalization fields "First name" and "City" shows them in the list of a blank variant, with no values entered and no personalized content in the preview pane.
* In Add variants from a file, the example JSON syntax sets `profile.attributes.person.name.lastName` to "Doe" and `profile.attributes.person.name.firstName` to "John".

**Related pages:**

* To explore the redesigned simulation experience: [Explore the new experience](/help/using/test-approve/simulate-content-variations.md)
* For inbox rendering and spam reports: [new experience](/help/using/test-approve/simulate-content-variations.md#email-capabilities)
* For the full procedure to create, save, and reuse simulated users: [Create and manage simulated users](/help/using/building-journeys/simulate-journey.md#test-users)
* To learn more about the mirror page link: [Add links & track messages](/help/using/email/message-tracking.md#mirror-page)

**Personas:**

* **marketer:** Can add variants manually with the Edit and Create sample buttons. Can upload variants from a file with the Upload data button, using a CSV, JSON or JSONLINES template. Can auto-generate content variants with AI with the Generate button to cover personalization fields and conditional branches. Can select variants from existing simulated users with the Select variants button. Can preview content in the preview pane by selecting a variant from the list. Can send email proofs for one or more selected variants to up to 10 proof recipients with the Send Proof button. Can track the proof sending with the View proofs button. The page states that selecting Generate replaces all existing content variants in the list, including any added manually or from a file. Where: "Create content variants".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** From your content, select Simulate content, then select Old experience in the bottom action bar to open the classic experience.
* **Success check:** The preview pane updates to show how your content renders with the entered values.
* **Previous:** Before selecting variants from simulated users, create them from the journey Simulation feature: [Create and manage simulated users](/help/using/building-journeys/simulate-journey.md)

+++

<!-- ai-section-version: 1 | source-hash: 39d6460e -->
