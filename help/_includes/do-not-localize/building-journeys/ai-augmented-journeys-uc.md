---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page presents a use case that combines a Read Audience, an event, reaction events and email and push messages in one journey, and a multi-phase loyalty journey that is decomposed into smaller, focused sub-journeys connected with the Jump activity.

**Intents:**

* Create an audience and use it in a journey with a Read Audience activity.
* Configure a rule-based event that is sent to the journey when a customer makes a purchase.
* Design a journey that sends email and push messages, using a Reaction event with a timeout path and the purchase event.
* Validate, test and publish the journey.
* Apply sub-journey decomposition to a multi-phase loyalty journey.

**Glossary:**

* **Read Audience activity** *(product-specific)*: the activity with which all individuals belonging to an audience can enter the journey. In the Send multi-channel messages use case, the journey starts with it and uses the audience created previously.
* **Event ID condition** *(product-specific)*: the field of the event configuration in which you define the condition used by the system to identify the events that trigger the journey.
* **Reaction event with Email opened selected** *(product-specific)*: an event that is triggered when an individual belonging to the audience opens the email.
* **Timeout path** *(product-specific)*: another path, created when the Define the event timeout box is checked, a duration is defined and Set a timeout path is checked, for individuals who do not open the first message.
* **Sub-journey**: a smaller, focused journey that covers one phase of a complex, multi-phase journey. Sub-journey decomposition breaks the end-to-end journey into one sub-journey per phase.
* **Jump activity** *(product-specific)*: the activity used to connect the sub-journeys so that profiles pass seamlessly from one phase to the next.

**Prerequisites and permissions:**

* Send multi-channel messages use case: configure an audience for all customers living in Atlanta, San Francisco, or Seattle and born after 1980.
* Send multi-channel messages use case: configure a purchase event.

**Applicability:**

* Sub-journey decomposition: applies to any journey that spans multiple milestones or business phases.

**Terminology:**

* Canonical name: Read Audience activity — variants: Read Audience

**FAQ:**

* **What happens to individuals who do not open the first message?** In this use case, the "follow-up" message is sent to the individuals who do not open the first message within the next day (the event timeout duration is 1 day in this example). It is defined in an Action activity with the Email channel selected, in the timeout path.
* **How is the "thank you" push message triggered?** The purchase event is sent to the journey when a customer makes a purchase. When the journey receives the event, it triggers the "thank you" message, defined in an Action activity with the Push channel selected after the event, in the first path.
* **What should be done before testing the journey?** Select Validate in the journey header, resolve any errors in the Alerts panel and validate again before testing.
* **How is the test mode activated?** Use the Test toggle, located in the top right corner.
* **How is the journey published?** When the journey is ready, publish it using the Publish button, located in the top right corner.
* **Why decompose a complex, multi-phase journey into sub-journeys?** Complex multi-phase journeys quickly generate a large number of unique customer paths. Decomposing them into one sub-journey per phase keeps each journey manageable, testable, and independently maintainable.

**Examples:**

* Send multi-channel messages use case: a first email message is sent to all customers belonging to a specific audience. If the customer opens the email, the system waits for a purchase and sends a push message to thank the customer. If there is no reaction, a follow-up email is sent. In this example, the event timeout duration is 1 day.
* Audience creation in the Send multi-channel messages use case: the example uses the City and Birth year attribute fields.
* Purchase event in the Send multi-channel messages use case: several payload fields, for example the product purchased, the purchase date, and the purchase ID. In the Event ID condition field, for example, add a `purchaseMessage` field and define the rule `purchaseMessage="thank you"`.
* Multi-phase loyalty journey scenario: a loyalty program guides customers through three milestones using two marketing channels (email and push): Phase 1 — Download the mobile app (a follow-up reminder is sent if the customer has not acted within a set period), Phase 2 — Make a first transaction, Phase 3 — Make a second transaction.
* Multi-phase loyalty journey paths: even with this straightforward strategy, the loyalty journey exposes more than 20 unique paths a customer can take. Complexity grows exponentially with each additional touchpoint or channel.
* Sub-journey decomposition of the loyalty journey: Phase 1 — App download (entry condition: Customer joins the loyalty program; business objective: Drive mobile app download); Phase 2 — First transaction (entry condition: Customer downloads the app; business objective: Drive first loyalty transaction); Phase 3 — Second transaction (entry condition: Customer completes first transaction; business objective: Drive second loyalty transaction).

**Related pages:**

* For more information on audiences: [About Adobe Experience Platform audiences](/help/using/audience/about-audiences.md)
* To use a rule-based event for the purchase event: [rule-based event](/help/using/event/about-events.md)
* To configure and design an email: [Learn how to configure and design an email](/help/using/email/create-email.md)
* To configure and design a push: [Configure a push notification](/help/using/push/create-push.md)
* For journey validation: [Learn about journey validation](/help/using/building-journeys/publish-journey.md)
* To learn how to use the test mode: [Test your journey](/help/using/building-journeys/testing-the-journey.md)
* To connect the sub-journeys: [Jump](/help/using/building-journeys/jump.md)

**Personas:**

* **marketer:** Can start a journey with a Read Audience activity and send a first message in an Action activity with the Email channel selected. Can add a Reaction event with Email opened selected and set a timeout path, with a 1-day event timeout in this example. Can send a "thank you" message in an Action activity with the Push channel selected after the purchase event. Can validate the journey, activate the test mode with the Test toggle and publish it with the Publish button. Can connect sub-journeys with the Jump activity so that profiles pass seamlessly from one phase to the next. Where: "Design the journey".
* **developer:** Can configure a purchase event with Rule Based selected in the Event ID type field. Can define the Schema and payload Fields, for example the product purchased, the purchase date and the purchase ID. Can define in the Event ID condition field the condition that identifies the events that trigger the journey, for example `purchaseMessage="thank you"`. Can define the Namespace and Profile Identifier of the event. Where: "Configure the event".

**Onboarding:**

* **Level:** Intermediate, Experienced
* **First minimal step:** Create an audience for all customers living in Atlanta, San Francisco, or Seattle and born after 1980.
* **Success check:** The audience is created and the event is configured, both ready to be used in the journey.
* **Next:** To configure and design an email: [Learn how to configure and design an email](/help/using/email/create-email.md); To connect the sub-journeys with the Jump activity: [Jump](/help/using/building-journeys/jump.md)

+++

<!-- ai-section-version: 1 | source-hash: 41a410f2 -->
