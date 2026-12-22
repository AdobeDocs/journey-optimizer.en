---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Run Quick simulation or Manual simulation with simulated users to validate journey paths, trigger unitary events and review the Results log before you publish the journey.

**Intents:**

* Run a Quick simulation that uses generated users, generated event values and pre-filled settings.
* Run a Manual simulation step by step: create simulated users, send them into the journey, define event payloads and override waits.
* Populate the Test users list by generating users with AI, browsing the inventory, creating users from a form or creating users from JSON.
* Trigger unitary events for all simulated users or for a single simulated user.
* Review the Results tab for paths, branch decisions, timestamps and errors, for one simulated user or for All.
* Stop or reset a simulation, fix errors, validate again and publish the journey.

**Glossary:**

* **Simulation** *(product-specific)*: Validates your journey with simulated users before you publish.
* **Quick simulation** *(product-specific)*: Runs the journey end to end with generated users, generated event values and default test settings, powered by the Journey Agent. It starts as soon as you select this option.
* **Manual simulation** *(product-specific)*: Runs a simulation step by step, manually. You pick each simulated user, control send order, configure event payloads and override Wait durations for the run.
* **Simulated users** *(product-specific)*: Temporary profile-like entities you define in Simulation settings.
* **Test users list**: The list where the simulated users you created appear. For each entry, you can select the Edit icon, the Send icon or the Clear icon.
* **Clear icon**: Removes the user from the Test users list. The simulated user is not deleted and remains available in the Simulated Users selection.
* **Browse inventory**: Adds simulated users you already saved, for example users created from a form or JSON, or users kept after an AI generation run.
* **Create from JSON / Update from JSON**: Give access to every attribute stored on the simulated user, including profile attributes and, if applicable, enrichment attributes from an external audience.
* **Test settings tab**: Where you fine-tune how long a Wait activity lasts during the simulation.
* **Ready to send**: The mark a user receives when event values are generated.
* **Results tab**: Opens the execution log. For each activity, the log can show whether the simulated user entered or exited the step, the timestamps and branch decisions, and errors that occurred during the simulation.
* **Test user drop-down**: In the Results tab, selects the simulated user whose execution you inspect, and the canvas highlights that user's path. All shows results aggregated across every simulated user in the run and every path covered. The content preview with All selected shows non-personalized content; with a specific test user selected, it shows that user's personalized data.
* **Defined duration**: The duration specified on the Wait activity for the published journey and applied once the journey is live. The log records whether Simulation applies an override from the test settings.
* **Actual duration**: The elapsed time the simulated user remained on the Wait activity. This value is set from the Test settings tab.
* **Stop simulation**: Exits the current simulation session.
* **Reset simulation**: Clears all data from the current run, selected simulated users, defined event values and other test settings, so you can start a new simulation from scratch.

**Guardrails:**

* Sending a simulated user triggers a real message send. If an impacted dataset, for example feedback events or tracking events, is profile-enabled, this can create a persistent profile in Adobe Experience Platform for that user.
* A simulated user requires an Identity namespace and an identity value, and this combination must be unique.
* Generated simulated users and users selected from the inventory only show the attributes used in the current journey. In Create from form, only the attributes used in the current journey are available.
* The Send icon on a Test users entry is not available for journeys starting with an Event, because the event being sent triggers the entrance.
* For journeys not starting from an Event but containing one, the section used to trigger events is not visible until a simulated user enters the journey.
* In Quick simulation, the step where you review the fields gathered for the run, and can select Update values, appears only if the journey uses Waits or Channels.
* Events triggered in Simulation are stored in dedicated datasets in Adobe Experience Platform, labeled `JOtestmode - <schema of your event>`.
* In a simulation, previewed attribute values depend on when simulated user data was last fetched relative to the Update Profile activity. A single preview does not show pre-update values before the activity and post-update values after it.
* Pre-filled execution email, phone and push token fields come from values previously used in journey simulation and cached in your browser.

**Prerequisites and permissions:**

* Before entering Simulation, select Validate in the journey header, resolve any errors in the Alerts panel and validate again before continuing.

**Applicability:**

* Simulation: available in production sandboxes only. In non-production sandboxes, use Test mode.
* Quick simulation: supports event-triggered journeys and journeys that include event activities. Event values are set and fired automatically for every generated simulated user.

**Terminology:**

* Canonical name: Simulation — variants: journey simulation.
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform.
* Canonical name: Adobe Journey Optimizer — Acronym: AJO.
* Canonical name: Federated Audience Composition — Acronym: FAC.
* Do not confuse: "Simulation" ≠ "Test mode". In non-production sandboxes, where Simulation is not available, use Test mode.
* Do not confuse: "Validate" ≠ "Simulation". Validation checks configuration and is separate from simulation.

**FAQ:**

* **Does sending a simulated user send a real message?** Yes. Sending a simulated user triggers a real message send, and a profile-enabled impacted dataset can create a persistent profile in Adobe Experience Platform.
* **Can I use Simulation in a non-production sandbox?** No. Simulation is available in production sandboxes only. In non-production sandboxes, use Test mode.
* **Why can I not see the Send icon on a simulated user?** It is not available for journeys starting with an Event, because the simulated user entrance is triggered by the event being sent.
* **How do I shorten a Wait during a simulation?** Open the Test settings tab and override the Wait duration, for example to 10 seconds.
* **Does the Clear icon delete the simulated user?** No. The user is removed from the Test users list and remains available in the Simulated Users selection.
* **What do I do when errors appear in the Results log?** Leave Simulation, apply the required changes to the journey, select Validate again and resolve any configuration errors before rerunning Simulation.

**Troubleshooting:**

* **Updating a simulated user that another operation modified in the meantime:** Refresh and try again.
* **Errors appear in the Results log:** Leave Simulation, apply the required changes to the journey, validate again and run Simulation again. After validation succeeds, publish the journey.

**Examples:**

* Quick simulation: adjust the execution addresses for simulated users, for example use your own email so messages from the run go to your inbox.
* Manual simulation: if the live Wait activity is configured for several days, override it to 10 seconds in the Test settings tab so the simulated user only spends that long on the node.
* Simulated users: if the journey uses an external audience, for example a CSV or Federated Audience Composition audience, mock its enrichment attributes on a simulated user to drive the user into a specific branch without running the actual audience.

**Related pages:**

* For the permissions needed to run a simulation: [Required permissions](/help/using/building-journeys/simulate-journey-gs.md)
* For journey validation before entering Simulation: [Learn about journey validation](/help/using/building-journeys/publish-journey.md)
* To compare Simulation with the other validation options: [Compare all three validation options](/help/using/building-journeys/choose-validation-method.md)
* To preview channel content on the canvas during a simulation: [Learn how to preview content in the canvas](/help/using/building-journeys/using-the-journey-designer.md)

**Personas:**

* **marketer:** Can populate the Test users list by generating users with AI, browsing the inventory, or creating users from a form or from JSON. Can override a Wait duration in the Test settings tab, select Send all, then review the Results tab. The page states that sending a simulated user triggers a real message send. Where: "Create and manage simulated users".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Select Validate in the journey header and resolve any errors in the Alerts panel before entering Simulation.
* **Success check:** The confirmation message "Simulated users have entered the journey successfully." appears when the simulated users successfully enter the journey.
* **Previous:** Before entering Simulation, to validate the journey and resolve configuration errors: [Learn about journey validation](/help/using/building-journeys/publish-journey.md)
* **Next:** When testing is complete and validation is current and passed: [publish your journey](/help/using/building-journeys/publish-journey.md); To run a quick simulation and review its results with the Journey Simulation skill: [Coworker for journeys](/help/using/building-journeys/journeys-coworker-skills.md)

+++

<!-- ai-section-version: 1 | source-hash: 59eb2a4d -->
