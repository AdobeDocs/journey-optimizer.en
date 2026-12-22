---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page lists the system, journey, audience, channel, content, decisioning and orchestration guardrails and limitations of Adobe Journey Optimizer, so you can plan deployments that scale without hitting failures.

**Intents:**

* Check the numeric limits that apply to journeys, events, custom actions and journey activities before publishing.
* Understand the journey payload size validation and its warning and error thresholds.
* Know which limitations the Select license package adds to unitary journeys.
* Plan Read Audience journeys within the concurrency and throughput limits.
* Keep email message content, content types and fragments within their size limits.
* Find the page that lists the specific guardrails of a feature (Jump, Journey Pause, Journey Dry run, Journey Fragments, wave sending, simulation, subdomains, Decisioning, Campaign Orchestration).

**Glossary:**

* **Journey instance** *(product-specific)*: the runtime data of a profile as it progresses through the journey. All data gathered as part of the journey execution (incoming event data, profile information retrieved from Adobe Experience Platform, custom action responses) is stored in it.
* **Journey payload** *(product-specific)*: the serialized journey definition, validated when you save or publish a journey. It includes the configuration of journey activities; referenced entities, such as email content, are not included.
* **Unitary journeys** *(product-specific)*: journeys starting with an event or an audience qualification.
* **Technical events** *(product-specific)*: events emitted by journeys: resume events, wait node completion events, and quiet hours based events.
* **Select** *(product-specific)*: a Journey Optimizer license package.
* **Global journey timeout** *(product-specific)*: a timeout, in addition to the timeout used in journey activities, that stops the progress of individuals in the journey. It is not displayed in the interface.
* **Pseudonymous profiles**: profiles that are not authenticated or not known yet because they have not been engaged before on other channels, for example when targeting all visitors or audiences based on temporary IDs like ECID.
* **Reaction event** *(product-specific)*: a built-in event that allows you to react to out-of-the-box actions.

**Guardrails:**

* **Supported browsers:** the interface is designed to work optimally in the latest version of Google Chrome. You might have trouble using certain features on older versions or other browsers.
* **Datasets TTL:** Journey Optimizer system-generated datasets have a time-to-live (TTL) guardrail of **90 days** for data in the profile store and **13 months** for data in the data lake.
* **General journeys:**
  * The number of activities in a journey is limited to **50** (hard limit). The activity limit cannot be increased. As journeys near this limit, editing and publishing performance may degrade, and save or validation failures can occur.
  * The number of live, closed, paused, and dry run journeys that can be active at one time is limited to **200** in production sandboxes and **100** in development sandboxes (hard limit, enforced when you publish a journey). Closed journeys are counted only if they are created after this guardrail is rolled out. For publication-time guardrails, organizations that already exceed a limit when the guardrail is introduced receive an exception; existing journeys are not impacted.
  * A rule set with journey capping rules can be applied to a maximum of **10** live journeys (hard limit, enforced when you publish a journey).
  * An audience qualification activity may take up to **10 minutes** to be active and listen to profiles entering or exiting the audience.
  * A journey instance for a profile has a maximum size of **1 MB** (hard limit). When the limit is reached, the profile is in error status and is excluded from the journey.
  * Any event that starts or enters a journey, including business events and unitary events, has its payload limited to a maximum of **64 KB of uncompressed, minified JSON** (hard limit). Events exceeding this size are dropped and do not trigger the journey.
  * For each profile and journey version, the journey runtime keeps an internal queue of up to **10 pending events** while one is being processed (hard limit).
  * The global journey timeout stops the progress of individuals **91 days** after they enter (hard limit: it cannot be changed).
* **Journey payload size:**
  * Default maximum journey payload size: **2 MB** (2,000,000 bytes) (default). This is the maximum journey version payload that you can submit. Some organizations may have custom limits configured by Adobe.
  * Warning threshold: 90% of the maximum limit. The journey saves and publishes with a warning.
  * Error threshold: 100% of the maximum limit (hard limit). Save or publish is blocked.
  * Final processed payload size: **4 MB**. Journey Optimizer adds system-generated processing fields to the payload internally.
  * The payload size is measured in bytes and is not determined by the number of activities alone. There is no fixed size-per-activity value.
* **Select license package (unitary journeys):**
  * Only one action activity is allowed (`ERR_PKG_SELECT_8`).
  * Condition activities cannot be used (`ERR_PKG_SELECT_7`).
  * Wait activities cannot be added (`ERR_PKG_SELECT_6`).
  * Timeout and error transitions of an action must point directly to an end node (`ERR_PKG_SELECT_2`).
* **Journey versions:**
  * A journey starting with an event activity in v1 cannot start with something else than an event in further versions.
  * A journey starting with an **Audience Qualification** activity in v1 must always start with an **Audience Qualification** in further versions. The audience and namespace chosen in that first activity cannot be changed in new versions.
  * The reentrance rule must be the same in all journey versions.
  * A journey starting with a **Read Audience** cannot start with another event in next versions.
  * You cannot create a new version of a read audience journey with incremental read; you must duplicate the journey.
* **Profile creation:** the Service Level Target (SLT) in terms of latency is < 1 min from ingestion to Unified Profile for 95th percentile of requests, at a volume of **20K Requests per second (RPS)**.
* **Events:**
  * Peak volume of **5,000 events per second** for each of three independent lanes, at an organization level across all sandboxes: **Profile & Organisational events**, **Technical events for Unitary journeys**, and **Technical events for Read Audience based journeys**. The quota of a lane is not shared with the other lanes.
  * Event-triggered journeys may take up to **5 minutes** to process the first action in the journey.
  * For system-generated events, the streaming data used to initiate a customer journey must be configured within Journey Optimizer first to get a unique orchestration ID, which must be appended to the streaming payload coming into Adobe Experience Platform.
  * Business events cannot be used in conjunction with unitary events or audience qualification activities.
  * A single event can be referenced by a maximum of **25** journeys at any one time, across all live, closed, paused, test mode, and dry run journeys (hard limit). When this limit is reached, publishing any additional journey that uses that event is blocked.
  * A single XDM schema can be referenced by a maximum of **100** events across all live, closed, paused, test mode, and dry run journeys at one time (hard limit). When this limit is reached, publishing any journey with an event node that references that schema is blocked.
  * In unitary journeys, profile reentrance is temporarily blocked by default for **5 minutes** (default), to prevent journeys from being erroneously triggered multiple times for the same event.
  * Events must be streamed to Data Collection Core Service (DCCS) to trigger a journey. Events ingested in batch, events inserted via **Query Service**, or events from internal Journey Optimizer datasets (Message Feedback, Email Tracking, etc.) cannot be used to trigger a journey. For use cases where you cannot get streamed events, you must build an audience based on those events and use the **Read Audience** activity instead. Audience qualification can technically be used, but is not recommended, as it can cause downstream challenges based on the actions used.
* **Data sources:** external data sources must be usable via REST API, support JSON and be able to handle the volume of requests. Internal Adobe addresses (`.adobe.*`) are not allowed in URLs and APIs.
* **General actions:**
  * Three retries are systematically performed in case of an error, for all HTTP errors except HTTP 401, 403 and 404. You cannot adjust the number of retries according to the error message received.
  * To react to a message sent via a custom action, you must configure a dedicated event.
  * You cannot place two actions in parallel; you must add them one after the other.
  * A profile cannot be present multiple times in the same journey, at the same time, for all active versions of the journey. If reentrance is enabled, a profile can reenter a journey only after fully exiting the previous instance of the journey.
* **Custom actions:**
  * A capping limit of **300,000 calls over one minute** is defined for all custom actions, per host and per sandbox (default). It is enforced as a sliding window per sandbox and per endpoint for endpoints with response times less than 0.75 seconds.
  * For endpoints with response times greater than 0.75 seconds, a separate limit of **150,000 calls per 30 seconds** (also a sliding window) applies.
  * Any endpoint targeted by a custom action must support at least **200 TPS**. A throttling configuration cannot go below 200 TPS. Depending on your expected throughput, a high response time could impact the actual throughput.
  * The custom action URL does not support dynamic parameters. IP addresses are not allowed in URLs (use hostnames instead), and internal Adobe addresses (`.adobe.*`) are not allowed in URLs and APIs.
  * POST, PUT and GET call methods are supported. Custom actions support JSON format only when using request or response payloads.
  * The name of the query parameter or header must not start with "." or "$".
  * Built-in custom actions cannot be removed.
* **Expression editor:**
  * Experience event field groups cannot be used in journeys starting with a Read audience, an Audience qualification or a business event activity. You must create a new audience and use an `inaudience` condition in the journey.
  * `timeSeriesEvents` attributes cannot be used in the expression editor. To access Experience Events at a profile level, create a new field group based on an `XDM ExperienceEvent` schema.
* **Audience Qualification activity:**
  * It cannot be used with Adobe Campaign activities.
  * Supplemental identifiers are not supported for Audience qualification journeys.
  * A sandbox can include a maximum of **300** Audience Qualification activities across all live, closed, paused, test mode, and dry run journeys (hard limit). The limit also applies to Audience Qualification activities used as exit criteria; those used as the first activity in closed journeys are excluded. When the limit is reached, publishing journeys with additional Audience Qualification activities is blocked.
* **Campaign activities (Campaign v7/v8 and Campaign Standard):**
  * Adobe Campaign activities cannot be used with a Read audience, or an Audience qualification activity.
  * Campaign Standard activities cannot be used with an Action activity with the Card, Code-based Experience, Email, Push, Mobile messages, In-app messages or Web channel selected.
  * Campaign v7/v8 activities can be used alongside native channels in the same journey.
* **In-app messages in journeys (an Action activity with the In-app message channel selected):**
  * Personalization can only contain profile attributes.
  * It cannot be used with Campaign Standard activities.
  * In-app display is tied to the journey lifespan: when the journey ends for a profile, all In-app messages within that journey cease to be displayed for that profile. It is not possible to stop an In-app message directly from a journey activity; you must end the entire journey.
  * In test mode, the In-app display depends on the journey lifespan.
  * Reaction activities cannot be used to react to an In-app open or click.
  * An activation delay may happen between the moment a user profile reaches the activity in the canvas and the time they start seeing that In-app message.
  * In-app message content size is limited to **2 MB**. Including large images can hinder the publishing process.
* **Read Audience activity:**
  * Streamed audiences are always up-to-date, but batch audiences are not calculated at retrieval time: they are only evaluated every day at the daily batch evaluation time.
  * At journey entry, profiles use attribute values from the batch audience snapshot. When a profile reaches a **Wait** activity, the journey automatically refreshes profile attributes from Unified Profile Service (UPS), so profile attributes may change during journey execution.
  * It cannot be used with Adobe Campaign activities. It can only be used as a first activity in a journey, or after a business event activity. A journey can only have one **Read Audience** activity, and it can target only one audience per journey; if multiple audiences are required, merge them into a single audience first.
  * Each organization can run up to **five** **Read Audience** instances concurrently (scheduled or business-event triggered), across all sandboxes and journeys (hard limit).
  * Sandbox throughput: a maximum of **20,000 profiles per second** per sandbox, shared across all **Read Audience** activities (hard limit). Individual activities can be configured from **500 to 20,000 profiles per second**. If sandbox limits are reached, jobs may be queued.
  * Organization throughput: a maximum of **40,000 profiles per second** across all sandboxes in your organization (hard limit). If the organization limit is reached, jobs may be queued.
  * Job processing timeout: **Read Audience** jobs that cannot be processed within **12 hours** are automatically cleaned up and do not execute.
  * Retries are applied by default on audience-triggered journeys while retrieving the export job: if an error occurs during export job creation, retries are made every 10 minutes, for a maximum of **1 hour**. After that, the journey is considered failed; it can therefore be executed up to 1 hour after the scheduled time.
  * For journeys using supplemental IDs, the reading rate of the **Read Audience** activity for each journey instance is limited to a maximum of **500 profiles per second** (hard limit).
* **Limits summarized from feature pages:** Content decision activity: a 48-hour delay before updated consent policies take effect in decision policies. Journey Pause: a maximum pause duration of **14 days** (hard limit) and a **10-million-profile cap** across all paused journeys in your organization. Journey Dry run: counts toward engageable profile and live journey quotas. Journey Fragments: a maximum of **20 nodes per fragment** (hard limit) and **200 active fragments per sandbox**. Send using waves: a 2–10 wave range and a **30-minute minimum interval** between waves.
* **Audiences and profiles:**
  * You can publish up to **50 audience compositions** in a given sandbox. Compositions created with Federated audience composition are not counted. If you have reached this threshold, you need to delete a composition to free up space and publish a new one.
  * When ingesting data, emails are case-sensitive, so duplicate profiles may be created and used when targeting the corresponding recipient in journeys and campaigns.
* **Email:**
  * You cannot use the same sending domain to send out email messages from Adobe Journey Optimizer and from another product, such as Adobe Campaign or Adobe Marketo Engage.
  * When designing email messages, the system displays alerts for warnings (recommendations and best practices) and errors (blocking issues that prevent testing or activation).
  * When publishing journeys that contain email messages, the total message content size must not exceed **2 MB** after backend processing (hard limit). During publication, the system patches links and images and applies transformations, which increases the payload size beyond the authored content size.
* **Mobile messages:**
  * Media files for MMS can be included through a supported URL; ensure that the media file is uploaded separately.
  * Message feedback syncing is not currently available for MMS.
  * Consent management operates at the Mobile channel level for MMS.
* **Inbound channels:**
  * Peak volume of **5,000 inbound requests per second**, for all inbound requests from any supported inbound channel (web, In-app, code-based experiences, content cards).
  * Maximum of **500 active inbound actions** at any moment in time (hard limit). Inbound actions are counted if they are part of a live campaign or if they are a node used in a live journey. Once you reach this number, you need to deactivate older campaigns or journeys that are using inbound actions before being able to launch new ones.
  * An inbound message request supports a maximum of **10 lookups** of any kind, including external data and dataset lookups (hard limit). Each lookup call counts, including repeated calls to the same endpoint and calls inside an `#each` loop (once per iteration). Reading several attributes from the result of one lookup does not add lookups.
  * Targeting pseudonymous profiles increases your total engageable profile count, which may have cost implications if the contractual number of engageable profiles you purchased is exceeded.
* **Transactional messages:** peak volume of **500 transactional messages per second** in campaigns.
* **Content authoring:** recommended size limits per content type: Template **1200 KB**, Fragment **700 KB**, Message **1200 KB**, Landing page **1000 KB** (recommended). A warning is surfaced when a content variant exceeds its recommended threshold; it does not block saving or publishing. The exception is a landing page HTML template larger than **1 MB**, which is rejected during validation (hard limit).
* **Landing pages:** only one **Form** component can be used in a single primary page; the **Form** component cannot be used in subpages; you cannot add a preheader to a landing page; you cannot select the **Code your own** option when designing a landing primary page.
* **Fragments:**
  * Fragments cannot exceed **700 KB**.
  * Fragment count limits, validated during authoring: up to **60** unique fragments per content variant (warning at 45, publishing blocked at 60) and up to **120** unique fragments across all variants of a single message (warning at 90, publishing blocked at 120) (hard limit). Only fragments (including AEM fragments) referenced directly are counted; nested fragments are not counted separately.
  * To use a fragment in a journey or campaign, it must be in the **Live** status.
  * A fragment cannot reference itself. Contextual attributes are not supported within fragments.
  * Visual fragments are not cross-compatible between the Use Themes and Manual Styling modes. To use a fragment in a content where you want to apply a theme, the fragment must be created in Use Themes mode.
  * When tracking is enabled in a journey or a campaign, links added to a fragment used in a message are tracked like all other links in the message.

**Prerequisites and permissions:**

* To create, edit, archive, and publish fragments: the **Manage library items** and **Publish Fragment** permissions, included in the **Content Library Manager** product profile.
* Code-based experience actions, web pages authoring, In-app messages delivery and content cards each have prerequisites listed on dedicated pages; for content cards, you must configure the listed Adobe Experience Platform settings.

**Applicability:**

* Real-time Customer Profile data and segmentation guardrails: also apply to Adobe Journey Optimizer.
* Datasets TTL guardrail: applies to Journey Optimizer system-generated datasets in new sandboxes and new organizations (as of February 2025). The rollout to existing customer sandboxes has been delayed by Adobe (originally planned for October 1, 2026).
* 1 MB journey instance limit: applies to the runtime profile instance data traveling through the journey; does not apply to the journey definition itself.
* 800 KB event payload guidance: does not apply to business events or unitary events.
* Orchestration ID requirement: does not apply to rule-based events.
* Select license package limitations: apply to unitary journeys; do not apply to Read Audience or Business Event journeys.
* In-app message: currently not available for Healthcare customers.
* Email message content size limit (2 MB): also applies to other backend operations that process the full email payload, such as Copy to other locales in multilingual content management.
* Content size warning: applies to all content types and channels.
* Legacy Decision management capability: not available with the Web and code-based experience channels. Use Decisioning for these channels.
* Visual fragments: only available for the Email channel.
* Expression fragments: not available for the In-app channel.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer.
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform.
* Canonical name: Time-to-live — Acronym: TTL — variants: Time-To-Live.
* Canonical name: Service Level Target — Acronym: SLT.
* Canonical name: Requests per second — Acronym: RPS.
* Canonical name: Data Collection Core Service — Acronym: DCCS.
* Canonical name: Unified Profile Service — Acronym: UPS.
* Canonical name: Experience Data Model — Acronym: XDM.
* Canonical name: Adobe Experience Manager — Acronym: AEM (as in "AEM fragments").
* Canonical name: Read Audience — variants: Read audience, read audience.
* Canonical name: Audience Qualification — variants: Audience qualification, audience qualification.
* Canonical name: Mobile message — variants: mobile messages. MMS is a message type, not a variant.
* Adobe Campaign activities: covers two distinct activity types, Campaign v7/v8 activities and Campaign Standard activities.
* Do not confuse: "journey payload" (the serialized journey definition, validated at save or publish) ≠ "journey instance" (the runtime data carried by an individual profile).
* Do not confuse: "Default maximum journey payload size" (2 MB, what you can submit) ≠ "Final processed payload size" (4 MB, after system-generated processing fields are added).
* Do not confuse: "recommended size limit" of a content type (warning only) ≠ the landing page HTML template larger than 1 MB (rejected during validation).
* Do not confuse: "Profile & Organisational events" ≠ "Technical events" (each lane has its own quota).
* Do not confuse: "Campaign v7/v8 activities" ≠ "Campaign Standard activities" (they have different guardrails when used with native channels in a journey).

**FAQ:**

* **How many activities can a journey contain?** The number of activities in a journey is limited to 50, and this limit cannot be increased.
* **How many journeys can be active at one time?** 200 live, closed, paused, and dry run journeys in production sandboxes and 100 in development sandboxes. The limit is enforced when you publish a journey.
* **What happens when the journey payload size reaches the limit?** From 90% of the limit, the journey saves and publishes with a warning. At 100% of the limit, save or publish is blocked with HTTP 413 Request Entity Too Large.
* **Can events ingested in batch trigger a journey?** No. Events must be streamed to Data Collection Core Service (DCCS). For use cases where you cannot get streamed events, you must build an audience based on those events and use the Read Audience activity instead.
* **How many Read Audience instances can run concurrently?** Each organization can run up to five Read Audience instances concurrently, across all sandboxes and journeys.
* **What is the maximum message content size when publishing journeys with email messages?** 2 MB after backend processing.

**Troubleshooting:**

* **Warning: Journey payload size is close to the limit.** Cause: the payload is 90–99% of the limit. The journey saves and publishes. Review the activity with the largest contribution identified in the message.
* **HTTP 413 Request Entity Too Large** / **Error: Journey payload size exceeds limit.** Cause: the payload is 100% of the limit or more; save or publish is blocked. Review the activity with the largest contribution highlighted in the error, simplify complex expressions and conditions, reduce data mappings, remove unnecessary fields or parameters, consider splitting the journey into smaller journeys if needed, and contact your Adobe representative if you believe your organization needs a higher limit.
* **`maxInstanceStackEventsReached`**: the reason given for discarded events when the queue of pending events is full; they are discarded until the stack drains.
* **HTTP 422** on an inbound message request: exceeding the limit of 10 lookups can fail the entire request rather than returning a partial response. Perform a lookup once, before any loop, and reuse its result.
* **Save or validation failures on large journeys:** as journeys near the 50-activity limit, split your journey into smaller sub-journeys using jump activities or recreate it in a new version.
* **Journey triggered simultaneously to a profile creation might not work properly** when it immediately checks or retrieves information from Profile Service, because of the delay of API based profile creation or update. Add a wait activity after the first event, or set up a journey that does not immediately leverage the profile.
* **Journey publication or Copy to other locales fails due to content size:** the final processed message content exceeds 2 MB. Reduce your message content and try again.
* **Valid profiles excluded from journeys or mails wrongly marked as bounces:** in rare circumstances, temporary outages in a specific region can cause this. Once services are restored, re-check journey logs, verify consent profile fields, and re-publish the journey if needed. In the case of an ISP outage, remove profiles from the suppression list.
* **Read Audience jobs not executed:** Cause: jobs that cannot be processed within 12 hours are automatically cleaned up and do not execute (silently dropped). Always confirm successful execution in the journey logs.

**Examples:**

* Profile reentrance in unitary journeys: if an event triggers a journey at 12:01 for a specific profile and another one arrives at 12:03 (the same event or a different one triggering the same journey), that journey does not start again for this profile.
* Journey that does not immediately leverage the profile: for a journey designed to confirm an account creation, the experience event can contain the information needed to send the first confirmation message (first name, last name, email address, etc.).
* Case-sensitive emails: one profile can be created for John.Greene@luma.com and another for john.greene@luma.com.
* Journey payload contributors: Condition activities with complex expressions, Custom action activities with many fields or deeply nested expressions, large data mappings, and activities with extensive parameters or configuration.

**Best practices:**

* Plan for journey splitting early (recommended): the 50-activity limit and the active journey limit are the two guardrails most teams encounter first when scaling.
* When a journey starts with an event, it is advised to limit the maximum size of that event payload (for example, below **800 KB**) to avoid reaching the 1 MB journey instance limit after a few activities (recommended).
* Avoid having more than five journeys with Read Audience starting at the exact same time; spread them 5 to 10 minutes apart. If you have multiple teams scheduling Read Audience journeys, coordinate start times carefully.
* To monitor the current payload size of your journey before publishing, use the Current journey payload size indicator in the journey properties panel.
* For external data sources use-cases, use custom actions instead of data sources, as the responses are now supported.
* Custom actions: if your endpoint can handle more load, you can raise the default 300,000 calls per minute cap using the Capping API or Throttling API. Contact your Adobe representative if you need a higher organizational limit.
* Email message content: keep your authored message content well below 2 MB, ideally under **1 MB**, to allow a buffer of 300–400 KB for backend processing overhead (recommended). Minimize the number of content variants, optimize and compress images, remove unused assets and unnecessary HTML elements, test message size before publishing journeys to production, and, when copying content to multiple locales, copy to fewer locales at a time.
* Fragments: to stay below 700 KB, split large content into multiple reusable fragments, reduce heavy markup, and optimize linked assets.
* Pseudonymous profiles with inbound channels: Adobe recommends setting a Time-To-Live (TTL) to automatically delete pseudonymous profiles from the Real-Time Customer Profile if they have not been seen or engaged within a specific time window, with a TTL value of **14 days** to match the current Edge profile TTL (recommended).
* In-app messages in journeys, in test mode: to prevent the journey from ending too early during testing, adjust the Wait time value of your Wait activities.

**Related pages:**

* For the datasets TTL guardrails: [Learn more about datasets Time-To-Live (TTL) guardrails](/help/using/data/datasets-ttl.md)
* To split a journey that nears the activity limit: [jump activities](/help/using/building-journeys/jump.md)
* For the configuration of business events: [Learn more about configuring business events](/help/using/event/about-creating-business.md)
* For events discarded with the `maxInstanceStackEventsReached` reason: [Events discarded due to a blocked journey instance](/help/using/building-journeys/troubleshooting-execution.md)
* For the global journey timeout and to check the size of your journey payload: [Learn how to check the size of your journey payload](/help/using/building-journeys/journey-properties.md)
* To learn about journey versions: [Journey versions](/help/using/start/user-interface.md)
* For active versions of a journey: [versions of the journey](/help/using/building-journeys/publish-journey.md)
* For events in your journeys and the event throughput limitation: [Events](/help/using/event/about-events.md)
* For data sources in your journeys: [Data Sources](/help/using/datasource/about-data-sources.md)
* For actions in your journeys: [Actions](/help/using/building-journeys/about-journey-activities.md)
* For custom actions in your journeys: [Custom Actions](/help/using/action/action.md)
* To raise the custom actions capping limit: [Capping API](/help/using/configuration/capping.md)
* To raise the custom actions limit with throttling: [Throttling API](/help/using/configuration/throttling.md)
* For the journey expression editor: [journey expression editor](/help/using/building-journeys/expression/expressionadvanced.md)
* For the Audience Qualification activity and its additional guardrails: [Audience Qualification](/help/using/building-journeys/audience-qualification-events.md)
* For the Read Audience activity and its recommendations and configuration: [Read Audience](/help/using/building-journeys/read-audience.md)
* To combine audiences and learn about audience compositions: [Learn how to combine audiences using composition workflows](/help/using/audience/get-started-audience-orchestration.md)
* For compositions that are not counted in the audience composition limit: [Federated audience composition](/help/using/audience/federated-audience-composition.md)
* For the channels available in journeys and in each type of campaign: [Channels in journeys & campaigns](/help/using/channels/gs-channels.md)
* For the email channel: [email channel](/help/using/email/get-started-email.md)
* For Copy to other locales: [multilingual content management](/help/using/content-management/multilingual-manual.md)
* For the Mobile channel: [Mobile channel](/help/using/mobile/get-started-mobile.md)
* For code-based experience actions: [code-based experience](/help/using/code-based/get-started-code-based.md)
* For web pages: [web pages](/help/using/web/get-started-web.md)
* For In-app inbound requests: [In-app](/help/using/in-app/get-started-in-app.md)
* For external data lookups in inbound message requests: [external data](/help/using/personalization/external-data-lookup.md)
* For the Web and code-based experience channels instead of the legacy Decision management: [Decisioning](/help/using/experience-decisioning/gs-experience-decisioning.md)
* To check the number of engageable profiles: [license usage dashboard](/help/using/audience/license-usage.md)
* For landing pages: [landing pages](/help/using/landing-pages/get-started-lp.md)
* For fragments: [fragments](/help/using/content-management/fragments.md)
* For contextual attributes, which are not supported within fragments: [Contextual attributes](/help/using/personalization/personalization-build-expressions.md)
* For themes and the Use Themes mode: [Learn more on themes](/help/using/email/apply-email-themes.md)
* For links and tracking in fragments: [Learn more on links and tracking](/help/using/email/message-tracking.md)
* For Decisioning guardrails: [Decisioning guardrails & limitations](/help/using/experience-decisioning/decisioning-guardrails.md)
* For Decision management guardrails: [Decision management guardrails & limitations](/help/using/offers/decision-management-guardrails.md)
* For Campaign Orchestration guardrails: [Guardrails & limitations](/help/using/orchestrated/guardrails.md)

**Personas:**

* **marketer:** Can view the number of activities of a journey in the upper left section of the journey canvas, where the limit is 50 activities. The page states that the activity limit cannot be increased. Where: "General journey guardrails".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Use the Current journey payload size indicator in the journey properties panel to monitor the current payload size of your journey before publishing.
* **Success check:** When the payload is below 90% of the limit, the journey saves and publishes successfully, with no warnings or errors displayed.
* **Next:** To check the size of your journey payload before publishing: [Learn how to check the size of your journey payload](/help/using/building-journeys/journey-properties.md); When editing or publishing performance degrades, or save or validation failures occur, as a journey nears the 50-activity limit: [jump activities](/help/using/building-journeys/jump.md)

+++

<!-- ai-section-version: 1 | source-hash: a85432a4 -->
