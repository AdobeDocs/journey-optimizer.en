---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to assign a priority score (0-100) to a journey, campaign, or inbound channel action so the most important communication takes precedence when a profile qualifies for more than one under a constraint such as a frequency cap.

**Intents:**

* Assign a priority score to a journey or campaign in its properties
* Assign a priority score to an inbound channel action in the [!UICONTROL Action] activity
* Give a campaign a score of 100 when you want to make sure its content is shown
* Override the inherited journey priority for an action by unselecting [!UICONTROL Use journey priority]

**Glossary:**

* **Priority score**: A numeric value from 0-100 assigned to a journey, campaign, or action; the higher the number, the higher the priority *(product-specific)*
* **[!UICONTROL Use journey priority]**: Option, selected by default, that inherits the action's priority from the overall journey priority score *(product-specific)*
* **[!UICONTROL Conflict management]**: Section of the [!UICONTROL Action] activity where the action priority is set *(product-specific)*
* **Inbound channel action**: An action of the web, in-app, or code-based inbound channels, defined in the [!UICONTROL Action] activity, to which a priority score can be assigned *(product-specific)*

**Guardrails:**

* Enter a numeric value from 0-100 in the [!UICONTROL Priority score] field; the higher the number, the higher the priority.
* In campaigns, priority score is available for the web, in-app, and code-based inbound channels only.
* In the [!UICONTROL Action] activity, priority score is available for the web, in-app, and code-based inbound channels only.
* If two journeys or campaigns have the same priority score, the system does not have a tie-breaking mechanism; ensure priority scores are unique to avoid conflicts.
* In the [!UICONTROL Action] activity, [!UICONTROL Use journey priority] is selected by default, so the action inherits the journey's priority score until you unselect it.

**Terminology:**

* Canonical name: priority score — variants: priority
* Synonyms: none
* Do not confuse: journey or campaign "[!UICONTROL Priority score]" ≠ action "[!UICONTROL Priority]" (which by default inherits the journey score via [!UICONTROL Use journey priority])

**FAQ:**

* **Q: What range can a priority score take?** — A numeric value from 0-100, where the higher the number, the higher the priority.
* **Q: How do I make sure a specific campaign is shown?** — The page gives this example: to make sure the campaign content is shown, give it a score of 100.
* **Q: What happens if two items share the same priority score?** — The system has no tie-breaking mechanism, so ensure priority scores are unique.
* **Q: On which channels is priority score available?** — The web, in-app, and code-based inbound channels only.
* **Q: How does an action get its priority?** — By default it inherits the journey priority via [!UICONTROL Use journey priority]; unselect that option to set a separate value from 0-100.

**Personas:**

* **marketer:** Can enter a priority score from 0-100 in the Priority score field in journey or campaign properties, where higher means higher priority. Can also set a separate priority for an inbound channel action in the Priority field, after unselecting Use journey priority. The page states that if two journeys or campaigns have the same priority score, the system does not have a tie-breaking mechanism. Where: "Guardrails".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Enter a numeric value from 0-100 in the Priority score field located in the journey or campaign properties.
* **Success check:** You can give a campaign a score of 100, as the page states this makes sure its content is shown.
* **Next:** Assign a priority score to an inbound channel action within the Action activity: [Use the Action activity](/help/using/building-journeys/journey-action.md)

+++

<!-- ai-section-version: 1 | source-hash: 60a45a6b -->
