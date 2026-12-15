---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The page gives the key steps to build your first journey in Adobe Journey Optimizer (create, design, test, and publish), from defining the entry audience or event to adding actions and publishing it live.

**Intents:**

* Choose how a journey is triggered (audience-based entry or event-based entry) and the starting activity that fits the use case: Read Audience, Audience Qualification, Unitary event or Business event.
* Create a journey from Journeys in the JOURNEY MANAGEMENT menu section, using the Create Journey button, and define its name and properties in the journey's configuration pane.
* Design the journey: add an entry point, add message actions and add orchestration activities such as a Condition activity or a Wait activity.
* Validate the journey, then test it in Test mode or execute it in Dry run.
* Publish the journey and monitor its performance with the dedicated reporting tools.

**Glossary:**

* **Omnichannel orchestration canvas** *(product-specific)*: included in Adobe Journey Optimizer, it allows marketers to harmonize marketing outreach with one-to-one customer engagement; you drag and drop activities from the palette into the canvas to build your journey.
* **Journey designer** *(product-specific)*: lets you build multi-step journeys using a drag-and-drop interface; activities in the left palette are organized into three categories: Events, Orchestration, and Actions.
* **Audience-based entry**: one of the two entry points most journeys start from; the journey runs for a defined set of profiles at a scheduled time.
* **Event-based entry**: one of the two entry points most journeys start from; the journey is triggered in real time when an individual performs an action, such as a purchase or a sign-up.
* **Entry point**: defines how profiles enter the journey: individually in real time (event-based) or all at once from a defined audience (audience-based); in the journey designer, you add it by dragging an event or a Read Audience activity from the palette onto the canvas.
* **Read Audience** *(product-specific)*: entry point to use when you want to send a scheduled or recurring message to a defined set of profiles (newsletters, promotions, onboarding series); all profiles from a batch audience enter, at once or on a schedule.
* **Audience Qualification** *(product-specific)*: entry point to use when you need to react in real time when a profile enters or exits an audience (loyalty tier upgrade, churn risk flag); profiles enter one profile at a time, as soon as they qualify in a streaming audience.
* **Unitary event** *(product-specific)*: entry point to use when a profile action triggers an immediate response (cart abandonment, form submission, app login); profiles enter one profile at a time, in real time.
* **Business event** *(product-specific)*: entry point to use when a non-profile event affects multiple people at once (flight cancellation, stock replenishment, breaking news alert); all profiles associated with the event enter, via an automatic Read Audience step.
* **Message actions**: an Action activity dragged from the Actions section of the palette onto the canvas, with a channel selected, sends messages to profiles flowing through the journey; message actions are available across channels: email, push, mobile message, in-app, web, code-based experience, content card, and more.
* **Condition activity** *(product-specific)*: an orchestration activity that branches the journey into multiple paths based on profile attributes or behavior.
* **Wait activity** *(product-specific)*: an orchestration activity that introduces a time delay between steps.
* **Test mode** *(product-specific)*: offered by Journey Optimizer as a way to view test profiles as they move along the journey, detecting potential errors before activation; running quick tests ensures that journeys operate correctly so that you can publish them with confidence.
* **Dry run** *(product-specific)*: a special journey publication mode in Adobe Journey Optimizer that allows journey practitioners to test a journey using real production data without contacting real customers or updating profile information; it helps journey practitioners gain confidence in their journey design and audience targeting before publishing it live.

**Prerequisites and permissions:**

* For an audience-based entry, create an audience in Adobe Experience Platform before building your journey.
* For an event-based entry, configure an event first, to define the trigger and the data it carries.
* Data source (optional, but may be required depending on your use case): to enrich journey conditions or personalization with data from an external system, set up a data source.
* Custom action (optional, but may be required depending on your use case): if you deliver messages through a third-party system rather than the built-in channels, configure a custom action.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Synonyms: "Dry run" = "Journey Dry run"

**FAQ:**

* **Which journey type should I choose if I am new to Journey Optimizer?** Start with an audience-based journey using a Read Audience activity: it requires no prior event configuration and is the easiest way to get familiar with the canvas.
* **What should I do before testing a journey?** Select Validate in the journey header, resolve any errors in the Alerts panel and validate again before testing.
* **How can I test a journey before publishing it?** Use Test mode to view test profiles as they move along the journey, or execute the journey in Dry run to test it using real production data without contacting real customers or updating profile information.
* **What does publishing a journey do?** You must publish a journey to activate it and make it available for new profiles to enter it.
* **What should be done before publishing a journey?** Complete testing and make sure the journey has a current, passed validation; if you edit the journey after validation, select Validate again and resolve any errors before continuing.
* **How can I monitor a published journey?** Once published, you can monitor your journey using the dedicated reporting tools to measure your journey's effectiveness.

**Examples:**

* Welcome series (a typical journey scenario): automatically onboard new users with a sequence of messages after sign-up, guiding them through your product or service.
* Cart abandonment (a typical journey scenario): re-engage customers who left without completing a purchase by sending a timely reminder with personalized content.
* Re-engagement (a typical journey scenario): win back inactive users with targeted offers or updates based on their last known behavior.

**Best practices:**

* If you are new to Journey Optimizer, audience-based entry is the recommended starting point: start with an audience-based journey using a Read Audience activity, which requires no prior event configuration and is the easiest way to get familiar with the canvas.
* For real-time, event-triggered experiences (for example, reacting to a purchase or a form submission), use an event-based entry.
* For journeys with multiple phases or many touchpoints, consider breaking the end-to-end flow into smaller sub-journeys connected with the Jump activity; this reduces complexity and makes each sub-journey easier to test independently.

**Related pages:**

* For details on the journey user interface: [Browse and filter your journeys](/help/using/building-journeys/journey-ui.md)
* To see the channels supported by message actions: [See supported channels](/help/using/building-journeys/journey-action.md)
* To create an audience in Adobe Experience Platform for an audience-based entry: [Create an audience](/help/using/audience/about-audiences.md)
* To configure an event for an event-based entry: [Configure an event](/help/using/event/about-events.md)
* When unsure which entry point to use: [Journey type selection matrix](/help/using/building-journeys/journey-types-selection.md)
* For the Read Audience entry point: [Read Audience](/help/using/building-journeys/read-audience.md)
* For the Audience Qualification entry point: [Audience Qualification](/help/using/building-journeys/audience-qualification-events.md)
* For the Business event entry point: [Business event](/help/using/event/about-creating-business.md)
* To set up a data source: [data source](/help/using/datasource/about-data-sources.md)
* To configure a custom action: [custom action](/help/using/action/action.md)
* For data engineers responsible for the technical setup (events, data sources, and actions): [Configure journeys – Data Sources, Events, and Actions](/help/using/configuration/about-data-sources-events-actions.md)
* For journey guardrails and limitations: [Journey Optimizer guardrails and limitations](/help/using/start/guardrails.md)
* To set the journey's properties: [Define your journey's properties](/help/using/building-journeys/journey-properties.md)
* To understand all journey types and how profiles enter, re-enter, and flow through journeys: [Journey types and profile entry](/help/using/building-journeys/entry-management.md)
* For a full overview of the canvas and its controls: [Journey designer overview](/help/using/building-journeys/using-the-journey-designer.md)
* To break a journey into smaller sub-journeys connected with the Jump activity: [Design strategy: bite-sized sub-journeys](/help/using/building-journeys/jump.md)
* For journey validation: [Learn about journey validation](/help/using/building-journeys/publish-journey.md)
* To test a journey using test mode before publishing to production: [Testing journeys](/help/using/building-journeys/testing-the-journey.md)
* To publish a journey in Dry run mode: [Journey Dry run](/help/using/building-journeys/journey-dry-run.md)
* For more about journey reports: [Live report](/help/using/reports/live-report.md)
* For the Re-engagement scenario: [Learn through use cases](/help/using/building-journeys/jo-use-cases.md)
* To discover all available activities, including events, actions, and orchestration components: [Journey activities](/help/using/building-journeys/about-journey-activities.md)
* To track and analyze journey performance: [Journey reporting](/help/using/building-journeys/report-journey.md)
* For solutions to common journey issues: [Troubleshooting journeys](/help/using/building-journeys/troubleshooting.md)

**Personas:**

* **marketer:** Can create a journey by selecting Journeys in the JOURNEY MANAGEMENT menu section, then the Create Journey button. Can define the name of the journey and set its properties in the journey's configuration pane. Can add an entry point by dragging an event or a Read Audience activity from the palette onto the canvas. Can send messages to profiles flowing through the journey with an Action activity from the Actions section of the palette, with a channel selected. Can use a Condition activity to branch the journey into multiple paths based on profile attributes or behavior. Can use a Wait activity to introduce a time delay between steps. Can select Validate in the journey header, resolve any errors in the Alerts panel and validate again before testing. Can view test profiles as they move along the journey in Test mode. Can execute the journey in Dry run to test it using real production data without contacting real customers or updating profile information. Can publish the journey and monitor it with the dedicated reporting tools to measure its effectiveness. The page states that a journey must be published to activate it and make it available for new profiles to enter it. Where: "Design the journey".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** In the JOURNEY MANAGEMENT menu section, select Journeys, then select the Create Journey button to create a new journey.
* **Success check:** Once published, the journey is activated and available for new profiles to enter, and you can monitor it with the dedicated reporting tools.
* **Previous:** For an audience-based entry, create an audience in Adobe Experience Platform before building your journey: [Create an audience](/help/using/audience/about-audiences.md); For an event-based entry, configure an event first to define the trigger and the data it carries: [Configure an event](/help/using/event/about-events.md)
* **Next:** To learn how to test your journeys using test mode before publishing to production: [Testing journeys](/help/using/building-journeys/testing-the-journey.md); To understand the journey publication process and how to manage live journeys: [Publishing journeys](/help/using/building-journeys/publish-journey.md)

+++

<!-- ai-section-version: 1 | source-hash: 051e6ab7 -->
