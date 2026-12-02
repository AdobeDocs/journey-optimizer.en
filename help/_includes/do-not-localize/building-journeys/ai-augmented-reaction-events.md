---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to use the Reaction activity to respond to message tracking data such as opens and clicks, and how to configure timeout paths for individuals who do not engage.

**Intents:**

* React to clicked or opened messages, for example to send another message if an individual opened the previous email or clicked inside it, or to send a different follow-up message if the individual did not engage with your communication.
* Perform an action, such as sending a follow-up message, when there is no reaction to your messages: create a second path parallel to the Reaction activity and add a Wait activity; the second path is chosen if there is no reaction during the period defined in the Wait activity.
* Select, from the drop-down list of a Reaction activity, the action activity you want to react to, and choose what you want to react to depending on the action you selected.
* Define an event timeout and a timeout path in a Reaction activity.
* Add a Label to a Reaction activity, which is an optional step.

**Glossary:**

* **Reaction activity:** the built-in Reactions event, among the event activities available in the palette, which allows you to react to tracking data related to a message sent within the same journey. This tracking data is captured in real time at the moment it is shared with Adobe Experience Platform. *(product-specific)*
* **Timeout path:** a second path for individuals who did not react within the duration defined as the event timeout of the Reaction activity. *(product-specific)*

**Guardrails:**

* A Reaction activity must be placed immediately after an Action activity with a channel selected in the journey canvas.
* You cannot use a Reaction activity if there is no Action activity with a channel selected before it.
* Placing a Wait activity or any other activity between the Action activity with a channel selected and the Reaction activity is not supported and may result in the Reaction activity not working as expected.
* Reaction events cannot track messages that take place in a different journey.
* Reaction events track clicks on links of the type "tracked".
* Clicks on unsubscription links are also taken into account by reaction events and trigger an Email Click reaction event.
* Mirror page links are not taken into account by reaction events.
* Email opens are tracked using a 0-pixel image included in the email. If email clients (such as Gmail) block images, email opens will not be taken into account.
* The event timeout that you can define in a Reaction activity is between 40 seconds and 90 days.
* When testing a journey that uses a reaction event, the default and minimum value of the test mode Wait time is 40 seconds.

**Terminology:**

* Canonical name: Reaction activity — variants: Reactions event, reaction event
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform

**FAQ:**

* **Where must a Reaction activity be placed?** Immediately after an Action activity with a channel selected, in the journey canvas.
* **Can reaction events track messages that take place in a different journey?** No. Reaction events can only track messages sent within the same journey.
* **How can I perform an action when there is no reaction to my messages?** Create a second path parallel to the Reaction activity and add a Wait activity; the second path is chosen if there is no reaction during the period defined in the Wait activity.
* **Which action activity can I select in the drop-down list of a Reaction activity?** You can select any action activity positioned in the previous steps of the path.
* **Are clicks on unsubscription links taken into account?** Yes. Clicks on unsubscription links are taken into account and trigger an Email Click reaction event.
* **How are email opens tracked?** Email opens are tracked using a 0-pixel image included in the email; if email clients (such as Gmail) block images, email opens will not be taken into account.

**Related pages:**

* To send another message or a follow-up message: [Action activities](/help/using/building-journeys/about-journey-activities.md)
* For the activity to place immediately before a Reaction activity: [channel action activity](/help/using/building-journeys/journey-action.md)
* For testing a journey that uses a reaction event: [Test your journey](/help/using/building-journeys/testing-the-journey.md)

**Personas:**

* **marketer:** Can configure a Reaction activity on the journey canvas to react to clicked or opened messages sent within the same journey. Can add an optional Label and select, from the drop-down list, any action activity positioned in the previous steps of the path. Can choose what to react to depending on the action selected. Can define an event timeout between 40 seconds and 90 days and a timeout path for individuals who did not react within the defined duration. Can perform an action when there is no reaction by creating a second path parallel to the Reaction activity and adding a Wait activity. The page states that a Reaction activity must be placed immediately after an Action activity with a channel selected in the journey canvas. Where: "How to configure reaction events".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Place a Reaction activity immediately after an Action activity with a channel selected on the journey canvas.
* **Previous:** To add the Action activity with a channel selected that must come immediately before a Reaction activity: [channel action activity](/help/using/building-journeys/journey-action.md)
* **Next:** To send another message if an individual opened the previous email or clicked inside it, or a different follow-up message if they did not engage: [Action activities](/help/using/building-journeys/about-journey-activities.md)

+++

<!-- ai-section-version: 1 | source-hash: 5a35c25f -->
