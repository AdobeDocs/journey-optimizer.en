---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page lists the Coworker skills for journeys in Adobe Journey Optimizer (compare journey versions, Journey Create, Channel Content Create, Journey Analyze, Journey Execution Timeline, Trace Journey Profile, Journey Simulation), with their use cases, sample prompts, permissions, limitations and best practices.

**Intents:**

* Compare two journey versions in Coworker Chat and review a structured diff of the changes.
* Create and configure a journey from a natural-language prompt or from an uploaded reference image with Journey Create.
* Generate, edit and regenerate channel-specific content for journeys with Channel Content Create.
* Analyze journeys with the Journey Analyze skills: fallout, audience and schedule overlap, operational insights, custom action errors, anomalies, business performance and hygiene.
* Get the end-to-end timeline of a Read Audience journey batch, or trace how profiles moved through a published journey.
* Run a quick simulation of a journey in Coworker and review its results.

**Glossary:**

* **Coworker** *(product-specific)*: brings natural-language tools into Adobe Journey Optimizer to help you create and configure journeys, generate channel-specific content, analyze performance, trace profiles through a journey, and simulate journey behavior.
* **Compare journey versions** *(product-specific)*: compares any two journey versions in Coworker Chat and returns a structured diff of added, removed, modified and moved nodes with field-level details, changed connections, journey-level property changes and roll-up counts, without opening Journey Optimizer.
* **Journey Create** *(product-specific)*: skill that builds and configures marketing journeys from conversational prompts; natural language requirements are translated into structured journey configurations.
* **Create journey from image** *(product-specific)*: Journey Create use case in which you upload a reference image into Coworker; the journey creation skill extracts an editable prompt from the image.
* **Channel Content Create** *(product-specific)*: generates, edits and manages channel-specific content for journeys using AI-powered content generation, including template selection, editing in Content Designer, and the Regenerate action.
* **Journey Analyze** *(product-specific)*: skills that analyze and optimize journeys through a natural language interface: Journey Fallout Analysis, Journey Audience Overlap Analysis, Journey Schedule Overlap Analysis, Operational insights, Journey Custom Action Error Analysis, Analyze Journey Anomalies, Business Performance Analysis and Journey Hygiene Analysis.
* **Analyze Journey Anomalies** *(product-specific)*: detects unexpected spikes, drops or flatlines in a journey's entry, exit or message-send counts compared to historical baselines, confirms a flagged change with a deterministic statistical check rather than the raw anomaly flag alone, and runs bounded, read-only diagnostics against journey-execution data to identify a likely root cause.
* **Journey Hygiene Analysis** *(product-specific)*: identifies journeys with missing or generic names, stale draft journeys (more than 30 days old, never published, not modified), stale live journeys (more than 90 days old), oversized journeys (50 or more nodes), long-existing closed journeys (more than 90 days old), and similar action and event names.
* **AI Recommendations card** *(product-specific)*: card that appears on the Journey Optimizer home page when the **Journey Anomaly Detected** or **Custom action error rate exceeded** alert is triggered; selecting it opens Coworker with the analysis and recommended next steps of Analyze Journey Anomalies or Journey Custom Action Error Analysis already prepared, without a prompt.
* **Journey Execution Timeline** *(product-specific)*: skill that returns the end-to-end timeline of a Read Audience (batch or scheduled export) journey batch: how long a batch took, when the audience export, the journey execution and the delivery started and ended, and the profile-level P95 and P99 for entry, exit or execution time. It validates the journey against the journey model before answering.
* **Trace Journey Profile** *(product-specific)*: read-only skill that returns profile-level execution data for a published journey, based on journey step events: node and branch counts, errored-profile lookup, and single-profile trace.
* **Single-profile trace** *(product-specific)*: a profile's node-by-node path through a journey, with timestamps, the attribute value evaluated at each condition node, and the exit point and reason.
* **Journey Simulation** *(product-specific)*: skill that brings AI-driven Quick Simulation into the chat interface; through Coworker, users generate simulated test data, run and manage a simulation, and review the results (step-by-step path traversal and branch outcomes).
* **Quick Simulation** *(product-specific)*: generates the minimum simulated users and event data needed so that each path is tested; a fast, automated sanity check of a journey's logic.

**Guardrails:**

* Journey Create does not currently support: advanced journey analytics, cross-journey orchestration, A/B testing configuration, InAudience expression generation, dataset lookup nodes, wave sending settings, schedule recurrence options, namespace selection for audiences, Custom Action field mapping, and complex data transformations.
* Journey Execution Timeline measures audience export latency from the creation of the export job to the first profile entry; it does not cover the processing stages after the export job is created.
* Journey Execution Timeline reports recipient-side or device-side notification receipt and display timing as unavailable instead of estimating it, because that timing is not reliably available from standard Journey Optimizer datasets.
* Journey Execution Timeline is read-only and cannot change journey configuration.
* Trace Journey Profile is read-only: it does not export lists or edit journeys.
* Journey Simulation currently only supports the Quick Simulation flow and does not fully replace the Journey Optimizer manual simulation experience. In Quick Simulation, users cannot choose an existing saved simulated user for a run, edit a simulated user before rerunning a simulation, create, browse, update or delete persistent simulated users through chat, or target a specific path or custom test case.

**Prerequisites and permissions:**

* Journey Create, to fully use its features: **Manage Journeys** (create new journeys directly in Coworker), **View Journey Events, Data Sources and Actions** (lets Coworker search through Journey Events and Custom Actions), **View Segments** (lets Coworker search for audience segments when creating a journey), **Manage Segments** (create new audiences directly in Coworker).
* Journey Analyze: available for all customers who have access to Coworker; to fully use its features: **View Journeys** (view insights into the journey directly in Coworker), **Manage Journeys** (create new journeys directly in Coworker), **View Segments** (view insights into the audiences directly in Coworker), **Manage Segments** (create new audiences directly in Coworker).
* Channel Content Create: available for all customers in Limited Availability; contact your Adobe representative to gain access.
* AI Recommendations: available in Limited Availability for a set of organizations; contact your Adobe representative to request access.

**Applicability:**

* Journey Execution Timeline applies to Read Audience journeys only. For any other journey type, the skill stops and does not approximate a result.
* Trace Journey Profile applies to published journeys only. It does not apply to journeys that were never published (draft-only) or to B2B journeys.

**Terminology:**

* Canonical name: Coworker. Coworker Chat is the Coworker chat capability (alongside Campaigns and Projects) where journey versions are compared; it is not a synonym of Coworker.
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer.
* Canonical name: Mobile message — variants: SMS (the page says "SMS content" in one video description).
* "Journey Skills": the page uses it for the Journey Analyze skills ("Journey Skills enable Journey Optimizer users to analyze and optimize journeys") and also in Journey Create ("expressions that Journey Skills create").
* Do not confuse: "Quick Simulation" (Journey Simulation in Coworker) ≠ "manual simulation experience in Journey Optimizer" (granular control over simulated users and scenarios).
* Do not confuse: "Journey Execution Timeline" (batch-level timeline and profile-level P95 and P99 of a Read Audience journey) ≠ "Journey Fallout Analysis" (per-node timing, per-node P95 and P99, and drop-off). Volume and count anomalies belong to Analyze Journey Anomalies, custom action errors and latency to Journey Custom Action Error Analysis, and audience and schedule conflicts to Journey Audience Overlap Analysis and Journey Schedule Overlap Analysis.
* Do not confuse: "Trace Journey Profile" (profile-level execution data) ≠ "Journey Analyze" (fallout analysis, volume anomalies, custom action error trends).

**FAQ:**

* **Can I compare journey versions without opening Journey Optimizer?** Yes. Compare any two journey versions in Coworker Chat to review added, removed, modified and moved nodes, changed connections, journey-level property changes and roll-up counts.
* **How do I use a custom action in a Journey Create prompt?** Specify that you are using a custom action along with the exact name of the custom action.
* **Do the Journey Analyze skills always need a prompt?** No. Analyze Journey Anomalies and Journey Custom Action Error Analysis can also run without a prompt, from the AI Recommendations card that appears when the **Journey Anomaly Detected** or **Custom action error rate exceeded** alert is triggered.
* **What happens if I ask Journey Execution Timeline about a journey that is not a Read Audience journey?** The skill stops instead of approximating a result.
* **Can Trace Journey Profile export lists or edit journeys?** No. It is read-only.
* **Can I choose an existing simulated user in Journey Simulation?** No. Quick Simulation generates the simulated users; for granular control over simulated users and scenarios, use the manual simulation experience in Journey Optimizer.

**Examples:**

* Compare journey versions: "What changed between version 1.0 and 2.0 of the 'Welcome Series' journey?"
* Journey Create, event-triggered: "Create a journey that starts when a user enters my store location. Send a push notification to welcome users to the store. Wait 2 days and check to see if the user has a valid email address. If the user has a valid email address, send an email survey to ask about their store experience. If the user does not have a valid email address, send a push notification to prompt for registration."
* Journey Create with custom actions: "When a user enters my store location send a welcome message using custom action ExternalPush. Wait 2 days and then send a follow up message using custom action ExternalEmail with a survey on their visit."
* Journey Create, audience qualification: "Build a win-back journey that starts when a profile exits the Active Customers audience."
* Channel Content Create: "Regenerate the push notification content with a more casual tone."
* Journey Analyze, fallout: "Perform a fallout analysis for journey Fourth of July Campaign."
* Journey Analyze, hygiene: "Show me stale draft journeys."
* Journey Execution Timeline: "Which batch of [Journey Name] took longest, and which stage caused the delay?"
* Trace Journey Profile: "Which profiles errored in [Journey Name] in the last 7 days, at which node, and why?"
* Journey Simulation: "Simulate my onboarding journey"

**Best practices:**

* Journey Create prompts: be specific about journey goals, target audience, desired actions, channels, timing and conditions; indicate wait periods and when the journey should start; explain the criteria for each branch path; specify the channels (push, email, mobile message); provide the start date and time for scheduled journeys.
* Journey Create: make sure to check and validate any expressions that Journey Skills create, to ensure that the correct fields and values are used.
* Journey Create setup: define clear objectives, ensure your target audiences are already created and properly segmented, have your messaging strategy defined before journey creation, and design journey flows that respect customer preferences and avoid over-communication.
* Channel Content Create prompts: provide the content type, tone, target audience and key messaging; indicate the channel (email, push, mobile message); specify the tone (friendly, formal, casual, urgent); use the regenerate action to refine content until it meets your requirements.
* Journey Analyze prompts: use clear and concise prompts (for example "List all journeys created in the last month." instead of "What are my journeys?"); integrate insights from Audience and Data Insights capabilities; use fallout and overlap analysis to iteratively refine journey design and scheduling.
* Journey Analyze setup: establish clear goals before analyzing journeys, schedule regular reviews of journey performance, and ensure audience segmentation is balanced to avoid fatigue.
* Journey Simulation: use Quick Simulation for a fast, automated sanity check of a journey's logic.

**Related pages:**

* For an overview of Coworker skills across Journeys, Loyalty, Content Management, and Decisioning: [Coworker skills for Journey Optimizer](/help/using/start/ai-features.md)
* To manage journey versions: [Journey versions](/help/using/building-journeys/publish-journey.md)
* To learn about the AI Recommendations card: [Learn more about AI Recommendations](/help/using/start/user-interface.md)
* For granular control over simulated users and scenarios: [manual simulation experience in Journey Optimizer](/help/using/building-journeys/simulate-journey-gs.md)

**Personas:**

* **marketer:** Can create a journey with Journey Create from a natural-language prompt or an uploaded reference image, including event-triggered, audience-targeted and conditional journey flows. The page states that Journey Create does not currently support A/B testing configuration, wave sending settings or schedule recurrence options. Where: "Journey Create".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Describe your journey requirements in a conversational prompt to create a journey with Journey Create.
* **Success check:** Your natural language requirements are translated into structured journey configurations.
* **Previous:** For an overview of Coworker skills across Journeys, Loyalty, Content Management, and Decisioning in Journey Optimizer: [Coworker skills for Journey Optimizer](/help/using/start/ai-features.md)
* **Next:** For granular control over simulated users and scenarios: [manual simulation experience in Journey Optimizer](/help/using/building-journeys/simulate-journey-gs.md)

+++

<!-- ai-section-version: 1 | source-hash: c60d16eb -->
