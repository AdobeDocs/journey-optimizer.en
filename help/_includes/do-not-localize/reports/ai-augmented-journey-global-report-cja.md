---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to use the Journey report in Customer Journey Analytics to analyze journey KPIs, statistics, exclusions, action and event performance, and the journey canvas.

**Intents:**

* Open the Journey report directly from your journey with the View report button.
* Review the Journey KPIs (Journey engagement, Journey enters, Journey exits) and the Journey Statistics table, which also includes metrics such as Journey exclusion, Journey failures and Unique Journey enters.
* Identify the factors that resulted in profiles being excluded from journey processing in the Journey exclusion table, and investigate business-rule exclusions at the Data Lake level with queries to identify whether profiles were excluded because a cap was reached or because of lower priority.
* Customize the Journey Canvas widget: add or remove activity types, such as messages or conditions, from the Node type drop-down menu; adjust the Percentage value to determine the flow distribution among different journey paths; customize the Arrow settings to include labels, conditions, or a clean display; enable the Show fallout option to visualize profiles that exited your journey directly on the canvas.
* Analyze the number of profiles that meet the criteria to be considered target profiles for your actions in the Performance Over time graph of the Action performance section, and the number of profiles that qualify as target profiles for your events in the Performance over time graph of the Events performance section.
* If you set up Targeting rules for your content, review in the Targeting overview table how the targeted profiles for each rule interacted with your content.

**Glossary:**

* Journey report *(product-specific)*: An all-encompassing dashboard that delivers an analysis of essential metrics associated with your journey, such as the count of entered profiles and instances of failed individual journeys.
* Journey engagement *(product-specific)*: In the Journey KPIs and the Journey Statistics table, the total number of unique individuals who received messages sent through the journey, representing distinct profiles that reached a designated action point in the journey.
* Journey enters *(product-specific)*: In the Journey KPIs and the Journey Statistics table, the total number of individuals who reached the entry event of the journey.
* Journey exits *(product-specific)*: In the Journey KPIs and the Journey Statistics table, the total number of individuals who exited the journey.
* Journey exclusion *(product-specific)*: In the Journey Statistics table, the total number of profiles excluded from journey processing, including exclusions caused by business rules, audience-realization mismatches during journey entry, and exit-criteria realization mismatches. The Journey exclusion metric is not limited to profiles excluded from journey entry: it also includes profiles excluded when an exit criterion uses an audience-realization condition that does not match the profile's realization event, such as an `enter` event when the journey is configured for `exit`.
* Journey failures *(product-specific)*: In the Journey Statistics table (Journey failures) and the Action overview table (Journey failure), the total number of individual journeys that were not successfully executed.
* Unique Journey enters *(product-specific)*: In the Journey Statistics table, the total number of individuals who reached the entry event of the journey, without taking into account multiple interactions of one profile.
* Unique Journey exits *(product-specific)*: In the Journey Statistics table, the total number of individuals who exited the journey, without taking into account multiple interactions of one profile.
* Unique Journey failures *(product-specific)*: In the Journey Statistics table, the total number of individual journeys that were not successfully executed, without taking into account multiple interactions of one profile.
* Action errors widget: Details the different errors that occurred for your journey's actions.
* Journey Canvas widget: Lets you visually trace the trajectory of your targeted profiles as they navigate through your journey.
* Node enters *(product-specific)*: In the Action overview table, the total number of individuals who have entered a specific node within the journey.
* Click through rate: In the Action overview table, the percentage of users who interacted with the action.
* Clicks: In the Action overview table, the number of times a content was clicked on in your actions.
* Estimated Clicks: In the Action overview table, the number of times a content was clicked on in your message, excluding identified bot and non-human interaction (NHI) traffic.
* Estimated CTR: In the Action overview table, calculated as estimated clicks relative to the total number of delivered messages.
* Delivered: In the Action overview table, the number of actions successfully sent, in relation to the total number of sent actions.
* Event overview table: Shows how many profiles meet your event criteria over time.
* People: In the Event overview table and the Targeting overview table, the number of user profiles who qualify as target profiles for your events.
* Unique Clicks: In the Targeting overview table, the number of profiles who clicked on a content in an email.
* Unique click rate: In the Targeting overview table, the percentage of targeted profiles who clicked at least once.

**Guardrails:**

* In the Journey Canvas widget, a segment created on a node still encompasses nodes from earlier stages of the journey, even if those nodes have been excluded through the Node type filter.
* In the Journey Canvas widget, you cannot create segments formed from an arrow if nodes in earlier stages of the journey have been excluded via the Node type filter. In this case, the right-click functionality is disabled on those arrows.

**Terminology:**

* Canonical name: Key Performance Indicators — Acronym: KPIs
* Canonical name: Journey Key Performance Indicators — variants: Journey KPIs
* Canonical name: Clickthrough rate — Acronym: CTR — variants: Click-through rate, Click through rate
* Canonical name: non-human interaction — Acronym: NHI
* Canonical name: Customer Journey Analytics — Acronym: CJA
* Canonical name: Adobe Journey Optimizer — Acronym: AJO

**FAQ:**

* **How can I access the Journey report?** You can access the Journey report directly from your journey with the View report button.
* **Is the Journey exclusion metric limited to profiles excluded from journey entry?** No. It also includes profiles excluded when an exit criterion uses an audience-realization condition that does not match the profile's realization event, such as an `enter` event when the journey is configured for `exit`.
* **How can I identify whether profiles were excluded because a cap was reached or because of lower priority?** Use the queries available in Examples of queries to investigate business-rule exclusions at the Data Lake level.
* **Can I create a segment from an arrow in the Journey Canvas widget when nodes in earlier stages of the journey have been excluded via the Node type filter?** No. In this case, the right-click functionality is disabled on those arrows.
* **What does the Estimated Clicks metric exclude?** Estimated Clicks excludes identified bot and non-human interaction (NHI) traffic.
* **How can I visualize profiles that exited my journey in the Journey Canvas widget?** Enable the Show fallout option to visualize profiles that exited your journey directly on the canvas.

**Related pages:**

* To investigate business-rule exclusions at the Data Lake level: [Examples of queries](/help/using/reports/query-examples.md)
* To learn more about Targeting rules: [Learn more on Targeting rules](/help/using/content-management/optimization-targeting.md)
* To analyze where profiles drop off in a journey, and get recommendations to improve its performance, with the Journey Analyze skill: [Coworker for journeys](/help/using/building-journeys/journeys-coworker-skills.md)

**Personas:**

* **marketer:** Can access the Journey report directly from the journey with the View report button. Can review the Journey KPIs, which deliver an analysis of essential metrics associated with the journey. Can review the Journey Statistics table, which offers a detailed summary of crucial data about the journeys. Can review the different factors, presented in the Journey exclusion table, that resulted in profiles being excluded from journey processing. Can use queries at the Data Lake level to identify whether profiles were excluded because a cap was reached or because of lower priority. Can review the different errors which occurred for the journey's actions, detailed in the Action errors widget. Can visually trace the trajectory of targeted profiles as they navigate through the journey in the Journey Canvas widget. Can customize the Journey Canvas widget with the Node type drop-down menu, the Percentage value, the Arrow settings and the Show fallout option. Can identify and analyze the number of profiles that meet the criteria to be considered target profiles for actions in the Performance Over time graph. Can review the Action overview table, which offers an analysis of key metrics related to the actions in the journey. Can identify and analyze the number of profiles that qualify as target profiles for events in the Performance over time graph. Can see in the Event overview table how many profiles meet the event criteria over time. Can see in the Targeting overview table how targeted profiles for each rule interacted with the content, if Targeting rules are set up for it. Where: "Journey report".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Open the Journey report directly from the journey with the View report button.

+++

<!-- ai-section-version: 1 | source-hash: 3abd2a90 -->
