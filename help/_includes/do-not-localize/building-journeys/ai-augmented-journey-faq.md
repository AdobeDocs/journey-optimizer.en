---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page answers frequently asked questions about Journey Orchestration in Adobe Journey Optimizer, from journey and audience types to building, testing, publishing, monitoring and troubleshooting journeys, with best practices and key limitations.

**Intents:**

* Choose between a unitary journey and a read audience journey, and between journeys and the action, API-triggered and orchestrated campaign types.
* Check which audience types are supported in Read Audience journeys, Audience Qualification journeys and Condition activities.
* Build common journeys such as a cart abandonment journey, a resend with a Reaction event and a timeout, or a business event journey triggered when inventory is low.
* Test a journey with Journey Simulation, Test mode or Dry run mode before publishing it.
* Create a new version of a published journey, close it to new entrances, stop it or pause it.
* Troubleshoot why a profile did not enter a journey or why messages are not being sent in a journey.

**Glossary:**

* **Journey:** A multi-step orchestration that allows you to design and execute real-time customer experiences across multiple channels; journeys combine events, orchestration activities, actions, and messages. *(product-specific)*
* **Unitary journeys:** Journeys triggered individually by an event (for example a purchase or an app sign-in); profiles enter the journey one at a time when the event occurs. *(product-specific)*
* **Read Audience journeys:** Journeys that start with an audience from Adobe Experience Platform and send messages in batch to all profiles in that audience. *(product-specific)*
* **Audience Qualification journeys:** Journeys triggered when profiles qualify for (or exit from) a specific audience segment; profiles enter the journey as they meet the audience criteria. *(product-specific)*
* **Business event journeys:** Journeys triggered by business events (for example stock updates or weather alerts) that affect multiple profiles simultaneously. *(product-specific)*
* **Streaming audiences:** Audiences that evaluate in real-time as profile data changes, with continuous evaluation when profile attributes or events match segment criteria.
* **Batch audiences:** Audiences evaluated on a scheduled basis and processed in batch jobs.
* **Upload audiences (Custom upload):** Audiences created by uploading CSV files with profile identifiers; a static list updated only when new files are uploaded.
* **Federated Audience Composition (FAC) audiences:** Audiences created using federated data, allowing you to query and compose audiences from external data warehouses without copying data into Adobe Experience Platform; the static composition is updated when the federated audience composition is executed. *(product-specific)*
* **Journey Fragments:** Reusable sets of journey nodes that you build once and insert into any journey across your sandbox, available as an orchestration activity in the journey canvas. *(product-specific)*
* **Jump activity:** Allows you to transition profiles from one journey to another; when a profile reaches a Jump activity, they exit the current journey and enter the target journey at its starting point. *(product-specific)*
* **Journey Simulation:** A testing method that validates your journey with temporary simulated users, manually created or auto-generated, with no need to create or wait for real test profiles.
* **Test mode:** A testing method that walks real (but designated test) profiles through the journey step by step, to verify logic, conditions, and actions before going live.
* **Dry run mode:** A testing method that executes your journey using real production data without contacting actual customers or updating profile information.
* **Journey step events:** Automatically generated datasets that capture detailed information about every step a profile takes in a journey, including entry and exit events, action execution, journey transitions, and errors and timeouts.
* **Namespace:** An identity type (for example email, ECID, phone number) that determines how profiles are identified in the journey; it defines which identifier is used to match profiles and affects journey entry and re-entrance behavior.
* **Merge policies:** Determine how Adobe Experience Platform combines data from multiple sources to create a unified profile view; they define rules for data prioritization and identity stitching when profile fragments exist across different datasets.
* **Journey capping:** Allows you to control how profiles interact with journeys: entry capping limits the number of times a profile can enter journeys within a specified time period, and concurrency capping limits the number of journeys a profile can be in simultaneously. *(product-specific)*
* **Send-Time Optimization (STO):** Uses AI to predict the best time to send a message to each individual profile; STO analyzes historical engagement patterns to determine when each recipient is most likely to interact with your message. *(product-specific)*

**Guardrails:**

* Journeys are limited to a maximum of 50 activities (hard limit).
* Journey Fragments support a maximum of 20 nodes (hard limit) and 200 active fragments per sandbox (hard limit).
* Only Active fragments can be inserted into a journey.
* Jump activities are not allowed inside a Journey Fragment.
* Inserting a Journey Fragment creates a static copy of its nodes: updates to the original fragment are not propagated to journeys that already use it.
* Reaction events must be placed immediately after channel actions; do not place Wait activities between the channel action and the Reaction activity.
* A Live journey cannot be edited: to make changes, create a new version of the journey.
* Upload audiences (Custom upload) and Federated Audience Composition (FAC) audiences are not supported in Audience Qualification journeys.
* Batch audiences have limited support in Audience Qualification journeys.
* Customer Journey Analytics (CJA) audiences are not directly supported in journeys; as a workaround, wrapping a CJA audience in a segmentation rule creates a batch UPS (Unified Profile Service) audience that references the CJA audience, making it available for use in journeys as a batch audience type.
* The journey namespace must be consistent across events, audiences, and profile data.
* The audience identity namespace must match the journey's namespace for proper profile identification.
* For upload audiences (Custom upload), profiles must exist in Adobe Experience Platform.
* For upload audiences (Custom upload), CSV file size limits apply.
* For streaming audiences, the maximum audience size depends on your Journey Optimizer license.
* Streaming audience evaluation latency is typically under 5 minutes.
* Batch audience evaluation occurs once per day (default) or at a configured schedule; profiles may not reflect real-time changes until the next evaluation.
* Time-to-live: maximum journey duration (for example 91 days).

**Prerequisites and permissions:**

* Federated Audience Composition (FAC) audiences require the Federated Audience Composition add-on.
* For event-triggered journeys, configure events to define when profiles should enter the journey.
* For audience-based journeys, create audiences in Adobe Experience Platform.
* For data enrichment, set up data sources to retrieve additional information.
* For third-party integrations, configure custom actions if using external systems.

**Terminology:**

* Canonical name: Customer Journey Analytics — Acronym: CJA
* Canonical name: Federated Audience Composition — Acronym: FAC
* Canonical name: Unified Profile Service — Acronym: UPS
* Canonical name: Send-Time Optimization — Acronym: STO
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Experience Platform
* Canonical name: Time-to-live — Acronym: TTL
* Synonyms: "Dry run mode" = "Dry run"
* Synonyms: "Upload audiences" = "custom upload audiences"
* Do not confuse: "Close to new entrances" ≠ "Stop" — with Close to new entrances, new profiles cannot enter the journey and profiles already in the journey continue and complete their path; Stop immediately ends the journey for all profiles, and all profiles currently in the journey are exited.
* Do not confuse: "Journey Fragments" ≠ "Jump activity" — the Jump activity redirects profiles to another live journey at runtime; Journey Fragments copy nodes into the current journey at design time (a build-time reuse mechanism, not a runtime routing mechanism).
* Do not confuse: "Condition activity" ≠ "Wait activity" — a Condition activity creates different paths based on logic (if/then); a Wait activity pauses the journey for a period of time.

**FAQ:**

* **How do I choose between a unitary journey and a read audience journey?** Use unitary journeys when you need to react to individual customer actions in real-time (for example cart abandonment or new member onboarding), when each customer should progress at their own pace, and when you want to trigger based on specific events. Use read audience journeys when you are sending batch communications to a group (for example a monthly newsletter), when all customers should receive the message around the same time, and when you are targeting a pre-defined audience segment.
* **How do I test my journey before publishing it?** First select Validate in the journey header, resolve any errors in the Alerts panel and validate again before continuing; if you edit the journey, validate it again before testing or publishing. After configuration validation passes, choose from three testing methods: Journey Simulation, Test mode, and Dry run mode.
* **Can I modify a journey that is already published?** No. A Live journey cannot be edited. To make changes, create a new version by duplicating the published journey to create a draft version; publishing the new version automatically closes the previous version and activates the new one. Profiles already in the journey will complete the original version, while new profiles will enter the new version.
* **How do I stop a journey?** Close to new entrances stops new profiles from entering while allowing existing profiles to complete their journey; Stop immediately ends the journey and exits all profiles currently in it; Pause temporarily halts the journey so that you can resume it later.
* **Can profiles enter the same journey multiple times?** Yes, depending on the re-entrance settings: Allow re-entrance (profiles can enter the journey multiple times after completing it), Re-entrance wait period (a minimum time between journey entries, for example 7 days), Force re-entrance on event (a new journey instance even if the profile is already in the journey), and Supplemental identifier (re-entry for different entities, such as different orders, bookings, or transactions, even while the profile is already in the journey).
* **What are merge policies and how do they affect journeys?** Journeys use the merge policy associated with the audience or event to determine which profile data is available: in Read audience or audience qualification journeys, the merge policy from the audience is used; in Unitary event journeys, the default merge policy is used; in Business event journeys, the merge policy from the targeted audience in the following Read audience activity is used. The merge policy affects which attributes are accessible in journey conditions, personalization, and actions.

**Troubleshooting:**

* **A profile did not enter the journey:** Common reasons are: the triggering event was not sent or properly configured (event not received); the profile does not qualify for the entry audience (audience criteria not met); the profile recently completed the journey and re-entrance is blocked (re-entrance rules); the journey is in draft status (journey not published); the journey namespace does not match the profile identity (invalid namespace); the journey is no longer accepting new entrances (journey closed).
* **Streaming audience qualification timing:** For journeys using Audience Qualification with streaming audiences, profiles may not enter if they were already in the audience before the journey was published; they can also be delayed if the journey has not completed its activation period (up to 10 minutes after publishing).
* **Messages are not being sent in the journey:** Consent issues (recipients have not opted in: check consent policies and opt-in status); suppression list (email addresses are on the suppression list: review the suppression list for bounces or complaints); invalid contact information (missing or malformed email addresses or phone numbers: validate profile data quality); journey not published (the journey is still in draft mode: publish the journey to activate it); channel configuration issue (the Email or Mobile message configuration is incorrect: verify channel configurations and authentication).
* **A journey is not working as expected:** Common issues are incorrectly configured events or audiences, missing data source connections, invalid expressions in conditions or personalization, and timeout settings that are too short.

**Examples:**

* **Resend a message that is not opened or clicked (Reaction event with a Timeout):** Add a Reaction event immediately after the channel action, configure a timeout period (for example 3 days) on it to listen for email opens or clicks, and create two paths: if opened or clicked, continue with next steps or end the journey; on the timeout path (not opened or clicked), send a reminder email with a different subject line.
* **Cart abandonment journey (event-triggered journey):** A "Cart Abandoned" event, an optional initial message, and a Reaction event placed immediately after the channel action and configured to listen for a Purchase event, with a timeout (for example 1-2 hours); if the Purchase event occurs, end the journey or continue with a post-purchase flow; on the timeout path (no purchase), send an abandonment reminder email with cart contents.
* **Low inventory (business event journey):** Configure a business event triggered by your inventory system when stock falls below a threshold, choose the profiles to notify (for example customers who viewed the product or subscribers to restock alerts), and send a notification email or push.

**Best practices:**

* Use journeys for complex, event-triggered engagement with advanced orchestration, action campaigns for scheduled, audience-based communications, API-triggered campaigns for programmatic triggering from external systems, and orchestrated campaigns for multi-step communications with campaign-specific requirements.
* To use data from external systems, calling external APIs through custom actions is the recommended approach for real-time interactions with external systems; configuring external data sources is less recommended than custom actions and dataset lookup.
* It is recommended to keep journeys simpler for better maintainability and performance; if a journey is becoming complex, consider options such as breaking it into multiple journeys using the Jump activity or extracting repeated logic into Journey Fragments.
* For Audience Qualification journeys, streaming audiences are recommended; batch audiences have delayed qualification detection.
* Limit the number of resends to avoid appearing spammy (typically 1-2 reminders maximum).
* Always test journeys before publishing to ensure they work as expected and to identify any issues early.
* Use re-entrance rules to prevent message fatigue and ensure appropriate pacing; consider supplemental identifiers for transactional journeys where profiles need to enter multiple times for different transactions.

**Related pages:**

* To get started with journeys: [Get started with journeys](/help/using/building-journeys/journey.md)
* To build a first journey step by step: [Create your first journey](/help/using/building-journeys/journey-gs.md)
* For journey types: [journey types](/help/using/building-journeys/entry-management.md)
* For journey validation and publishing: [publishing journeys](/help/using/building-journeys/publish-journey.md)
* For a full comparison of testing methods: [Choose a validation method](/help/using/building-journeys/choose-validation-method.md)
* For closing or stopping a journey: [ending journeys](/help/using/building-journeys/end-journey.md)
* For Journey Fragments: [Journey Fragments](/help/using/building-journeys/journey-fragments.md)
* For the Jump activity: [the Jump activity](/help/using/building-journeys/jump.md)
* For Reaction events: [Reaction events](/help/using/building-journeys/reaction-events.md)
* For re-entrance with supplemental identifiers: [supplemental identifiers](/help/using/building-journeys/supplemental-identifier.md)
* For Audience Qualification entry timing with streaming audiences: [streaming audience qualification timing considerations](/help/using/building-journeys/audience-qualification-events.md)
* For upload audiences: [custom upload audiences](/help/using/audience/custom-upload.md)
* For federated audiences: [Federated Audience Composition](/help/using/audience/federated-audience-composition.md)
* For merge policies: [merge policies](/help/using/audience/get-started-profiles.md)
* For identity namespaces: [identity namespaces](/help/using/audience/get-started-identity.md)
* For external systems and APIs: [custom actions](/help/using/building-journeys/using-custom-actions.md)
* For data stored in Experience Platform datasets: [dataset lookup](/help/using/building-journeys/dataset-lookup.md)
* For journey monitoring and reports: [journey reporting](/help/using/building-journeys/report-journey.md)
* For journey step events: [journey step events](/help/using/reports/sharing-overview.md)
* For troubleshooting: [troubleshooting journeys](/help/using/building-journeys/troubleshooting.md)
* For journey capping: [journey capping](/help/using/conflict-prioritization/journey-capping.md)
* For the complete list of limits: [guardrails and limitations](/help/using/start/guardrails.md)
* For journey use cases: [Journey use cases](/help/using/building-journeys/jo-use-cases.md)

**Personas:**

* **marketer:** Can create a journey, drag and drop activities from the palette into the canvas, and add Condition, Wait and Update Profile activities. Can add a Reaction event with a timeout and send a reminder email on the timeout path. Can select Validate, resolve any errors in the Alerts panel, and test the journey with Journey Simulation, Test mode or Dry run mode. Can close a journey to new entrances, stop it or pause it. The page states that journeys are limited to a maximum of 50 activities, and that Reaction events must be placed immediately after channel actions. Where: "Building journeys".

**Onboarding:**

* **Level:** Beginner, Intermediate
* **First minimal step:** Navigate to the Journeys menu and select Create Journey.
* **Success check:** The journey becomes Live and ready to accept new profiles, and the Journey Live Report shows the number of profiles currently in the journey.
* **Previous:** Before building a journey, to configure events, data sources and custom actions: [journey configuration](/help/using/configuration/about-data-sources-events-actions.md)
* **Next:** To build a first journey step by step: [Create your first journey](/help/using/building-journeys/journey-gs.md); For a full comparison of the journey testing methods: [Choose a validation method](/help/using/building-journeys/choose-validation-method.md)

+++

<!-- ai-section-version: 1 | source-hash: 75c9a01b -->
