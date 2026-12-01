---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Insert an offer decision in a Journey Optimizer email with the Offer decision content component of the Email Designer, then preview the offers that test profiles receive.

**Intents:**

* Insert a decision in an email so that the Decision Management engine picks the best offer to deliver to each customer.
* Add an Offer decision content component to an email in the Email Designer.
* Select a placement and a decision matching that placement for the Offer decision content component.
* Preview the different offers that are part of the decision added to the email, using the Offer section or the content components arrows.
* Preview the offer displayed for different test profiles with Simulate content (AEP profiles).

**Glossary:**

* **Decision:** In Journey Optimizer emails, an element that leverages the Decision Management engine to pick the best offer to deliver to the customer. *(product-specific)*
* **Placement:** A container used to showcase offers. *(product-specific)*
* **Simulate content (AEP profiles):** The choice in the Simulate content dropdown used to preview the email with test profiles, identified by an identity namespace and an identity value. *(product-specific)*
* **Simulate content:** Selected directly, used to test content variations with sample input data or AI auto-generation instead of test profiles. *(product-specific)*

**Guardrails:**

* Only decisions that are compatible with the selected placement display in the list of decisions for the Offer decision content component.

**Prerequisites and permissions:**

* An offer decision must be defined before you insert a decision in an email.

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP
* Canonical name: Offer decision — variants: decision

**FAQ:**

* **What must be in place before I insert a decision in an email?** You must define an offer decision before starting.
* **Why does a decision not display in the list after I select a placement?** Only decisions that are compatible with the selected placement display in the list.
* **When are the offers displayed to profiles?** After you save your changes, the offers are ready to be displayed to the relevant profiles when the message is sent as part of a journey.
* **How can I preview the different offers of a decision in an email?** Use the Offer section or the content components arrows, or select test profiles with Simulate content (AEP profiles) and preview the message for each test profile in the Preview tab.
* **How do I test content variations with sample input data or AI auto-generation?** Select Simulate content directly instead of Simulate content (AEP profiles).

**Examples:**

* Personalized discount: a decision displays in the email a special discount offer that varies according to the recipient's loyalty level.
* Placement: an "email top image" placement, created in the Offer Library to display image-type offers situated to the top of messages; in this example, only one offer activity matches the "email top image" placement.
* Test profiles: with the Email namespace as the Identity namespace, the Identity value is the email address of a test profile. Selecting different test profiles in the Preview tab displays the offer corresponding to each profile.

**Related pages:**

* To create and manage offers: [Get started with Decision Management](/help/using/offers/get-started/starting-offer-decisioning.md)
* For a full end-to-end example showing how to configure offers, use them in a decision and use this decision in an email: [Use personalized offers in an email](/help/using/offers/offers-e2e.md)
* Before inserting a decision in an email: [define an offer decision](/help/using/offers/offer-activities/create-offer-activities.md)
* To use content components: [Use Email Designer content components](/help/using/email/content-components.md)
* For more on placements: [Placements](/help/using/offers/offer-library/creating-placements.md)
* To test content variations with sample input data or AI auto-generation: [Learn how to simulate content variations](/help/using/test-approve/simulate-sample-input.md)
* For more on Adobe Experience Platform identity namespaces: [Get Started with Identities in Journey Optimizer](/help/using/audience/get-started-identity.md)

**Personas:**

* **marketer:** Can insert a decision in an email by adding an Offer decision content component in the Email Designer. Can select Select Offer decision in the Offer decision tab, select a placement, then select a decision matching that placement and select Add. Can preview the different offers of the decision with test profiles chosen through Simulate content (AEP profiles) and the Preview tab. The page states that only decisions that are compatible with the selected placement display in the list. Where: "Insert a decision in an email".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Create your email, then open the Email Designer to configure its content.
* **Success check:** The decision is now added to the component, and after saving your changes, your offers are ready to be displayed to the relevant profiles when sending the message as part of a journey.
* **Previous:** Before starting to insert a decision in an email, you must define an offer decision: [define an offer decision](/help/using/offers/offer-activities/create-offer-activities.md)

+++

<!-- ai-section-version: 1 | source-hash: 092c20a2 -->
