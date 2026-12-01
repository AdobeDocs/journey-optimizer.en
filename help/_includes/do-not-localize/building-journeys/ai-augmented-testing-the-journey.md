---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Explains how to use test mode to view test profiles as they move along a journey and detect potential errors before activation, including how to trigger events, read the test logs and self-diagnose common test mode failures.

**Intents:**

* Choose between Journey Simulation, Journey Test mode and Journey Dry run, the three ways Adobe Journey Optimizer offers to test and validate a journey.
* Activate test mode and, when the journey has at least one Wait activity, set the **Wait time** for waits and event timeouts.
* Configure and send events to the journey with the **Trigger an event** button, including collections or other advanced objects through **Code View**.
* View the test results in JSON format with the **Show log** button and check the status of each individual in the journey.
* Test a journey that uses a rule-based event, or a journey that uses a business event by triggering a single test profile entrance and passing the event parameters and the identifier of the test profile.
* Self-diagnose common test mode failures before opening a support ticket.

**Glossary:**

* **Test mode** *(product-specific)*: the test method that uses test profiles (Journey Test mode). Use the **Test mode** method when you want to test your journey with pre-existing test profiles that you have already created in Adobe Experience Platform.
* **test profile**: a persistent profile explicitly flagged as a test profile in Adobe Experience Platform. Test profiles can be reused across multiple test sessions. You can either create new test profiles or turn existing profiles into test profiles.
* **Journey Simulation** *(product-specific)*: set the journey to **Simulation** and use simulated users, which are temporary profiles you create or generate on the fly without pre-created profiles in Adobe Experience Platform.
* **Journey Dry run** *(product-specific)*: runs the journey against real production audience and segmentation data without contacting real customers or updating profile information. Action nodes such as email, mobile message, and custom actions are bypassed.
* **Wait time**: the test mode parameter that defines the time that each wait activity and event timeout will last in test mode. Test mode overrides the configured wait and timeout durations with the **Wait time** value.
* **Profile Identifier**: the field in which you enter the value of the field used to identify the test profile. It can be the email address, for example.
* **identity namespace**: used to uniquely identify the test profiles. For example, if email is used to identify the test profiles, the identity namespace **Email** should be selected; if the unique identifier is the phone number, the identity namespace **Phone** should be selected.
* **silent drop**: the result of a namespace mismatch: the event is accepted and returns a success response, but the profile never enters the journey and no error is surfaced in the UI.
* **Trigger an event**: the button used to configure an event that will make a person enter the journey and to send events to the journey.
* **Code View**: lets you see the entire code of the event payload and modify it, to pass collections or other advanced objects in the event. For example, you can copy and paste event information prepared by a technical user.
* **visual flow**: the representation of the progression of the individual in the journey. The path progressively turns green as the individual moves across the journey. If an error occurs, a warning symbol is displayed on the corresponding step; you can place the cursor on it to display more information about the error and access full details (when available). When you select a different test profile in the event configuration screen and run the test again, the visual flow is cleared and shows the path of the new individual. When opening a journey in test, the displayed path corresponds to the last test executed.
* **Show log**: the button that allows you to view the test results. It displays the journey's current information in JSON format, and a button allows you to copy entire nodes. In case of an error when calling a third-party system (data source or action), the error code and error response are displayed in the test logs.
* **`Id`**: in the test logs, the individual's internal ID in the journey. It can be used for debugging purposes.
* **`currentstep`**: in the test logs, the step where the individual is at in the journey.
* **`currentstep` > phase**: the status of the individual's journey: **Running** (the individual is currently in the journey), **Finished** (the individual is at the end of the journey), **Error** (the individual is stopped in the journey because of an error) or **Timed out** (the individual is stopped in the journey because of a step which took too much time).
* **`currentstep` > `extraInfo`**: description of the error and other contextual information.
* **`currentstep` > `fetchErrors`**: information on fetch data errors that occurred during this step.
* **`externalKeys`**: the value for the key formula defined in the event.
* **`enrichedData`**: the data that the journey has retrieved if the journey uses data sources.
* **`transitionHistory`**: the list of steps that the individual followed. For events, the payload is displayed.
* **`actionExecutionErrors`**: information on the errors that occurred.
* **Journey Orchestration Test Events** *(product-specific)*: the name of the source for the Experience Event that test mode automatically creates and sends to Adobe Experience Platform.

**Guardrails:**

* Only individuals flagged as "test profiles" in the Real-time Customer Profile Service can enter a journey in test mode.
* A maximum of 100 test profiles can enter a journey during a single test session (hard limit).
* Events can only be fired from the interface. Events cannot be fired from external systems using an API.
* Journey test mode does not support custom upload audience attribute enrichment.
* When you disable test mode, all profiles currently in or previously entered in the journey are removed, and reporting is cleared.
* You can enable and disable test mode as many times as needed.
* Journeys that remain inactive in test mode for over a week automatically exit test mode and return to Draft status. No journey content is lost; only the test mode session ends.
* While test mode is active, you cannot modify the journey. You can, however, directly publish the journey; there is no need to deactivate test mode before.
* Neither test mode nor Journey Dry Run replicates every aspect of a live send; use a staging environment for full end-to-end validation.
* **Wait time** in test mode: 10 seconds for waits and event timeouts (default).
* For reaction events with a timeout, the wait time is 40 seconds (minimum and default).
* Events such as email opens may take time to be processed, so an event can arrive after the shortened timeout and send the profile to the timeout path. Increase the **Wait time** so that it fits your test scenario.
* Journey Simulation overrides wait durations with the values defined in **Test settings**.
* When the journey reaches a split, the top branch is always selected in test mode. This does not reflect the statistically selected path during live execution. Reorder branches if you want a different path tested.
* If the journey includes multiple events, trigger each event in sequence. Sending an event too early (before the first wait node finishes) or too late (after the configured timeout) will discard the event. The profile will then be sent to a timeout path.
* Always confirm that any references to event payload fields remain valid by sending the payload within the defined window.
* Make sure the journey's configured start and end dates/time window includes the current time when initiating test mode. Otherwise, triggered test events are silently discarded.
* When you trigger an event in test mode, a real event is generated, meaning it will also hit other journeys listening to this event.
* Events triggered in test mode are stored in dedicated datasets.
* Test Mode runs on the same infrastructure as production. During high traffic periods, you may notice delays in email sends or event processing. In this case, check platform traffic dashboards or retry your tests during off-peak hours.
* When you first trigger a business event, you cannot change the business event definition in the same test session. You can only make the same individual or a different individual enter the journey passing the same or another identifier. If you want to change business event parameters, you must stop and start test mode again.
* The test log shows entries for unitary profile entry events only.
* In the test logs, you need to manually refresh the page to update the journey's test results.

**Prerequisites and permissions:**

* Before testing, select **Validate** in the journey header. Resolve any errors in the Alerts panel and validate again before continuing.
* You must know which profiles are flagged as test profiles in Adobe Experience Platform.
* The event must contain an ID. The expected ID depends on the event configuration; it can be an ECID or an email address, for example.
* The **Profile Identifier** value must match the identity stored in the event schema exactly. The format used to reference an identity in the event payload is `@{<EventName>.identityMap.entry('<NamespaceName>').first().id}`. Replace `<NamespaceName>` with the namespace exactly as defined in your event schema (for example, `Email` or `Phone`).

**Applicability:**

* Test mode applies only to draft journeys that use a namespace. Test mode needs to check if a person entering the journey is a test profile or not and thus must be able to reach Adobe Experience Platform.
* Test mode also applies to journeys that use a rule-based event.
* The "Code view" mode does not apply in test mode to journeys based on business events.
* **Simulation** applies in production sandboxes only. In non-production sandboxes, use **Test mode** to test your journey.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO
* Canonical name: Adobe Experience Platform — Acronym: AEP
* Canonical name: Test mode — variants: Journey Test mode, Journey test mode, test mode, Test Mode
* Canonical name: Journey Simulation — variants: Simulation
* Canonical name: Journey Dry run — variants: Journey Dry Run
* Synonyms: "individual" = "instance" (the individuals inside the journey are technically called instances)
* Do not confuse: "Test mode" ≠ "Journey Dry Run". In test mode, messages are sent to the actual inboxes of test profiles using the same delivery pipeline as production. Journey Dry Run simulates journey execution without delivering messages or triggering real channel actions.

**FAQ:**

* **How many test profiles can enter a journey during a single test session?** A maximum of 100 test profiles.
* **Are messages sent in test mode?** Yes. In test mode, messages are sent to the actual inboxes of test profiles using the same delivery pipeline as production.
* **Can I publish the journey while test mode is active?** Yes. You can directly publish the journey without deactivating test mode before. You cannot modify the journey while test mode is active.
* **Does an event triggered in test mode reach other journeys?** Yes. A real event is generated, meaning it will also hit other journeys listening to this event.
* **How can I view the event ID condition when testing a journey that uses a rule-based event?** When triggering an event, select the tooltip icon in the top right corner of the **Event configuration** screen. A tooltip is also available next to each field that is part of the rule evaluation.
* **Does test mode keep the parameters of a test session?** Test mode saves the last parameters used in a test session for later use.

**Troubleshooting:**

* "Event sends successfully but profile never appears in the journey log". Cause: namespace mismatch in the **Profile Identifier**; the namespace value does not match the namespace defined in the event schema. Resolution: verify the identifier format of the **Profile Identifier**; `<NamespaceName>` must match the event schema exactly (case-sensitive).
* "Events accepted (200 response) but journey never triggers; log shows `DISPATCHER DISCARD #16 — unqualified on journey version enablements`". Cause: the journey start date is set in the future; test events are silently discarded outside the active date window. Resolution: temporarily set the journey start date to before the current time, and restore it before publishing.
* "Read Audience journey shows a batch segment evaluation log but no profile entries". Cause: batch segment evaluation is logged separately from individual profile entry; the batch log does not confirm profiles have entered the journey. Resolution: wait for the batch processing window to complete. For real-time log feedback, test with a unitary event journey.
* "Test mode cannot be enabled; error `ERR_MODEL_RULES_16`". Cause: the event does not include an identity namespace, required when the journey uses an Action activity with a channel selected. Resolution: add an identity namespace to the event configuration.
* The profile does not appear in the log at all. Check that the profile identifier you entered is flagged as a test profile in Adobe Experience Platform, and that the journey's configured start and end dates include the current time.

**Examples:**

* Worked example (test mode): a journey that starts with a unitary event, sends an email, waits 10 minutes, then sends a push notification. **Wait time** is set to **10 seconds** so the wait node completes quickly during testing. In the **Show log** JSON output, confirm that `currentstep` matches the activity you expect the profile to be at, that `phase` shows `running` while the profile is in a wait node and `finished` when it reaches the end, and that no `actionExecutionErrors` entries are present. After 10 seconds, refresh the log: the profile should have advanced past the wait node.
* Configured waiting window (test mode): if there is a 60-second wait, the second event must be triggered only after that 60-second wait has elapsed and before the timeout limit expires.

**Best practices:**

* Journey Test mode is recommended for testing with consistent, predefined profile data (recommendation).
* In the test logs, adding labels to your activities is recommended to identify them more easily in `currentstep` (recommendation).

**Related pages:**

* To learn about test profiles and create them: [Learn how to create test profiles](/help/using/audience/creating-test-profiles.md)
* To test with simulated users: [Journey Simulation](/help/using/building-journeys/simulate-journey.md)
* To learn more about running the journey against real production audience and segmentation data: [Journey Dry run](/help/using/building-journeys/journey-dry-run.md)
* To check whether Test mode is the right method: [Compare all three validation options](/help/using/building-journeys/choose-validation-method.md)
* To validate the journey before testing: [Learn about journey validation](/help/using/building-journeys/publish-journey.md)
* If test profiles fail to progress in test mode: [troubleshooting test mode transitions](/help/using/building-journeys/troubleshooting-execution.md)
* For custom upload audiences: [custom upload audience](/help/using/audience/custom-upload.md)
* To set the journey start and end dates: [journey dates](/help/using/building-journeys/journey-properties.md)
* For reaction events with a timeout: [Reaction events](/help/using/building-journeys/reaction-events.md)
* To preview content in the canvas while in test mode: [Learn how to preview content in the canvas](/help/using/building-journeys/using-the-journey-designer.md)
* To add an identity namespace to the event configuration: [identity namespace](/help/using/audience/get-started-identity.md)
* For more information on rule-based events: [Work with journey events](/help/using/event/about-events.md)

**Personas:**

* **marketer:** Can activate Journey Test mode by selecting Simulate, then Test mode, and set the Wait time if the journey has at least one Wait activity. Can configure and send events with Trigger an event and enter a test profile identifier in the Profile Identifier field. Can view and verify the test results with Show log after the events are received. The page states that Journey Simulation is available in production sandboxes only; in non-production sandboxes, Journey Test mode is the method to use. Where: "Activate the test mode".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Before testing, select Validate in the journey header and resolve any errors in the Alerts panel.
* **Success check:** The visual flow on the canvas turns green as the profile progresses, and the log shows all steps `finished` with no errors logged.
* **Previous:** Before activating test mode, to validate the journey and resolve any errors: [Validate the journey](/help/using/building-journeys/publish-journey.md); To create test profiles, since only test profiles can enter a journey in test mode: [Learn how to create test profiles](/help/using/audience/creating-test-profiles.md)
* **Next:** Once testing is complete and validation is current and passed: [publish your journey](/help/using/building-journeys/publish-journey.md); If test profiles fail to progress in test mode: [troubleshooting test mode transitions](/help/using/building-journeys/troubleshooting-execution.md)

+++

<!-- ai-section-version: 1 | source-hash: f4ba40bf -->
