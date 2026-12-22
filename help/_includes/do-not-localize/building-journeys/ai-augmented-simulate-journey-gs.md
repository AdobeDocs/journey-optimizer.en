---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Journey Simulation lets you test a journey with simulated users; this page covers the required permissions, how the simulation experience varies by journey type, how to switch a journey to Simulation, and the limitations and quantitative guardrails of Simulation.

**Intents:**

* Tell apart the three ways to test and validate a journey: Journey Simulation, Journey Test mode, and Journey Dry run.
* Assign the permissions to use Simulation, to manage simulated users, and to use AI in simulation.
* Understand how the Simulation panel differs for a batch journey with a Read audience, a batch journey with a read audience and unitary events, and a unitary journey.
* Validate a journey and switch it to Simulation.
* Check the node-level restrictions, Decisioning behavior, functional limitations, and quantitative guardrails of Simulation.

**Glossary:**

* **Journey Simulation** *(product-specific)*: a way to test and validate a journey that uses the Simulation journey feature and simulated users without pre-created profiles in Adobe Experience Platform, supporting both AI-powered and manually created users.
* **Simulated users** *(product-specific)*: temporary, profile-like entities that you add for testing instead of persistent test profiles in Adobe Experience Platform.
* **Journey Test mode** *(product-specific)*: a way to test and validate a journey that uses persistent profiles flagged as test profiles in Adobe Experience Platform, reusable across sessions; choose it when you need consistent, predefined data.
* **Journey Dry run** *(product-specific)*: a way to test and validate a journey that runs it against real production audience and segmentation data without contacting real customers or updating profile information; Action activities are bypassed, such as an Action activity with the email or mobile message channel selected, and custom actions.
* **Simulation panel** *(product-specific)*: shows only the steps your journey needs, which depend on how profiles enter the journey.
* **Batch journey with a Read audience**: a journey triggered by a Read audience whose canvas has no unitary event activities; during simulation, the audience population is not triggered and only simulated users enter the journey.
* **Batch journey with a read audience and unitary events**: a segment-trigger journey that includes one or more unitary events along the path; in simulation, you first trigger simulated users to enter the simulation and then trigger events for the users that wait at an event node.
* **Unitary journey**: a journey that starts with a unitary event, not a read audience; a simulated user does not enter the journey until that start event is fired for them.
* **Test users section**: where the simulated users selected for the simulation appear; in a unitary journey, it does not include an action to trigger a simulated user into the journey.
* **Test events section**: where configured events are visible; in a unitary journey, you trigger entry from it, and in a batch journey with a read audience and unitary events, it is not visible until a simulated user enters the journey.

**Guardrails:**

* In this release, Simulation may not support every activity, channel, or integration that Test mode or a live journey supports, and behavior may change as the capability matures.
* Node-level restrictions in Simulation:
  * Business Events: you cannot run journeys that start with a business event in Simulation.
  * Inbound channels: you cannot run journeys that include an inbound channel node in Simulation.
  * Dataset Lookup: Simulation does not support customer dataset lookups by key; remove or change the Dataset Lookup activity before you run a simulation.
  * External audience attribute enrichment: journeys that use personalized attributes from external audience sources do not start in Simulation when this validation applies.
  * Targeting rule method of the Optimize activity in Simulation: AI evaluates the configured rule against the simulated user's profile attributes to select the branch.
  * Experiment method (Path Experimentation) of the Optimize activity in Simulation: routing is handled by Decisioning, for any split, even a 50/50 split or a 10% holdout. Assignment is random and non-deterministic per simulated user, so a small batch, for example 5 users, even AI-generated ones in Quick simulation, is not guaranteed to cover every treatment.
  * Percentage split method of the Optimize activity in Simulation: AI creates one simulated user per branch, not according to branch percentages. At runtime, live evaluation picks the branch, and it may differ from the generated path. You cannot mock a branch choice. To steer users, rely on branch order on the canvas. The top branch is always chosen.
  * Time condition method of the Optimize activity in Simulation: conditions apply at runtime as in a live journey, and you cannot mock execution time. Set the condition to match the current time when you test.
  * Date condition method of the Optimize activity in Simulation: conditions apply at runtime as in a live journey, and you cannot mock execution date. Set the condition to the current date when you test.
  * Profile cap method of the Optimize activity in Simulation: caps are not enforced during simulation. AI creates one simulated user per branch. You cannot mock a branch choice. To steer users, rely on branch order on the canvas. The top branch is always chosen.
  * Timeout and error branches in Simulation: AI does not generate users for activity timeout or error branches; users only enter those paths if a real timeout or error happens during simulation.
  * Timeout branch of event activities in Simulation: simulated users are created, but in Manual simulation AI does not decide who enters an event timeout branch; control the path by sending or not sending the event. Quick simulation can send or withhold events automatically to cover timeout branches.
  * Reaction events in Simulation: reaction events run in simulation, but the action must happen in real life; you cannot mock reactions in the simulation UI.
  * External data sources in Simulation: calls run during simulation the same way as in a live journey; downstream activities can use the response, but you cannot mock it. When a response value feeds an Optimize activity, AI cannot invent that output; it only generates inputs for the call.
  * Custom actions in Simulation: behavior matches external data sources; outbound calls run for real, AI fills in inputs, and outputs come from the live response.
* Decisioning behavior in Simulation (supported Decisioning elements):
  * Offer eligibility is supported in Simulation, including eligibility based on profile attributes.
  * Eligibility rule is supported in Simulation; the rule can contain profile attributes.
  * Eligibility audience is supported in Simulation when the audience is added to the simulated user's profile.
  * Ranking by offer priority is supported in Simulation; profile attributes are not involved.
  * Ranking by formula is supported in Simulation; the formula can use profile attributes.
  * Ranking by AI Model - Auto is supported in Simulation; ranking is based only on the offer and the configured dataset, profile attributes are not involved, and it requires the necessary data to be present in the configured dataset.
  * Ranking by AI Model - Personalization is supported in Simulation; the audience is considered for ranking, not for eligibility, and because ranking is AI-driven, returned offers may vary between simulation runs.
* Functional limitations of Simulation:
  * Exit criteria are not applied when you run Simulation.
  * Custom actions perform a real outbound call by default; mocking the response so no external call runs is not supported in Simulation.
  * Consent cannot be mocked at the simulated-user level, and consent policies are not evaluated during simulation.
  * Journey capping and arbitration are neither evaluated nor enforced during simulation.
  * Frequency capping (by channel or communication type) is neither evaluated nor enforced during simulation.
  * Opt-out management, suppression, and allow lists are neither evaluated nor applied during simulation.
  * Dynamic subdomain and dynamic attributes in channel configurations are not supported in Simulation.
  * Send Time Optimization (STO) is neither evaluated nor applied during simulation.
  * Sandbox tooling (copy simulated users across sandboxes) is not supported in Simulation.
  * Wave sending in journeys is not supported in Simulation.
  * Quiet hours are neither evaluated nor applied during simulation.
  * Privacy service: simulated users are not GDPR-compliant persistent profiles; do not include real customer data in simulated users.
  * Profile persistence: sending a simulated user into a journey triggers a real message send through the standard delivery pipeline. If an impacted dataset, for example feedback events or tracking events, is profile-enabled, this can result in a persistent profile being created in Adobe Experience Platform for that simulated user, even though the run is flagged as a simulation.
* Quantitative guardrails of Simulation: numeric caps are enforced in the journey interface and at runtime. Limits may change in a later release; if you run near a ceiling, verify behavior in your sandbox.
  * Simulated users that can be selected and triggered in one batch (batch journeys, event-triggered flows, and audience-qualification flows): maximum 20 (hard limit), counted for each Send all or Trigger selected events, not a cumulative cap for the whole journey.
  * Simulated users per generation request: maximum 50 (hard limit) that AI generates in one request through Quick simulation or Generate with AI in Manual simulation. If the journey has more than 50 paths, AI randomly selects paths to produce those 50 simulated users.
  * Unique simulated users tested in a single simulation run: maximum 100 (hard limit). Reaching 100 unique users in one run blocks Select simulated users for new simulated users. With a supplemental ID on a Read audience journey, this limit tracks total journey runs rather than unique users. Stopping and restarting, or resetting, the simulation clears the count.
  * Journeys that can run in Simulation at the same time in one sandbox: maximum 20 (hard limit), shared by every Simulation journey in that sandbox at once.
  * Active simulated users in one sandbox: maximum 2,000 (hard limit) that can exist in the sandbox at one time; Adobe may adjust this limit based on customer feedback.
  * Event Pre-fill (Browser Only): you can pre-fill event payload fields only in the browser-based simulation UI. Pre-filled values stay in that browser and are not synced to other browsers, devices, or sessions, so you may see different pre-fill data in each place you test.
  * AI-generated simulated users are automatically deleted 10 days after creation.
  * Global simulated users are automatically deleted 12 months after creation.

**Prerequisites and permissions:**

* To use Simulation: at least one permission from the Journeys capability: Simulate journeys, Publish journeys, or Approve and Publish journeys. These permissions also let you create and manage simulated users; Simulated Users permissions are not required.
* To manage simulated users without Simulation: Manage Simulated Users or View Simulated Users from the Simulated Users capability.
* For AI in simulation (Quick simulation, AI-generated users, and Generate event values): Generate Content from the AI Assistant capability.

**Terminology:**

* "Journey Simulation" = "Simulation"
* "Journey Test mode" = "Test mode"
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Adobe Journey Optimizer — Acronym: AJO
* Canonical name: Send Time Optimization — Acronym: STO

**FAQ:**

* **How do Journey Simulation, Journey Test mode, and Journey Dry run differ?** Journey Simulation uses simulated users without pre-created profiles in Adobe Experience Platform; Journey Test mode uses persistent profiles flagged as test profiles, reusable across sessions; Journey Dry run runs the journey against real production audience and segmentation data without contacting real customers or updating profile information.
* **Are Simulated Users permissions required to create simulated users for Simulation?** No. The Journeys capability permissions that let you use Simulation (Simulate journeys, Publish journeys, or Approve and Publish journeys) also let you create and manage simulated users.
* **Does the audience population enter a batch journey with a Read audience during simulation?** No. During simulation, the audience population is not triggered; only simulated users enter the journey.
* **How does a simulated user enter a unitary journey during simulation?** A simulated user does not enter the journey until the start event is fired for them. The Test users section does not include an action to trigger a simulated user into the journey; you trigger entry from Test events.
* **Can I mock responses, reactions, or branch choices in Simulation?** No. You cannot mock the response of external data sources or custom actions, reactions in the simulation UI, a branch choice for the Percentage split or Profile cap methods, the execution time of a Time condition, the execution date of a Date condition, or consent at the simulated-user level.
* **Can a simulation create a persistent profile in Adobe Experience Platform?** It can. Sending a simulated user into a journey triggers a real message send through the standard delivery pipeline; if an impacted dataset, for example feedback events or tracking events, is profile-enabled, a persistent profile can be created for that simulated user, even though the run is flagged as a simulation.

**Examples:**

* Time condition in Simulation: a window from 8:00 to 20:00 only lets users through while simulation runs inside that window.
* Date condition in Simulation: a date of June 8, 2026 only lets users through when simulation runs on that date.
* Timeout branch of event activities in Simulation: to test a timeout branch, wait out the configured timeout and do not send the event.
* Reaction events in Simulation: an email open reaction requires opening the proof message.
* External data sources in Simulation: if a call takes a profile city and returns weather, the Agent sets a city on the simulated user and the live call returns the weather.
* Unique simulated users in a single simulation run: if you are at 90, you can add at most 10 more before Select simulated users is blocked.
* Supplemental ID on a Read audience journey: re-running the same five simulated users 20 times reaches the limit of unique simulated users tested in a single simulation run.

**Related pages:**

* For step-by-step simulation tasks: [Simulate your journey](/help/using/building-journeys/simulate-journey.md)
* To test with persistent profiles flagged as test profiles: [Journey Test mode](/help/using/building-journeys/testing-the-journey.md)
* To create test profiles: [Learn how to create test profiles](/help/using/audience/creating-test-profiles.md)
* To run the journey against real production audience and segmentation data: [Journey Dry run](/help/using/building-journeys/journey-dry-run.md)
* To decide whether Simulation is the right method: [Compare all three validation options](/help/using/building-journeys/choose-validation-method.md)
* For the Simulation permissions: [Manage users and roles](/help/using/administration/permissions.md)
* To validate the journey before switching to Simulation: [Learn about journey validation](/help/using/building-journeys/publish-journey.md)

**Personas:**

* **marketer:** Can test a journey in Simulation with simulated users instead of persistent test profiles in Adobe Experience Platform. Can validate the journey, resolve any errors in the Alerts panel and validate again, then select Simulate and choose Simulation. Can trigger entry into a unitary journey from the Test events section. Can generate at most 50 simulated users per request with AI, through Quick simulation or Generate with AI in Manual simulation. The page states that sending a simulated user into a journey triggers a real message send through the standard delivery pipeline. Where: "Launch Simulation".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Select Validate in the journey header.
* **Success check:** The controls in the panel, disabled while the journey switches to Simulation, re-enable automatically once activation finishes.
* **Previous:** To validate the journey and resolve any errors before switching it to Simulation: [Learn about journey validation](/help/using/building-journeys/publish-journey.md)
* **Next:** For the step-by-step tasks to simulate your journey: [Simulate your journey](/help/using/building-journeys/simulate-journey.md); If you are not sure Simulation is the right method for you: [Compare all three validation options](/help/using/building-journeys/choose-validation-method.md)

+++

<!-- ai-section-version: 1 | source-hash: 26d3ddb0 -->
