---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page compares Journey Simulation, Journey Test mode, and Journey Dry run so you can choose the right method to validate a journey at each stage of the build, before publishing.

**Intents:**

* Choose between Journey Simulation, Journey Test mode, and Journey Dry run for the current stage of a journey build.
* Know which kind of data each method uses and whether it sends real messages.
* Validate a new branch quickly without creating AEP test profiles.
* Run a final pre-launch check of expected volumes against the real production audience.
* Avoid common validation mistakes, such as assuming Journey Simulation is fully "safe" or treating Journey Test mode as "dry".

**Glossary:**

* **Validate** *(product-specific)*: In the journey header, Validate runs configuration checks, including message checks, and shows errors and warnings in the Alerts panel. It does not replace testing.
* **Journey Simulation** *(product-specific)*: Validates a journey with temporary simulated users, with no need to create or wait for real AEP test profiles to propagate. Exit criteria, consent policies, frequency/journey capping, and opt-out/suppression are not evaluated.
* **Simulated users** *(product-specific)*: Temporary users used by Journey Simulation. They are not real profiles in AEP. You can create them manually, or let AI automatically generate the test events the journey needs and match them to the right simulated users.
* **Inventory** *(product-specific)*: Where you can save simulated users to reuse them across future simulations instead of creating them from scratch each time.
* **Execution addresses** *(product-specific)*: The email, phone, or push token configured on the simulated users, for example your own email address. Journey Simulation sends real messages to them.
* **Journey Test mode** *(product-specific)*: Lets you validate a draft journey using persistent AEP test profiles, firing events manually from the interface to confirm that branching logic and message delivery mechanics work as designed.
* **Test profiles** *(product-specific)*: Profiles flagged as "test profiles" in Real-Time Customer Profile. Only these profiles can enter a journey in Journey Test mode.
* **Journey Dry run** *(product-specific)*: A special journey publication mode that runs the journey against real production audience and segmentation data, without contacting real customers or updating profile information. Profiles flow through branches and nodes exactly as in production, but action nodes such as email, mobile messages, and custom actions are bypassed. On each activation, you can disable wait activities to get metrics back faster, and disable external data source calls to keep the journey fully siloed.

**Guardrails:**

* Journey Test mode: a maximum of 100 test profiles can enter a journey during a single test session (hard limit).
* Journey Test mode: events can only be fired from the interface, not from external systems via API.
* Journey Test mode: disabling Journey Test mode removes all profiles that entered the journey and clears reporting.
* Journey Simulation: custom actions and external data source calls still make real outbound calls; they are not mocked.
* Journey Simulation and Journey Test mode send real messages through the same delivery pipeline as production: Journey Simulation to the execution addresses configured on the simulated users, Journey Test mode to the actual inboxes of the test profiles. Neither contacts real customers.
* None of the three methods validates quiet hours enforcement: quiet hours are not evaluated in Journey Simulation or Journey Test mode (so test profiles may receive messages during a configured quiet hours period), and Journey Dry run bypasses channel actions.
* Journey Dry run validates audience reach and branch logic, not message content or delivery mechanics.
* Profile data is left untouched by all three methods, except that Journey Test mode updates the test profiles used to run it (not real customer profiles).

**Prerequisites and permissions:**

* Before using any of these testing methods, select Validate in the journey header, resolve any errors, and validate again. If you edit the journey afterwards, run Validate again before testing or publishing.
* Journey Test mode requires persistent AEP test profiles whose data matches the branch you test.

**Applicability:**

* Journey Test mode: applies only to draft journeys that use a namespace.
* Journey Dry run: currently a Limited Availability feature, being rolled out globally over time.
* This page applies to validating journey flow and branching logic; content preview, email rendering and spam checks, A/B experiments, and approval workflows are covered by Test, validate & approve.

**Terminology:**

* Canonical name: Journey Simulation — variants: Simulation.
* Canonical name: Journey Test mode.
* Canonical name: Journey Dry run — variants: Dry run.
* Canonical name: Adobe Experience Platform — Acronym: AEP.
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer.
* Do not confuse: "simulated users" ≠ "AEP test profiles". Simulated users are temporary and are not real profiles in AEP; test profiles are persistent and flagged in Real-Time Customer Profile.
* Do not confuse: "Validate" ≠ testing. Validate runs configuration checks; it does not replace the three validation methods.
* Do not confuse: "Journey Test mode" ≠ "Journey Dry run". Journey Test mode sends real messages to test profiles; Journey Dry run bypasses action nodes and contacts no one.

**FAQ:**

* **Which method should I use while I am still designing my journey?** Journey Simulation. It needs no real profiles and runs in seconds, and it remains a valid choice whenever creating suitable test profiles for your use case is not practical.
* **Does Journey Simulation send real messages?** Yes. It sends real messages to the execution addresses configured on the simulated users, using the same delivery pipeline as production. It does not contact real customers or update live profile data.
* **Which journeys can use Journey Test mode?** Only draft journeys that use a namespace, because Journey Optimizer needs a namespace to check whether a profile is flagged as a test profile.
* **Does Journey Dry run contact customers?** No. It runs against the real production audience, but action nodes are bypassed, and it does not update profile information.
* **Can I validate quiet hours with these methods?** No. Quiet hours are not evaluated in Journey Simulation or Journey Test mode, and Journey Dry run bypasses channel actions. Use the quiet hours validation instructions instead.
* **How do most teams combine the methods?** Most teams use Journey Simulation while building, then a Journey Dry run right before publishing, and use Journey Test mode when they need to manually walk through branch logic with real test profiles.

**Examples:**

* Journey Simulation: validating a new branch (for example, two new decision-policy paths) without waiting on AEP test-profile propagation.
* Journey Dry run: catching a bug where an entire branch unexpectedly receives zero profiles, or mistyped condition nodes, right before flipping the journey live.

**Best practices:**

* Journey Test mode: make sure your test profiles use addresses you control.
* Save Journey Test mode for when you actually need real test profiles; if you just need to validate a new branch or decision-policy path quickly, use Journey Simulation.

**Related pages:**

* To learn about journey validation, prerequisites, and the publication process: [Learn about journey validation](/help/using/building-journeys/publish-journey.md)
* To run your first simulation: [Get started with journey simulation](/help/using/building-journeys/simulate-journey-gs.md)
* To simulate your journey and save simulated users to the inventory: [Simulate your journey](/help/using/building-journeys/simulate-journey.md)
* To activate Journey Test mode with AEP test profiles: [Test your journey](/help/using/building-journeys/testing-the-journey.md)
* For the persistent AEP test profiles used by Journey Test mode: [AEP test profiles](/help/using/audience/creating-test-profiles.md)
* For the namespace that Journey Test mode requires: [namespace](/help/using/audience/get-started-identity.md)
* To run a production-realistic dry run: [Journey Dry run](/help/using/building-journeys/journey-dry-run.md)
* For action nodes bypassed by Journey Dry run: [action nodes](/help/using/building-journeys/about-journey-activities.md)
* To validate quiet hours enforcement: [Learn how to validate quiet hours enforcement](/help/using/conflict-prioritization/quiet-hours.md)
* For fundamentals and a capabilities overview: [Get started with journeys](/help/using/building-journeys/journey.md)
* For common questions: [Journey Orchestration FAQ](/help/using/building-journeys/journey-faq.md)

**Personas:**

* **marketer:** Can validate a new branch with Journey Simulation, without creating test profiles. Can verify branch and message logic step by step in Journey Test mode with AEP test profiles. Can run a Journey Dry run as a final check against the real production audience before publishing. The page states that Journey Simulation sends real messages to the execution addresses configured on the simulated users. Where: "Which method should you use?".

**Onboarding:**

* **Level:** Beginner, Intermediate
* **First minimal step:** Select Validate in the journey header and resolve any errors before using any of these testing methods.
* **Previous:** Before using any of these testing methods, run Validate in the journey header: [Learn about journey validation](/help/using/building-journeys/publish-journey.md)
* **Next:** You are still designing your journey and validating a branch's logic, without creating test profiles: [Journey Simulation](/help/using/building-journeys/simulate-journey-gs.md); You are about to publish and need a final check against your real production audience, without contacting anyone: [Journey Dry run](/help/using/building-journeys/journey-dry-run.md)

+++

<!-- ai-section-version: 1 | source-hash: baeb1476 -->
