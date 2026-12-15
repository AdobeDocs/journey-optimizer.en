---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Combine event, orchestration, and action activities from the palette to build multi-step, cross-channel scenarios, with best practices to add a label, manage the advanced parameters, and add an alternative path.

**Intents:**

* Start a journey by dragging and dropping an event activity; you can also double-click on it.
* Define a Label and add an optional Description for the activities that allow it (most activities).
* Hide the advanced parameters with the Hide read-only fields button on top of the right pane, for better readability.
* In some particular contexts, override the values of the advanced parameters for specific use by selecting the Enable parameter override icon to the right of the field.
* Before testing or publishing, select Validate in the journey header, resolve any errors in the Alerts panel and validate again before continuing.

**Glossary:**

* **Event activities** *(product-specific)*: The activities of the first category of the palette, on the left side of the screen, where the events configured by the technical user appear. When you start with an event, the journey triggers when the event arrives.
* **Orchestration activities** *(product-specific)*: Conditions that help determine the next step in the journey. They are available from the palette, on the left-hand side of the screen.
* **Action activities** *(product-specific)*: Actions are what you want to happen as a result of some kind of trigger, like sending a message; they are the piece of the journey that the customer experiences. In the palette, the Actions category is below Events and Orchestration. The action activities represent the different available communication channels, and you can combine them to create a cross-channel scenario.
* **Label** *(product-specific)*: Adds a suffix to the name that appears under your activity in the canvas.
* **ID** *(product-specific)*: For some activities, the ID is visible in the pane. It can be used in reporting as a more stable key than the label, which can change.
* **Advanced parameters** *(product-specific)*: Advanced and/or technical parameters that most activities display and that you cannot modify.

**Guardrails:**

* When an error occurs in an action or a condition, the journey of an individual stops. The only way to make it continue is to check the box Add an alternative path in case of a timeout or an error.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO
* Canonical name: Adobe Campaign Standard — Acronym: ACS

**FAQ:**

* **How does a profile move through a journey?** Once a profile enters a journey, it moves through it on its own. Each profile can take a different path and pace.
* **Why define a Label for an activity?** A Label is useful if you use the same activity several times in your journey and want to identify them more easily. It also makes debugging easier in case of errors and makes reports easier to read.
* **Why use the ID of an activity in reporting?** For some activities, the ID is visible in the pane. This ID can be used in reporting as a more stable key than the label, which can change.
* **Can you override the values of the advanced parameters?** In some particular contexts, you can override the values of the advanced parameters for specific use. To force a value, select the Enable parameter override icon to the right of the field.
* **How do you display the advanced parameters when they are hidden?** Select the Show read-only fields button.
* **What happens when an error occurs in an action or a condition?** The journey of an individual stops. The only way to make it continue is to check the box Add an alternative path in case of a timeout or an error.

**Examples:**

* Event activities: personalized journeys start with events such as an online purchase.
* Orchestration activities: the conditions can include whether the person has an open support case or completed a purchase, the local weather forecast, or whether the person reached 10,000 loyalty points.

**Related pages:**

* Events configured by the technical user: [Work with journey events](/help/using/event/about-events.md)
* Event activity available in the first category of the palette: [General events](/help/using/building-journeys/general-events.md)
* Event activity available in the first category of the palette: [Reaction](/help/using/building-journeys/reaction-events.md)
* Event activity available in the first category of the palette: [Audience Qualification](/help/using/building-journeys/audience-qualification-events.md)
* Orchestration activity available from the palette: [Optimize](/help/using/building-journeys/optimize.md)
* Orchestration activity available from the palette: [Read Audience](/help/using/building-journeys/read-audience.md)
* Orchestration activity available from the palette: [Wait](/help/using/building-journeys/wait-activity.md)
* Orchestration activity available from the palette: [Journey Fragments](/help/using/building-journeys/journey-fragments.md)
* Orchestration activity available from the palette: [Content decision](/help/using/building-journeys/content-decision.md)
* Orchestration activity available from the palette: [Dataset lookup](/help/using/building-journeys/dataset-lookup.md)
* Built-in channel actions available from the Action activity, in the Actions category of the palette: [Built-in channel actions](/help/using/building-journeys/journey-action.md)
* Activity available in the Actions category of the palette: [Custom actions](/help/using/building-journeys/using-custom-actions.md)
* Activity available in the Actions category of the palette: [Jump](/help/using/building-journeys/jump.md)
* Using a third-party system to send messages, you can create a specific custom action: [Get started with custom actions](/help/using/action/action.md)
* Working with Adobe Campaign and Adobe Journey Optimizer: [Adobe Journey Optimizer and Adobe Campaign v7/v8](/help/using/action/acc-action.md)
* Working with Adobe Campaign and Adobe Journey Optimizer: [Adobe Journey Optimizer and Adobe Campaign Standard](/help/using/action/acs-action.md)
* Set up specific actions to send messages: [Adobe Journey Optimizer and Adobe Marketo Engage](/help/using/action/marketo-engage.md)
* Override the values of the advanced parameters in some particular contexts: [Manage the default execution fields](/help/using/configuration/primary-email-addresses.md)
* Alternative path in case of a timeout or an error: [Design your journey](/help/using/building-journeys/using-the-journey-designer.md)
* Journey validation before testing or publishing: [Learn about journey validation](/help/using/building-journeys/publish-journey.md)
* Troubleshoot errors in activities and in the journey: [Troubleshoot errors before testing your journey](/help/using/building-journeys/troubleshooting.md)

**Personas:**

* **marketer:** Can combine event, orchestration, and action activities to build multi-step, cross-channel scenarios, and start a journey by dragging and dropping an event activity. Can define a Label and an optional Description for most activities, and hide the advanced parameters with the Hide read-only fields button. Can override advanced parameter values in some particular contexts by selecting the Enable parameter override icon to the right of the field. Can select Validate in the journey header before testing or publishing, then resolve any errors in the Alerts panel and validate again. The page states that when an error occurs in an action or a condition, the journey of an individual stops. Can make that journey continue only by checking the box Add an alternative path in case of a timeout or an error. Where: "Best practices".

**Onboarding:**

* **Level:** Beginner, Intermediate
* **First minimal step:** To start your journey, drag and drop an event activity.
* **Success check:** After you define a Label, it adds a suffix to the name that appears under your activity in the canvas.
* **Next:** To use the built-in channel actions available from the Action activity, in the Actions category of the palette: [Built-in channel actions](/help/using/building-journeys/journey-action.md); Before testing or publishing the journey, select Validate in the journey header and resolve any errors in the Alerts panel: [Learn about journey validation](/help/using/building-journeys/publish-journey.md)

+++

<!-- ai-section-version: 1 | source-hash: a17c88db -->
