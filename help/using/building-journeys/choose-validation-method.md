---
solution: Journey Optimizer
product: journey optimizer
title: Choose a validation method
description: Compare Journey Simulation, Journey Test mode, and Journey Dry run, and choose the right validation method for your journey before publishing.
feature: Journeys, Get Started, Test Profiles
topic: Content Management
role: User
level: Beginner, Intermediate
version: Journey Orchestration
feature_v2:
  - id: baecb07f-ce89-4ebb-9cd9-0f7c053f944f
    internal-label: Journey management
subfeature_v2:
  - id: b9d00d1b-a371-4a75-a52a-3f8ea2029020
    internal-label: Journey testing
---

# Choose a validation method {#choose-validation-method}

>[!BEGINSHADEBOX]

**On this page:** Compare Journey Simulation, Journey Test mode, and Journey Dry run. Learn which one fits your current stage of building a journey — from fast iteration during design to a final pre-launch check against your live audience.

>[!ENDSHADEBOX]

[!DNL Adobe Journey Optimizer] gives you three ways to validate a journey before it goes live. They are not interchangeable: each uses a different kind of data, fits a different stage of your build, and carries different real-world consequences. Understanding the difference up front helps you avoid two common mistakes. The first is spending time creating test profiles when a quick simulation would do. The second is assuming a validation step is fully "safe" when it can still contact real inboxes or make real outbound calls.

>[!IMPORTANT]
>
>Before using any of these testing methods, click **[!UICONTROL Validate]** in the journey header. It runs configuration checks, including message checks, and shows errors and warnings in the Alerts panel; it does not replace testing. Resolve any errors and validate again before continuing. If you edit the journey afterwards, run **[!UICONTROL Validate]** again before testing or publishing. [Learn about journey validation](publish-journey.md#validate).

This page focuses on validating journey flow and branching logic. For the full picture of testing and approval capabilities — including content preview, email rendering and spam checks, A/B experiments, and approval workflows — see [Test, validate & approve](../../rp_landing_pages/test-landing-page.md).

## New to validation? Start here {#quick-pick}

If you are not sure which method applies to you, answer this one question:

* **I am still designing my journey and want to quickly validate a branch's logic, without creating test profiles.** → Use **[Journey Simulation](simulate-journey-gs.md)**.
* **I want to manually validate my draft journey's logic step by step, using real (but designated test) profiles.** → Use **[Journey Test mode](testing-the-journey.md)**.
* **I am about to publish and want a final check of the expected volumes against my real production audience, without contacting anyone.** → Use **[Journey Dry run](journey-dry-run.md)**.

Still not sure, or want the full picture? Keep reading — each method is explained in detail below.

## The three validation methods {#validation-methods}

>[!BEGINTABS]

>[!TAB Journey Simulation]

**When to use:** Fast iteration during journey design, especially right before a deadline or when testing new branches or paths. It also works well as an ongoing validation method whenever creating a suitable test profile for your use case is impractical.

[Journey Simulation](simulate-journey-gs.md) validates your journey with temporary simulated users — no need to create or wait for real Adobe Experience Platform (AEP) test profiles to propagate. You can create simulated users manually, or let AI automatically generate the test events your journey needs and match them to the right simulated users, triggering the journey in seconds.

Key mechanics:

* Simulated users are not real profiles in AEP; you can also save them to the [inventory](simulate-journey.md#test-users) to reuse across future simulations instead of creating them from scratch each time.
* Exit criteria, consent policies, frequency/journey capping, opt-out/suppression, and quiet hours are not evaluated.
* Custom actions and external data source calls still make real outbound calls — they are not mocked.

>[!IMPORTANT]
>
>Simulation sends real messages to the [execution addresses](simulate-journey.md#test-users) (email, phone, push token) configured on the simulated users — for example, your own email address. It uses the same delivery pipeline as production. It does not contact real customers or update live profile data, but the messages themselves are real.

**Perfect for:** Validating a new branch (for example, two new decision-policy paths) without waiting on AEP test-profile propagation.

➡️ [Get started with journey simulation](simulate-journey-gs.md) | [Simulate your journey](simulate-journey.md)

>[!TAB Journey Test mode]

**When to use:** Manually verifying branch and message logic step by step, with real (but designated test) profiles walking through your draft journey.

[Journey Test mode](testing-the-journey.md) lets you validate a draft journey using persistent [AEP test profiles](../audience/creating-test-profiles.md). To confirm that branching logic and message delivery mechanics work as designed before any production audience touches the journey, fire events manually from the interface.

Key mechanics:

* Only profiles flagged as "test profiles" in Real-Time Customer Profile can enter a journey in Journey Test mode.
* Journey Test mode is available only for draft journeys that use a [namespace](../audience/get-started-identity.md), since it must check against AEP whether a person is a test profile.
* A maximum of 100 test profiles can enter a journey during a single test session, and events can only be fired from the interface, not from external systems via API.
* Disabling Journey Test mode removes all profiles that entered the journey and clears reporting.
* Quiet hours rules are not evaluated, so test profiles may receive messages during a configured quiet hours period. [Learn how to validate quiet hours enforcement](../conflict-prioritization/quiet-hours.md#validate)

>[!IMPORTANT]
>
>Journey Test mode sends real messages to the actual inboxes of your test profiles, using the same delivery pipeline as production. It does not contact real customers, but it is not a "dry" simulation either — make sure your test profiles use addresses you control.

**Pain point:** Test profiles are created in Adobe Experience Platform, and testing a branch requires a test profile whose data matches that branch. Creating and propagating new AEP test profiles takes time, especially for a journey with many branches. [Journey Simulation](simulate-journey-gs.md) offers a fast alternative that requires no test profiles at all. It is useful not only while you wait for profiles to propagate, but any time creating a suitable test profile for your use case is impractical.

➡️ [Test your journey](testing-the-journey.md)

>[!TAB Journey Dry run]

**When to use:** A final, production-realistic check right before you publish.

[Journey Dry run](journey-dry-run.md) is a special journey publication mode that runs your journey against real production audience and segmentation data, without contacting real customers or updating profile information. The journey activates like a live journey, and profiles flow through branches and nodes exactly as they would in production. However, [action nodes](about-journey-activities.md) such as email, mobile messages, and custom actions are bypassed.

Key mechanics:

* Uses your actual production audience, so you see real reach and targeting at scale (for example, catching a bug where an entire branch unexpectedly receives zero profiles).
* On each activation, to get metrics back faster you can disable wait activities, and to keep the journey fully siloed you can disable external data source calls.
* This is currently a **Limited Availability** feature, being rolled out globally over time.

**Perfect for:** Catching issues like mistyped condition nodes or audiences that unexpectedly do not reach a branch, right before flipping the journey live.

➡️ [Journey Dry run](journey-dry-run.md)

>[!ENDTABS]

## Which method should you use? {#decision-guide}

Start with a simple question: do you already have test profiles that fit your use case? If yes, **Journey Test mode** lets you validate step by step with them. If not — or if creating them for this particular use case is not practical — **Journey Simulation** gets you validated in seconds instead.

Beyond that choice, the answer usually comes down to one more question: *how close to production do you need this test to be?*

If you are still **iterating on journey design** — testing a new branch, working against a deadline — use **Journey Simulation**. It needs no real profiles and runs in seconds. It also remains a valid choice later in your build, whenever creating suitable test profiles for your use case is not practical. Just remember it sends real messages to the execution addresses configured on the simulated users.

If you need to **manually verify branch and message logic step by step**, and you are willing to create or reuse AEP test profiles, use **Journey Test mode**. Just remember it sends real messages to those test profiles' real inboxes.

If you are about to **publish** and want a final check of the expected volumes against your actual production audience, use **Journey Dry run**. It never contacts anyone or changes any profile data.

>[!TIP]
>
>**Not sure where to start?** Most teams use **Journey Simulation** while building, then a **Journey Dry run** right before publishing. Reach for **Journey Test mode** when you need to manually walk through branch logic with real test profiles instead of simulated ones.

## Quick comparison {#quick-comparison}

| Method | Data used | Sends real messages? | Best for |
|---|---|---|---|
| [Journey Simulation](simulate-journey-gs.md) | Temporary simulated users, manually created or auto-generated | Yes — to the execution addresses configured on the simulated users | Fast iteration on new branches or paths, without waiting on real test-profile propagation |
| [Journey Test mode](testing-the-journey.md) | Persistent AEP test profiles | Yes — to the test profiles' real inboxes, using the production delivery pipeline | Manually verifying branch/message logic step by step in a draft journey |
| [Journey Dry run](journey-dry-run.md) | Real production audience/data | No (actions bypassed) | Final pre-launch check of actual audience reach, targeting, and branch logic at real scale |

None of these methods contact real customers. Profile data is also left untouched in every case, except that Journey Test mode updates the test profiles used to run it (not real customer profiles).

## Common mistakes to avoid {#common-mistakes}

* **Assuming Journey Simulation is fully "safe."** It is the fastest way to test, but it still sends real messages to the execution address configured on each simulated user — usually your own inbox. Do not assume nothing gets sent.
* **Creating AEP test profiles when Journey Simulation would do.** If you just need to validate a new branch or decision-policy path quickly, Simulation skips the wait for test-profile propagation entirely — save Journey Test mode for when you actually need real test profiles.
* **Treating Journey Test mode as "dry."** Journey Test mode profiles receive real messages through the production delivery pipeline. Make sure your test profiles only use addresses you control.
* **Expecting Journey Dry run to catch content or delivery issues.** Dry run bypasses action nodes entirely — it validates audience reach and branch logic, not message content or delivery mechanics. Use Simulation or Journey Test mode for that.
* **Using any of these methods to validate quiet hours.** Quiet hours are not evaluated in Journey Simulation or Journey Test mode, and Journey Dry run bypasses channel actions. [Learn how to validate quiet hours enforcement](../conflict-prioritization/quiet-hours.md#validate)
* **Forgetting the namespace requirement for Journey Test mode.** Journey Test mode only works on draft journeys that use a namespace, because Journey Optimizer needs a namespace to check whether a profile is flagged as a test profile.

## Next steps {#next-steps}

* **[Get started with journey simulation](simulate-journey-gs.md)** — Run your first simulation
* **[Test your journey](testing-the-journey.md)** — Activate Journey Test mode with AEP test profiles
* **[Journey Dry run](journey-dry-run.md)** — Run a production-realistic dry run
* **[Publish your journey](publish-journey.md)** — Prerequisites and the publication process
* **[Get started with journeys](journey.md)** — Fundamentals and capabilities overview
* **[Journey Orchestration FAQ](journey-faq.md)** — Common questions answered
* **[Test, validate & approve](../../rp_landing_pages/test-landing-page.md)** — Full testing and approval landscape, including content preview, rendering/spam checks, experiments, and approval workflows

{{$include /help/_includes/do-not-localize/building-journeys/ai-augmented-choose-validation-method.md}}
