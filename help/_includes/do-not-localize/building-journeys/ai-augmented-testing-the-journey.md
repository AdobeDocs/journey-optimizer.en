---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Use Journey Test mode to send test profiles through a draft journey, trigger events from the interface and check the results in the test log before publishing.

**Intents:**

* Activate Test mode on a draft journey and set the Wait time parameter.
* Trigger events for test profiles with the Trigger an event button, including rule-based events and business events.
* Follow the progression of a test profile on the canvas and read the test results with Show log.
* Diagnose common test mode failures, such as profiles that never appear in the journey log.
* Choose between Journey Simulation, Journey Test mode and Journey Dry run.

**Glossary:**

* **Journey Test mode** *(product-specific)*: a way to test a journey with persistent profiles explicitly flagged as test profiles in Adobe Experience Platform. Test profiles move along the journey so that you can detect potential errors before activation.
* **Test profile** *(product-specific)*: an individual flagged as a "test profile" in the Real-time Customer Profile Service. Test profiles are persistent and can be reused across multiple test sessions. You can either create new test profiles or turn existing profiles into test profiles.
* **Journey Simulation** *(product-specific)*: a way to test a journey set to Simulation, with simulated users. It overrides wait durations with the values defined in Test settings.
* **Simulated users** *(product-specific)*: temporary profiles you create or generate on the fly, without pre-created profiles in Adobe Experience Platform.
* **Journey Dry run** *(product-specific)*: a way to run the journey against real production audience and segmentation data without contacting real customers or updating profile information. Action nodes such as email, mobile message and custom actions are bypassed.
* **Wait time**: the Test mode parameter that overrides the configured wait and timeout durations.
* **Trigger an event**: the button used to configure an event that makes a person enter the journey, and to send it.
* **Profile Identifier**: the field where you enter the value of the field used to identify the test profile, for example the email address.
* **Code View**: the option that shows the entire code of the event payload so that you can modify it, for example to pass collections or other advanced objects.
* **Show log**: the button that displays the test results in JSON format: the number of individuals inside the journey and their status.
* **Instances**: the technical name of the individuals currently inside the journey, as counted in the test log.
* **phase**: the status of the individual's journey in the test log, under `currentstep`. The statuses are Running (currently in the journey), Finished (at the end of the journey), Error (stopped because of an error) and Timed out (stopped because of a step which took too much time).
* **Test datasets**: dedicated datasets where events triggered in test mode are stored, labeled `JOtestmode - <schema of your event>`. The source of the Experience Event that test mode sends to Adobe Experience Platform is named "Journey Orchestration Test Events".

**Guardrails:**

* Only test profiles can enter a journey in test mode.
* Test mode is available only for draft journeys that use a namespace, because test mode must check whether a person entering the journey is a test profile.
* A maximum of 100 test profiles can enter a journey during a single test session (hard limit).
* Events can only be fired from the interface. Events cannot be fired from external systems using an API.
* Journey test mode does not support custom upload audience attribute enrichment.
* While test mode is active, you cannot modify the journey. You can, however, directly publish the journey without deactivating test mode.
* When you disable test mode, all profiles currently in or previously entered in the journey are removed, and reporting is cleared. You can enable and disable test mode as many times as needed.
* Journeys that remain inactive in test mode for over a week automatically exit test mode and return to Draft status. No journey content is lost; only the test mode session ends.
* Quiet Hours rules are not evaluated in Journey Test mode, so test profiles may receive messages during a configured Quiet Hours period.
* Wait time is 10 seconds (default) for waits and event timeouts. For reaction events with a timeout, the minimum and default wait time is 40 seconds.
* When the journey reaches a split, the top branch is always selected in test mode. This does not reflect the statistically selected path during live execution.
* If the journey includes multiple events, sending an event too early (before the first wait node finishes) or too late (after the configured timeout) discards the event. The profile is then sent to a timeout path.
* When you trigger an event in test mode, a real event is generated, so it also hits other journeys listening to this event.
* Test mode runs on the same infrastructure as production.
* For journeys based on business events, there is no "Code view" mode in test mode. After you first trigger a business event, you cannot change the business event definition in the same test session.
* The test log shows entries for unitary profile entry events only.

**Prerequisites and permissions:**

* Validate the journey and resolve any errors in the Alerts panel before activating test mode.
* You must know which profiles are flagged as test profiles in Adobe Experience Platform.
* The event must contain an ID. The expected ID depends on the event configuration, for example an ECID or an email address. Its value goes in the Profile Identifier field.

**Applicability:**

* Simulation is available in production sandboxes only; in non-production sandboxes, use Test mode to test your journey.
* Test mode is also available for journeys that use a rule-based event.

**Terminology:**

* Canonical name: Journey Test mode — variants: Test mode, test mode.
* Canonical name: Journey Dry run — variants: Dry run, Journey Dry Run.
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform.
* Do not confuse: "Test mode" messages ≠ "Journey Dry run" execution. In test mode, messages are sent to the actual inboxes of test profiles using the same delivery pipeline as production; Dry run simulates journey execution without delivering messages or triggering real channel actions.
* Do not confuse: "Test profile" (persistent, flagged in Adobe Experience Platform, used in Test mode) ≠ "simulated users" (temporary profiles, used in Journey Simulation).
* Do not confuse: the batch segment evaluation log of a Read Audience journey ≠ the individual profile entry log. A batch segment being evaluated does not confirm that individual profiles have progressed through the journey steps.

**FAQ:**

* **Which profiles can enter a journey in test mode?** Only test profiles, that is individuals flagged as "test profiles" in the Real-time Customer Profile Service.
* **How many test profiles can enter a journey in test mode?** A maximum of 100 test profiles can enter a journey during a single test session.
* **Can I modify the journey while test mode is active?** No. You can, however, directly publish the journey; there is no need to deactivate test mode before.
* **What happens when I disable test mode?** All profiles currently in or previously entered in the journey are removed, and reporting is cleared.
* **Why does my test profile go to the timeout path?** Events such as email opens may take time to be processed, so an event can arrive after the shortened timeout; increase the Wait time so that it fits your test scenario. With multiple events, an event sent too early (before the first wait node finishes) or too late (after the configured timeout) is also discarded and the profile is sent to a timeout path; trigger each event in sequence within the defined window.
* **Can I use Journey Test mode to check Quiet Hours?** No. Quiet Hours rules are not evaluated in Journey Test mode, so do not use it to validate Quiet Hours enforcement.

**Troubleshooting:**

* **Event sends successfully but profile never appears in the journey log:** the likely cause is a namespace mismatch in the Profile Identifier: the namespace value does not match the namespace defined in the event schema. The event is accepted and returns a success response, but no error is surfaced in the UI. Verify the identifier format `@{<EventName>.identityMap.entry('<NamespaceName>').first().id}`; `<NamespaceName>` must match the event schema exactly (case-sensitive).
* **`DISPATCHER DISCARD #16 — unqualified on journey version enablements`:** events are accepted (200 response) but the journey never triggers. The journey start date is set in the future, so test events are silently discarded outside the active date window. Make sure the journey's start and end dates/time window includes the current time when initiating test mode. To work around this, temporarily set the journey start date to before the current time, then restore it before publishing.
* **Read Audience journey shows a batch segment evaluation log but no profile entries:** batch segment evaluation is logged separately from individual profile entry. Wait for the batch processing window to complete. For real-time log feedback, test with a unitary event journey.
* **`ERR_MODEL_RULES_16`:** test mode cannot be enabled because the event does not include an identity namespace, required when the journey uses a channel action. Add an identity namespace to the event configuration.
* **Errors when calling a third-party system (data source or action):** the test logs display the error code and error response.

**Examples:**

* Worked example (Journey Test mode): a journey starts with a unitary event, sends an email, waits 10 minutes, then sends a push notification. With Wait time set to 10 seconds, refresh the log after 10 seconds: the profile should have advanced past the wait node.
* In the Show log JSON output, confirm that `currentstep` matches the expected activity, that `phase` shows `running` in a wait node and `finished` at the end, and that no `actionExecutionErrors` entries are present.
* Identity namespace: if email is used to identify the test profiles, select the identity namespace Email. If the unique identifier is the phone number, select the identity namespace Phone.
* Event timing: if there is a 60-second wait, trigger the second event only after that 60-second wait has elapsed and before the timeout limit expires.

**Best practices:**

* Journey Test mode is recommended for testing with consistent, predefined profile data.
* We recommend adding labels to your activities to identify them more easily in the test log.
* Reorder branches if you want a different path of a split tested.
* Always confirm that any references to event payload fields remain valid by sending the payload within the defined window.
* If you notice delays in email sends or event processing during high traffic periods, check platform traffic dashboards or retry your tests during off-peak hours.
* Neither Test mode nor Journey Dry run replicates every aspect of a live send; use a staging environment for full end-to-end validation.

**Related pages:**

* To create test profiles: [Learn how to create test profiles](/help/using/audience/creating-test-profiles.md)
* To test with simulated users: [Journey Simulation](/help/using/building-journeys/simulate-journey.md)
* To run the journey against real production audience data without contacting customers: [Journey Dry run](/help/using/building-journeys/journey-dry-run.md)
* To choose a testing method: [Compare all three validation options](/help/using/building-journeys/choose-validation-method.md)
* To validate and publish the journey: [Learn about journey validation](/help/using/building-journeys/publish-journey.md)
* If test profiles fail to progress in test mode: [troubleshooting test mode transitions](/help/using/building-journeys/troubleshooting-execution.md)
* For custom upload audiences: [custom upload audience](/help/using/audience/custom-upload.md)
* To validate Quiet Hours enforcement: [Learn how to validate Quiet Hours enforcement](/help/using/conflict-prioritization/quiet-hours.md)
* To set the journey start and end dates: [start and end dates/time](/help/using/building-journeys/journey-properties.md)
* To add an identity namespace to the event configuration: [identity namespace](/help/using/audience/get-started-identity.md)
* To preview content on the canvas in test mode: [Learn how to preview content in the canvas](/help/using/building-journeys/using-the-journey-designer.md)
* For rule-based events and business events: [business event](/help/using/event/about-events.md)

**Personas:**

* **marketer:** Can activate Test mode, set the Wait time, send events with Trigger an event and view the test results with Show log. The page states that a maximum of 100 test profiles can enter a journey during a single test session. Where: "Activate the test mode".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Validate the journey and resolve any errors before activating test mode.
* **Success check:** The path progressively turns green as the individual moves across the journey, and all steps show `finished` with no errors logged.
* **Previous:** To create new test profiles or turn existing profiles into test profiles: [Learn how to create test profiles](/help/using/audience/creating-test-profiles.md); To validate the journey and resolve any errors in the Alerts panel before testing: [Learn about journey validation](/help/using/building-journeys/publish-journey.md)
* **Next:** Once testing is complete and validation is current and passed: [publish your journey](/help/using/building-journeys/publish-journey.md)

+++

<!-- ai-section-version: 1 | source-hash: 9841422c -->
