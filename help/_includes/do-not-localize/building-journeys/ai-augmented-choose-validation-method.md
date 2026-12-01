---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page compares Journey Simulation, Journey Test mode and Journey Dry run, the three ways Adobe Journey Optimizer gives you to validate a journey before it goes live, and helps you choose the one that fits your current stage of building a journey.

**Intents:**

* Choose between Journey Simulation, Journey Test mode and Journey Dry run, based on your current stage of building a journey and on how close to production the test needs to be.
* Quickly validate a branch's logic with Journey Simulation while still designing a journey, without creating test profiles.
* Manually validate the logic of a draft journey step by step with Journey Test mode, using real (but designated test) profiles.
* Run a final check of the expected volumes against your real production audience with Journey Dry run before publishing, without contacting anyone.
* Avoid common mistakes when validating a journey, such as assuming Journey Simulation is fully "safe" or expecting Journey Dry run to catch content or delivery issues.

**Glossary:**

* **Validate**: In the journey header, Validate runs configuration checks, including message checks, and shows errors and warnings in the Alerts panel. It does not replace testing.
* **Journey Simulation** *(product-specific)*: Validates a journey with temporary simulated users, with no need to create or wait for real Adobe Experience Platform (AEP) test profiles to propagate. You can create simulated users manually, or let AI automatically generate the test events your journey needs and match them to the right simulated users, triggering the journey in seconds.
* **Simulated users**: The temporary users of Journey Simulation. Simulated users are not real profiles in AEP. You can save them to the inventory to reuse across future simulations instead of creating them from scratch each time.
* **Execution addresses**: The addresses (email, phone, push token) configured on the simulated users of Journey Simulation, for example your own email address.
* **Journey Test mode** *(product-specific)*: Lets you validate a draft journey using persistent AEP test profiles. To confirm that branching logic and message delivery mechanics work as designed before any production audience touches the journey, you fire events manually from the interface.
* **AEP test profiles**: Persistent test profiles created in Adobe Experience Platform. Testing a branch requires a test profile whose data matches that branch, and creating and propagating new AEP test profiles takes time, especially for a journey with many branches.
* **Journey Dry run** *(product-specific)*: A special journey publication mode that runs your journey against real production audience and segmentation data, without contacting real customers or updating profile information. The journey activates like a live journey, and profiles flow through branches and nodes exactly as they would in production. However, action nodes such as email, mobile messages, and custom actions are bypassed.

**Guardrails:**

* Journey Simulation sends real messages to the execution addresses configured on the simulated users, using the same delivery pipeline as production. Journey Simulation does not contact real customers or update live profile data, but the messages themselves are real.
* In Journey Simulation, exit criteria, consent policies, frequency/journey capping, opt-out/suppression, and quiet hours are not evaluated.
* In Journey Simulation, custom actions and external data source calls still make real outbound calls. They are not mocked.
* Journey Test mode sends real messages to the actual inboxes of your test profiles, using the same delivery pipeline as production. Journey Test mode does not contact real customers, but it is not a "dry" simulation either: make sure your test profiles use addresses you control.
* Only profiles flagged as "test profiles" in Real-Time Customer Profile can enter a journey in Journey Test mode.
* Journey Test mode is available only for draft journeys that use a namespace, since it must check against AEP whether a person is a test profile.
* A maximum of 100 test profiles can enter a journey during a single test session in Journey Test mode (hard limit).
* In Journey Test mode, events can only be fired from the interface, not from external systems via API.
* Disabling Journey Test mode removes all profiles that entered the journey and clears reporting.
* Journey Dry run is currently a Limited Availability feature, being rolled out globally over time.

**Prerequisites and permissions:**

* Before using Journey Simulation, Journey Test mode or Journey Dry run, select Validate in the journey header. Resolve any errors and validate again before continuing.
* If you edit the journey after validating it, run Validate again before testing or publishing.

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Synonyms: "Journey Simulation" = "Simulation"; "Journey Dry run" = "Dry run"

**FAQ:**

* **Which method should I use if I already have test profiles that fit my use case?** Journey Test mode lets you validate step by step with them. If not, or if creating them for this particular use case is not practical, Journey Simulation gets you validated in seconds instead.
* **Which validation methods send real messages?** Journey Simulation sends real messages to the execution addresses configured on the simulated users. Journey Test mode sends real messages to the test profiles' real inboxes, using the production delivery pipeline. Journey Dry run does not send real messages (actions bypassed).
* **Do these methods contact real customers or change profile data?** None of these methods contact real customers. Profile data is also left untouched in every case, except that Journey Test mode updates the test profiles used to run it (not real customer profiles).
* **Can Journey Dry run catch content or delivery issues?** No. Dry run bypasses action nodes entirely: it validates audience reach and branch logic, not message content or delivery mechanics. Use Simulation or Journey Test mode for that.
* **What can I disable on each Journey Dry run activation?** To get metrics back faster you can disable wait activities, and to keep the journey fully siloed you can disable external data source calls.
* **Not sure where to start?** Most teams use Journey Simulation while building, then a Journey Dry run right before publishing. Reach for Journey Test mode when you need to manually walk through branch logic with real test profiles instead of simulated ones.

**Examples:**

* Journey Simulation: validating a new branch (for example, two new decision-policy paths) without waiting on AEP test-profile propagation.
* Journey Dry run: catching issues like mistyped condition nodes or audiences that unexpectedly do not reach a branch, right before flipping the journey live.
* Journey Dry run: because it uses your actual production audience, you see real reach and targeting at scale, for example catching a bug where an entire branch unexpectedly receives zero profiles.

**Related pages:**

* For journey validation: [Learn about journey validation](/help/using/building-journeys/publish-journey.md)
* To run your first simulation: [Get started with journey simulation](/help/using/building-journeys/simulate-journey-gs.md)
* To simulate your journey, and for the inventory and the execution addresses of simulated users: [Simulate your journey](/help/using/building-journeys/simulate-journey.md)
* To activate Journey Test mode with AEP test profiles: [Test your journey](/help/using/building-journeys/testing-the-journey.md)
* For the persistent AEP test profiles that Journey Test mode uses: [AEP test profiles](/help/using/audience/creating-test-profiles.md)
* For the namespace that Journey Test mode requires: [namespace](/help/using/audience/get-started-identity.md)
* For the action nodes that Journey Dry run bypasses: [action nodes](/help/using/building-journeys/about-journey-activities.md)
* To run a production-realistic dry run: [Journey Dry run](/help/using/building-journeys/journey-dry-run.md)
* For journey fundamentals and a capabilities overview: [Get started with journeys](/help/using/building-journeys/journey.md)
* For common questions: [Journey Orchestration FAQ](/help/using/building-journeys/journey-faq.md)

**Personas:**

* **marketer:** Can quickly validate a branch's logic with Journey Simulation, using temporary simulated users, manually created or auto-generated, without creating test profiles. Can manually validate a draft journey step by step in Journey Test mode with AEP test profiles, which is available only for draft journeys that use a namespace. Can fire events in Journey Test mode only from the interface, not from external systems via API. Can run a final pre-launch check with Journey Dry run, which is currently a Limited Availability feature, being rolled out globally over time. Can disable wait activities on each Dry run activation to get metrics back faster, and external data source calls to keep the journey fully siloed. The page states that Simulation sends real messages to execution addresses configured on simulated users, and Journey Test mode to test profiles' real inboxes. Where: "The three validation methods".

**Onboarding:**

* **Level:** Beginner, Intermediate
* **First minimal step:** Before using any of these testing methods, select Validate in the journey header.
* **Success check:** With Journey Dry run, you see real reach and targeting at scale, for example catching a bug where an entire branch unexpectedly receives zero profiles.
* **Previous:** Before using any of these testing methods, to learn about journey validation: [Learn about journey validation](/help/using/building-journeys/publish-journey.md)
* **Next:** To run your first simulation: [Get started with journey simulation](/help/using/building-journeys/simulate-journey-gs.md); For the prerequisites and the publication process: [Publish your journey](/help/using/building-journeys/publish-journey.md)

+++

<!-- ai-section-version: 1 | source-hash: db19bb95 -->
