---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This use case shows how to use profile, offer decision, and context personalization in a single push notification that is sent to a customer with information on the order and a personalized offer when an event is pushed to Journey Optimizer because a customer order is updated.

**Intents:**

* Create a journey with an entry event and an Action activity with the Push channel selected.
* Add profile personalization, such as the profile's first name field, to the Title field of the push notification.
* Insert the order number field of the event in the Title field from the Contextual attributes menu.
* Insert the order item name and the order progress in the Body field from the Contextual attributes menu.
* Insert a decisioning variable in the Body field from the Offer decisions menu by selecting the placement and the decision.
* Test the journey with Trigger an event and a test profile, and publish the journey.

**Glossary:**

* **Profile personalization:** message personalization based on a profile field.
* **Offer decision personalization:** personalization based on decision management variables.
* **Context personalization:** personalization based on contextual data from the journey.
* **Events** *(product-specific)*: under Journey Orchestration in the Contextual attributes menu, the category that regroups all fields from the event or events placed before the Action activity with a channel selected in the journey.
* **Journey Properties** *(product-specific)*: under Journey Orchestration in the Contextual attributes menu, the technical fields related to the journey for a given profile, for example the journey ID or the specific errors encountered.

**Guardrails:**

* Contextual attributes are only available if a journey has passed contextual data to the message.
* Test mode only works with test profiles. The profile identifier needs to correspond to a test profile.

**Prerequisites and permissions:**

* An order event including the order number, status and item name is configured.
* A decision is created.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer

**FAQ:**

* **Which types of personalization does this use case use?** Profile personalization, offer decision personalization, and context personalization, in a single push notification message.
* **What is needed before starting this use case?** An order event including the order number, status and item name, and a decision.
* **When are contextual attributes available in the message?** Contextual attributes are only available if a journey has passed contextual data to the message.
* **Which fields does the Events category contain?** All fields from the event or events placed before the Action activity with a channel selected in the journey.
* **Which profiles can be used to test the journey?** Test mode only works with test profiles, and the profile identifier needs to correspond to a test profile.
* **What happens when the test event is sent?** The push notification is sent and displayed on the test profile's mobile phone.

**Related pages:**

* To configure the order event: [Work with journey events](/help/using/event/about-events.md)
* To create a decision: [Create decisions](/help/using/offers/offer-activities/create-offer-activities.md)
* To configure and design the push notification message: [Configure a push notification](/help/using/push/create-push.md)
* To learn more about Journey Properties: [Journey Orchestration documentation](/help/using/building-journeys/expression/journey-properties.md)

**Personas:**

* **developer:** Can insert the profile's first name field in the Title field of the push notification. Can insert the order number field of the event in the Title field from the Contextual attributes menu. Can insert the order item name and the order progress in the Body field from the Contextual attributes menu. Can insert a decisioning variable in the Body field from the Offer decisions menu. The page states that contextual attributes are only available if a journey has passed contextual data to the message. Where: "Step 3 - Add personalization on contextual data".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Select the Journeys menu and create a new journey.
* **Success check:** The push notification is sent and displayed on the test profile's mobile phone.

+++

<!-- ai-section-version: 1 | source-hash: 12c8ef7e -->
