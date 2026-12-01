---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The Stop action activity removes a profile from one or more selected upstream inbound activities (in-app, content card, web, or code-based experience) without ending the journey.

**Intents:**

* Choose where to place the Stop action activity on a journey path.
* Add a Label to the Stop action activity and, in the Action field, select the upstream inbound activity that you want to remove the profile from.
* Target additional inbound activities by selecting Stop another action and selecting another activity.
* Identify which Stop action configurations generate an error and which generate a warning.

**Glossary:**

* **Stop action** *(product-specific)*: A journey activity. When a profile reaches this step, it stops qualifying for the selected experiences and continues progressing in the journey. Other inbound activities are not affected.
* **Unavailable activity** *(product-specific)*: How an inbound activity that has been deleted appears.

**Guardrails:**

* Up to five inbound activities per Stop action activity (hard limit): selecting no inbound activity, or more than five inbound activities, generates an error.
* The Stop action activity must be downstream of the inbound activities it targets, on the same journey path. Selecting an inbound activity that is not upstream of Stop action on the same journey path generates an error.
* Selecting the same inbound activity more than once generates an error.
* A selected inbound activity that has been deleted generates an error.
* Selecting an inbound activity that was already stopped earlier in the journey generates a warning.
* Stopping an inbound activity immediately after it is activated generates a warning.
* Placing the Stop action activity immediately before End generates a warning.

**Terminology:**

* **Do not confuse:** "Stop action" ≠ "stopping a journey": stopping a journey halts all profiles progressing through it, while Stop action applies only to the selected inbound activities for the profile that reaches this step.

**FAQ:**

* **What happens when a profile reaches the Stop action activity?** The profile stops qualifying for the selected experiences and continues progressing in the journey. Other inbound activities are not affected.
* **How many inbound activities can a Stop action activity target?** Up to five. To target additional inbound activities, select Stop another action and select another activity.
* **Can other activities be placed between the inbound activity and Stop action?** Yes. Other activities, such as Wait or Reaction, can be placed between the inbound activity and Stop action.
* **What happens if the profile re-enters the journey?** The experience activates again when the profile reaches it.
* **Is it necessary to place Stop action immediately before End?** No. Placing Stop action immediately before End is unnecessary because inbound activities are already removed when the profile exits the journey, and this placement generates a warning.
* **How is Stop action different from stopping a journey?** Stopping a journey halts all profiles progressing through it. Stop action applies only to the selected inbound activities for the profile that reaches this step.

**Examples:**

* **Stop an in-app reminder after registration:** A journey shows an in-app experience encouraging a profile to register for an event. Once the journey detects that the profile has registered, use Stop action to remove the profile from the upstream inbound activity that shows the in-app experience. The profile no longer qualifies for the registration reminder but continues through the remaining journey steps, such as receiving an event preparation email.
* **Stop purchase promotions after conversion:** A journey makes a promotional web or code-based experience available to a profile. After the journey detects a purchase, use Stop action to remove the profile from the upstream promotional activities so the profile no longer qualifies for those experiences. The profile can continue through post-purchase steps in the same journey.
* **Replace a code-based experience:** Activate code-based experience A, add a Wait activity, then use Stop action to stop experience A before activating code-based experience B. This sequence replaces the first experience while the profile continues through the journey.

**Best practices:**

* Avoid placing the Stop action activity immediately after an inbound activity, as this can prevent the profile from seeing the inbound experience.
* Placing the Stop action activity immediately before End is redundant because inbound activities are already removed when the profile exits the journey.
* Give inbound activities distinct labels: the Action dropdown shows only activity names, and two activities can have the same name.

**Related pages:**

* To halt all profiles progressing through a journey: [stopping a journey](/help/using/building-journeys/end-journey.md)
* To start designing a journey: [Create your first journey](/help/using/building-journeys/journey-gs.md)

**Personas:**

* **marketer:** Can add a Stop action activity to remove a profile from one or more selected upstream inbound activities without ending the journey. Can add a Label and, in the Action field, select the upstream inbound activity to remove the profile from. Can select Stop another action to target additional inbound activities and select up to five activities. Can place other activities, such as Wait or Reaction, between the inbound activity and Stop action. The page states that the Stop action activity must be downstream of the inbound activities it targets, on the same journey path. Where: "Configure the activity".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Select the plus (+) icon downstream of the inbound activity on the same journey path and select Stop action from the list.
* **Success check:** When a profile reaches the Stop action activity, it is removed from the selected inbound experiences and continues progressing in the journey.
* **Previous:** To start designing your journey: [Create your first journey](/help/using/building-journeys/journey-gs.md)

+++

<!-- ai-section-version: 1 | source-hash: 11828bcb -->
