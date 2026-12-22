---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page introduces journeys in Adobe Journey Optimizer: how they compare with campaigns, the four journey types, the journey designer, the journey creation workflow, real-world use cases, journey capabilities, and where to get help.

**Intents:**

* Decide when to use Journeys, Action and API-triggered campaigns, or Orchestrated campaigns.
* Choose a journey type among Unitary, Read Audience, Audience Qualification, and Business event journeys, each designed for different entry mechanisms and business scenarios.
* Build a journey in the journey designer: define entry points (through an event, audience segment, or audience qualification), send messages (email, push, SMS/RCS/MMS, in-app, web, and more, all designed in Journey Optimizer), add logic and conditions, use contextual data, connect external systems with custom actions, and add orchestration activities.
* Follow the journey creation workflow: Plan, Design, Validate and test, Publish, Monitor, and Optimize.
* Validate a journey (select **Validate** in the journey header, resolve any errors in the Alerts panel and validate again), then, after validation passes, test it with Journey Simulation, test mode, or dry run.
* Monitor a journey (view journey reports and analytics; monitor entry, completion, and error rates; set up alerts for critical issues) and optimize it (analyze engagement metrics and conversion rates, test send-time optimization, create new journey versions with improvements, use AI-powered recommendations).

**Glossary:**

* **Journeys** *(product-specific)*: Automated, multistep customer experiences that orchestrate personalized interactions across channels in response to customer behavior, business events, or scheduled campaigns, with 1:1 real-time orchestration where each profile travels through steps at their own pace.
* **Action and API-triggered campaigns** *(product-specific)*: Simple message delivery to audiences, executing simultaneously to all profiles either on schedule or via API trigger.
* **Orchestrated campaigns** *(product-specific)*: Multi-step batch workflows with complex segmentation using relational data (profiles + products/stores/bookings), where all profiles are processed together with exact pre-send counts.
* **Unitary journeys** *(product-specific)*: A journey type for real-time, event-triggered experiences (for example cart abandonment recovery, welcome emails).
* **Read Audience journeys** *(product-specific)*: A journey type for scheduled batch communications to audience segments (for example newsletters, promotional campaigns).
* **Audience Qualification journeys** *(product-specific)*: A journey type for real-time responses to audience membership changes (for example VIP upgrades, re-engagement).
* **Business event journeys** *(product-specific)*: A journey type for business conditions affecting multiple customers (for example inventory alerts, flash sales).
* **Journey designer** *(product-specific)*: The visual canvas for creating customer experiences, with a drag-and-drop interface to orchestrate every step of a journey without writing code.
* **Custom actions** *(product-specific)*: Actions you create to integrate third-party systems for sending messages or triggering workflows.
* **Journey Simulation** *(product-specific)*: Used to test a journey for fast iteration with temporary simulated users, with no test profiles needed.
* **test mode** *(product-specific)*: Used to walk real (but designated test) profiles through the journey step by step.
* **dry run** *(product-specific)*: Used to execute the journey against real production data without sending communications or updating profiles.
* **Journey alerts** *(product-specific)*: Alerts you set up to receive real-time notifications when journeys encounter errors or unusual patterns.
* **AI Recommendations cards** *(product-specific)*: Cards on the home page that the Journey Anomaly Detected and Custom action error rate exceeded alerts can also trigger. Select a card to open Coworker and review the analysis and recommended next steps already prepared (Limited Availability).

**Guardrails:**

* A live journey can be stopped but cannot be edited: to make changes, create a new version of the journey.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Action and API-triggered campaigns — variants: Campaigns (Action & API-triggered)

**FAQ:**

* **What is the difference between a journey and a campaign?** Journeys maintain individual customer state for real-time actions; Action and API-triggered campaigns deliver simple messages in batch; Orchestrated campaigns provide a batch workflow canvas with multi-entity segmentation capabilities.
* **Which journey type should I use?** Use the decision guide or the comparison table in "Journey types: choose the right one" to choose between Unitary, Read Audience, Audience Qualification, and Business Event journeys based on your trigger mechanism and use case.
* **Can I edit a live journey?** No. A live journey cannot be edited. To make changes, create a new version of the journey.
* **What should I do before publishing if I changed the journey after validation?** Make sure validation is current and passed: select **Validate** again and resolve any errors before continuing.
* **Can I test a journey without test profiles?** Yes. Journey Simulation is for fast iteration with temporary simulated users, with no test profiles needed.

**Examples:**

* Use case Welcome new subscribers: when a customer subscribes to your service, trigger a welcome journey that encourages them to complete onboarding steps.
* Use case Send-time optimization: use AI to deliver emails when each customer is most likely to engage, maximizing open and click rates.
* Use case Ramp up deliveries: gradually increase message volume to warm up your sending reputation and avoid deliverability issues.
* Use case Target by weekday: send different content based on the day of the week customers enter your journey, for better relevance.
* Use case Multi-channel campaigns: orchestrate seamless experiences across email, push, mobile message, and web channels in a single journey.

**Related pages:**

* For a step-by-step guide for beginners: [Create your first journey](/help/using/building-journeys/journey-gs.md)
* To choose a journey type: [Journey types: choose the right one](/help/using/building-journeys/journey-types-selection.md)
* To use the journey designer: [Learn to use the journey designer](/help/using/building-journeys/using-the-journey-designer.md)
* To define how customers enter a journey: [Learn about entry management](/help/using/building-journeys/entry-management.md)
* To send messages in a journey: [Send messages in journeys](/help/using/building-journeys/journey-action.md)
* To branch a journey based on profile attributes, audience membership, or real-time events: [Use conditions](/help/using/building-journeys/conditions.md)
* To use contextual data from events, Adobe Experience Platform, or third-party API services: [Work with data sources](/help/using/datasource/about-data-sources.md)
* To integrate third-party systems with custom actions: [Configure custom actions](/help/using/action/about-custom-action-configuration.md)
* To explore all journey activities: [Explore all activities](/help/using/building-journeys/about-journey-activities.md)
* For end-to-end use cases: [explore end-to-end use cases](/help/using/building-journeys/jo-use-cases.md)
* To validate a journey: [Learn about journey validation](/help/using/building-journeys/publish-journey.md)
* To choose a validation method: [Choose a validation method](/help/using/building-journeys/choose-validation-method.md)
* To test a journey before going live: [Test your journey](/help/using/building-journeys/testing-the-journey.md)
* For dry run: [Learn about dry run](/help/using/building-journeys/journey-dry-run.md)
* To monitor journey performance: [Monitor and report](/help/using/building-journeys/report-journey.md)
* To set up journey alerts: [Set up alerts](/help/using/reports/alerts.md)
* To optimize journeys: [Optimize your journeys](/help/using/building-journeys/optimize.md)
* For send-time optimization: [Send-time optimization](/help/using/building-journeys/send-time-optimization.md)
* For the Welcome new subscribers use case: [Send a message to subscribers](/help/using/building-journeys/message-to-subscribers-uc.md)
* For the Ramp up deliveries use case: [Ramp up your deliveries](/help/using/building-journeys/ramp-up-deliveries-uc.md)
* For the Target by weekday use case: [Send emails only on weekdays](/help/using/building-journeys/weekday-email-uc.md)
* For the Multi-channel campaigns use case: [Journeys use cases](/help/using/building-journeys/journeys-uc.md)
* For time zone management: [Manage time zones](/help/using/building-journeys/timezone-management.md)
* To duplicate journeys across sandboxes: [Copy journeys](/help/using/configuration/copy-objects-to-sandbox.md)
* To categorize and filter journeys with tags: [Organize with tags](/help/using/building-journeys/tags.md)
* To limit message throughput: [Control throughput](/help/using/building-journeys/limit-throughput.md)
* For Orchestrated campaigns: [Learn about Orchestrated campaigns](/help/using/orchestrated/gs-orchestrated-campaigns.md)
* For more journey questions: [Journey FAQ](/help/using/building-journeys/journey-faq.md)
* To understand error messages: [Error codes reference](/help/using/building-journeys/error-codes-reference.md)
* For technical boundaries and best practices: [Guardrails & limitations](/help/using/start/guardrails.md)
* For AI Recommendations cards on the home page: [AI Recommendations](/help/using/start/user-interface.md)
* To debug journey execution problems: [Troubleshooting execution issues](/help/using/building-journeys/troubleshooting-execution.md)
* To fix entry and qualification issues: [Troubleshooting inbound activities](/help/using/building-journeys/troubleshooting-inbound.md)

**Personas:**

* **marketer:** Can choose among four journey types: Unitary, Read Audience, Audience Qualification, and Business event journeys. Can build a journey in the journey designer, a drag-and-drop canvas, and define entry points through an event, audience segment, or audience qualification. Can send messages through email, push, SMS/RCS/MMS, in-app, web, and more, all designed in Journey Optimizer. Can branch a journey based on profile attributes, audience membership, or real-time events. Can add orchestration activities, using wait times, jumps, profile updates, and audience management to create sophisticated flows. Can use contextual data from events, Adobe Experience Platform, or third-party API services, and create custom actions to integrate third-party systems. Can select Validate in the journey header, resolve any errors in the Alerts panel, and validate again before continuing. Can test a journey after validation passes with Journey Simulation, test mode, or dry run. Can publish a journey to activate it for real customers after making sure validation is current and passed. Can view journey reports and analytics, monitor entry, completion, and error rates, and set up alerts for critical issues. Can test send-time optimization, create new journey versions with improvements, and use AI-powered recommendations. Can select an AI Recommendations card, which the Journey Anomaly Detected and Custom action error rate exceeded alerts can trigger, to open Coworker (Limited Availability). The page states that dry run executes the journey against real production data without sending communications or updating profiles. Where: "Your journey creation workflow".

**Onboarding:**

* **Level:** Beginner, Intermediate
* **First minimal step:** Before opening the designer, clarify the goal, the audience, the journey type that fits, and the channels to use.
* **Success check:** Validation passes after any errors in the Alerts panel are resolved and the journey is validated again.
* **Next:** When ready to start building, for a step-by-step guide for beginners: [Create your first journey](/help/using/building-journeys/journey-gs.md); To choose a journey type with a detailed comparison, decision guide, and feature compatibility matrix: Journey types: [choose the right one](/help/using/building-journeys/journey-types-selection.md)

+++

<!-- ai-section-version: 1 | source-hash: 21ea515d -->
