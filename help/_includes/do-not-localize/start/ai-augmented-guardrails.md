---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page lists the guardrails and limitations of Adobe Journey Optimizer for the system and platform, journeys and journey activities, audiences and profiles, channels and messaging, content and assets, Decision Management and Campaign Orchestration, and points to the pages that hold the detailed guardrails of specific features.

**Intents:**

* Check the limits that apply to a journey before building or publishing it, such as the number of activities, the number of active journeys, the journey instance size and the event payload size.
* Understand which journey payload size triggers a warning and which blocks save or publish, and what to review when it happens.
* Check the additional limitations that the Select license package applies to unitary journeys.
* Plan Read Audience journeys within the concurrency and throughput limits of the sandbox and the organization.
* Check the size limits that apply to email message content, In-app message content, fragments and other content types.
* Find the page that lists the detailed guardrails of a specific feature, such as Journey Fragments, Journey Pause or subdomain delegation.

**Glossary:**

* **Journey instance** *(product-specific)*: The journey instance of a profile stores all data gathered as part of the journey execution, such as data from an incoming event, profile information retrieved from Adobe Experience Platform and custom action responses. This runtime data counts toward the 1 MB journey instance limit, which does not apply to the journey definition itself.
* **Unitary journeys** *(product-specific)*: Journeys starting with an event or an audience qualification.
* **Technical events** *(product-specific)*: Events emitted by journeys: resume events, wait node completion events, and quiet hours based events.
* **Global journey timeout** *(product-specific)*: A timeout, in addition to the timeout used in journey activities, that is not displayed in the interface and stops the progress of individuals in the journey.
* **Journey payload** *(product-specific)*: The serialized journey definition that Journey Optimizer validates when you save or publish a journey. Its size, also called the journey definition size, is measured in bytes and is not determined by the number of activities alone: each activity contributes according to its saved configuration, including expressions, conditions, data mappings, parameters, and other configuration values. Referenced entities, such as email content, are not included in it. It is different from the journey instance, which is the runtime data carried by an individual profile as it progresses through the journey.
* **Pseudonymous profiles**: Profiles that are not authenticated or not known yet because they have not been engaged before on other channels, for example when targeting all visitors or audiences based on temporary IDs like ECID.

**Guardrails:**

* Supported browsers: the Journey Optimizer interface is designed to work optimally in the latest version of Google Chrome. You might have trouble using certain features on older versions or other browsers.
* Datasets: as of February 2025, a time-to-live (TTL) guardrail is rolled out to Journey Optimizer system-generated datasets in new sandboxes and new organizations: 90 days for data in the profile store and 13 months for data in the data lake. The rollout to existing customer sandboxes has been delayed by Adobe (originally planned for October 1, 2026).
* The number of activities in a journey is limited to 50 (hard limit) and cannot be increased. The number of activities is displayed on the upper left section of the journey canvas. As journeys near this limit, editing and publishing performance may degrade, and save or validation failures can occur.
* The number of live, closed, paused, and dry run journeys that can be active at one time is limited to 200 in production sandboxes and 100 in development sandboxes (hard limit). This limit is enforced when you publish a journey, and the current number of journeys is displayed above the journey canvas. Closed journeys are counted only if they are created after this guardrail is rolled out.
* For publication-time guardrails, organizations that already exceed a limit when the guardrail is introduced receive an exception. Existing journeys are not impacted.
* An audience qualification activity in a journey may take up to 10 minutes to be active and listen to profiles entering or exiting the audience.
* A journey instance for a profile has a maximum size of 1 MB (hard limit). This limit applies to the runtime profile instance data traveling through the journey, not to the journey definition itself. When the 1 MB limit is reached, the profile is in error status and is excluded from the journey.
* Any event that starts or enters a journey, including business events and unitary events, has a payload limited to a maximum of 64 KB of uncompressed, minified JSON (hard limit). Events exceeding this size are dropped and do not trigger the journey. This limit is separate from, and stricter than, the 1 MB journey instance limit.
* For each profile and journey version, the journey runtime keeps an internal queue of up to 10 pending events while one is being processed (hard limit).
* The global journey timeout stops the progress of individuals in the journey 91 days after they enter (hard limit). It cannot be changed.
* Journey payload size: the default maximum journey payload size is 2 MB, or 2,000,000 bytes (default). This is the maximum journey version payload that you can submit. Some organizations may have custom limits configured by Adobe. The warning threshold is 90% of the maximum limit and the error threshold is 100% of the maximum limit. Below 90%, the journey saves and publishes with no warnings or errors; from 90% to 99%, the journey saves and publishes with a warning; at 100% or more, save or publish is blocked. There is no fixed size-per-activity value. System-generated processing fields are added to the journey payload internally, and the final processed payload has a 4 MB limit.
* Select license package: for unitary journeys, a journey can contain only one action activity (`ERR_PKG_SELECT_8`), condition activities cannot be used (`ERR_PKG_SELECT_7`), wait activities cannot be added (`ERR_PKG_SELECT_6`), and timeout or error transitions configured for an action must point directly to an end node (`ERR_PKG_SELECT_2`).
* Journey versions: a journey starting with an Audience Qualification activity in v1 must always start with an Audience Qualification in further versions, and the audience and namespace chosen in Audience Qualification (first activity) cannot be changed in new versions.
* Journey versions: the reentrance rule must be the same in all journey versions.
* Journey versions: a journey starting with a Read Audience cannot start with another event in next versions. You cannot create a new version of a read audience journey with incremental read; you must duplicate the journey.
* Profile creation: the Service Level Target (SLT) in terms of latency for API based profile creation or update in Adobe Experience Platform is less than 1 minute from ingestion to Unified Profile for 95th percentile of requests, at a volume of 20K Requests per second (RPS).
* Events: Journey Optimizer supports a peak volume of 5,000 events per second for each of three independent lanes, at an organization level across all sandboxes: Profile & Organisational events, Technical events for Unitary journeys, and Technical events for Read Audience based journeys. The quota of a lane is not shared with the other lanes.
* Event-triggered journeys may take up to 5 minutes to process the first action in the journey.
* For system-generated events, streaming data used to initiate a customer journey must be configured within Journey Optimizer first to get a unique orchestration ID, and this orchestration ID must be appended to the streaming payload coming into Adobe Experience Platform.
* Business events cannot be used in conjunction with unitary events or audience qualification activities.
* A single event can be referenced by a maximum of 25 journeys at any one time, across all live, closed, paused, test mode, and dry run journeys (hard limit). When this limit is reached, publishing any additional journey that uses that event is blocked.
* A single XDM schema can be referenced by a maximum of 100 events across all live, closed, paused, test mode, and dry run journeys at one time (hard limit). When this limit is reached, publishing any journey with an event node that references that schema is blocked.
* In unitary journeys, profile reentrance is temporarily blocked by default for 5 minutes (default), to prevent journeys from being erroneously triggered multiple times for the same event. For instance, if an event triggers a journey at 12:01 for a specific profile and another one arrives at 12:03 (the same event or a different one triggering the same journey), that journey does not start again for this profile.
* Journey Optimizer requires events to be streamed to Data Collection Core Service (DCCS) to be able to trigger a journey. Events ingested in batch, events inserted via Query Service, or events from internal Journey Optimizer datasets (Message Feedback, Email Tracking, etc.) cannot be used to trigger a journey.
* External data sources used within a customer journey must be usable via REST API, support JSON and be able to handle the volume of requests.
* Internal Adobe addresses (`.adobe.*`) are not allowed in URLs and APIs, for data sources and for custom actions.
* Actions: three retries are systematically performed in case of an error, for all HTTP errors except HTTP 401, 403 and 404. You cannot adjust the number of retries according to the error message received.
* Actions: the built-in Reaction event allows you to react to out-of-the-box actions. To react to a message sent via a custom action, you must configure a dedicated event.
* Actions: you cannot place two actions in parallel; you must add them one after the other.
* A profile cannot be present multiple times in the same journey, at the same time, for all active versions of the journey. If reentrance is enabled, a profile can reenter a journey, but not until it has fully exited the previous instance of the journey.
* Custom actions: a capping limit of 300,000 calls over one minute is defined for all custom actions, per host and per sandbox (default). It is enforced as a sliding window per sandbox and per endpoint for endpoints with response times less than 0.75 seconds. For endpoints with response times greater than 0.75 seconds, a separate limit of 150,000 calls per 30 seconds (also a sliding window) applies.
* Custom actions: the custom action URL does not support dynamic parameters. POST, PUT and GET call methods are supported. The name of the query parameter or header must not start with "." or "$". IP addresses are not allowed in URLs; use hostnames instead. Built-in custom actions cannot be removed. Custom actions support JSON format only when using request or response payloads.
* Custom actions: any endpoint targeted by a custom action must support at least 200 TPS, and a throttling configuration cannot go below 200 TPS. Depending on your expected throughput, having a high response time could impact the actual throughput.
* Expression editor: Experience event field groups cannot be used in journeys starting with a Read audience, an Audience qualification or a business event activity. You must create a new audience and use an `inaudience` condition in the journey.
* Expression editor: `timeSeriesEvents` attributes cannot be used in the expression editor. To access Experience Events at a profile level, create a new field group based on an `XDM ExperienceEvent` schema.
* Audience Qualification activity: it cannot be used with Adobe Campaign activities, and supplemental identifiers are not supported for Audience qualification journeys.
* Audience Qualification activity: a sandbox can include a maximum of 300 Audience Qualification activities across all live, closed, paused, test mode, and dry run journeys (hard limit). This limit also applies to Audience Qualification activities used as exit criteria. Audience Qualification activities used as the first activity in closed journeys are excluded from this limit. When this limit is reached, publishing journeys with additional Audience Qualification activities is blocked.
* Campaign activities: Adobe Campaign activities cannot be used with a Read audience, or an Audience qualification activity. Campaign Standard activities cannot be used with other channel activities: Card, Code-based Experience, Email, Push, Mobile messages, In-app messages, Web. Campaign v7/v8 activities can be used alongside native channel activities in the same journey.
* In-app messages in journeys: this feature is currently not available for Healthcare customers. Personalization can only contain profile attributes. An Action activity with the In-app channel selected cannot be used with Campaign Standard activities.
* In-app messages in journeys: In-app display is tied to the journey lifespan. When the journey ends for a profile, all In-app messages within that journey cease to be displayed for that profile. It is not possible to stop an In-app message directly from a journey activity; you must end the entire journey to stop the In-app messages from being displayed to the profile.
* In-app messages in journeys: in test mode, the In-app display depends on the journey's lifespan. To prevent the journey from ending too early during testing, adjust the Wait time value for your Wait activities.
* In-app messages in journeys: Reaction activities cannot be used to react to an In-app open or click. An activation delay may happen between the moment a user profile reaches an Action activity with the In-app channel selected in the canvas and the time they start seeing that In-app message.
* In-app message content size is limited to 2 MB. Including large images can hinder the publishing process.
* Content decision activity: the specific guardrails include a 48-hour delay before updated consent policies take effect in decision policies.
* Read Audience activity: streamed audiences are always up-to-date, but batch audiences are not calculated at retrieval time. They are only evaluated every day at the daily batch evaluation time.
* Read Audience activity: at journey entry, profiles use attribute values from the batch audience snapshot. When a profile reaches a Wait activity, the journey automatically refreshes profile attributes by fetching the latest data from Unified Profile Service (UPS), so profile attributes may change during journey execution.
* Read Audience activity: it cannot be used with Adobe Campaign activities. It can only be used as a first activity in a journey, or after a business event activity. A journey can only have one Read Audience activity, and the Read Audience activity can target only one audience per journey.
* Read Audience activity: each organization can run up to five Read Audience instances concurrently (scheduled or business-event triggered), across all sandboxes and journeys (hard limit, per organization).
* Read Audience activity: sandbox throughput has a maximum of 20,000 profiles per second shared across all Read Audience activities (hard limit). Individual activities can be configured from 500 to 20,000 profiles per second. If sandbox limits are reached, jobs may be queued.
* Read Audience activity: in addition to the sandbox limit, organization throughput has a maximum of 40,000 profiles per second across all sandboxes in your organization (hard limit, per organization). If the organization limit is reached, jobs may be queued.
* Read Audience activity: Read Audience jobs that cannot be processed within 12 hours are automatically cleaned up and do not execute.
* Read Audience activity: retries are applied by default on audience-triggered journeys while retrieving the export job. If an error occurs during export job creation, retries are made every 10 minutes, for a maximum of 1 hour. After that, the journey is considered failed. The journey can therefore be executed up to 1 hour after the scheduled time.
* Read Audience activity: for journeys using supplemental IDs, the reading rate of the Read Audience activity for each journey instance is limited to a maximum of 500 profiles per second (hard limit, per journey instance).
* Journey Pause: the specific guardrails include a maximum pause duration of 14 days (hard limit) and a 10-million-profile cap across all paused journeys in your organization.
* Journey Dry run: the specific guardrails include counting toward engageable profile and live journey quotas.
* Journey Fragments: the specific guardrails include a maximum of 20 nodes per fragment and 200 active fragments per sandbox (hard limit).
* Send using waves: the specific guardrails for wave sending in journeys include a 2–10 wave range and a 30-minute minimum interval between waves.
* Audience compositions: you can publish up to 50 audience compositions in a given sandbox (hard limit). Compositions created with Federated audience composition are not counted. If you have reached this threshold, you need to delete a composition to free up space and publish a new one.
* When ingesting data, emails are case-sensitive. Duplicate profiles may be created (for example, one profile for John.Greene@luma.com, another profile for john.greene@luma.com) and used when targeting the corresponding recipient in Journey Optimizer journeys and campaigns.
* Email: you cannot use the same sending domain to send out email messages from Adobe Journey Optimizer and from another product, such as Adobe Campaign or Adobe Marketo Engage.
* Email: when designing email messages, the system checks for key settings and displays alerts for warnings (recommendations and best practices) and errors (blocking issues that prevent testing or activation).
* Email message content size: when publishing journeys that contain email messages, the total message content size must not exceed 2 MB after backend processing (hard limit). During publication, the system processes message content by patching links, images, and applying transformations, which increases the payload size beyond the authored content size. This size limitation also applies to other backend operations that process the full email payload, such as Copy to other locales in multilingual content management. If the final processed message content exceeds 2 MB, the operation (journey publication or copy to other locales) fails.
* Mobile messages: media files for MMS can be included through a supported URL; make sure that the media file is uploaded separately. Message feedback syncing is not currently available for MMS. Consent management operates at the Mobile channel level for MMS.
* Inbound channels: Journey Optimizer supports a peak volume of 5,000 inbound requests per second. This guardrail applies to all inbound requests, which can originate from any of the Journey Optimizer supported inbound channels (web, In-app, code-based experiences, content cards).
* Inbound channels: Journey Optimizer supports a maximum of 500 active inbound actions at any moment in time (hard limit). Inbound actions are counted if they are part of a live campaign or if they are a node used in a live journey. Once you reach this number, you need to deactivate older campaigns or journeys that are using inbound actions before being able to launch new ones.
* Inbound message requests: an inbound message request supports a maximum of 10 lookups of any kind, including external data and dataset lookups (hard limit, per request). Each lookup call counts, including repeated calls to the same endpoint and calls inside an `#each` loop (once per iteration). Reading several attributes from the result of one lookup does not add lookups.
* The legacy Decision management capability is not available with the Web and code-based experience channels. Use Decisioning for these channels.
* Inbound channels can target pseudonymous profiles. This increases your total engageable profile count, which may have cost implications if the contractual number of engageable profiles you purchased is exceeded.
* Transactional messages: Journey Optimizer supports a peak volume of 500 transactional messages per second in campaigns.
* Content authoring: the recommended size limits are 1200 KB for a Template, 1200 KB for a Message and 1000 KB for a Landing page (recommended). A warning is surfaced when a content variant exceeds its recommended size threshold. This warning applies to all content types and channels, and does not block saving or publishing. The exception is a landing page HTML template larger than 1 MB, which is rejected during validation.
* Landing pages: only one Form component can be used in a single primary page, and the Form component cannot be used in subpages. You cannot add a preheader to a landing page. You cannot select Code your own when designing a landing primary page.
* Fragments: visual fragments are only available for the Email channel. Expression fragments are not available for the In-app channel.
* Fragment count limits: the number of unique fragments used within a piece of content is validated during authoring. Only fragments (including AEM fragments) referenced directly are counted; fragments nested inside other fragments are not counted separately.
* Fragment count limits per variant: up to 60 unique fragments per content variant (hard limit). A warning is shown when usage reaches 45 (75% of the limit); publishing is blocked at 60.
* Fragment count limits across variants: up to 120 unique fragments across all variants of a single message (hard limit). A warning is shown when usage reaches 90 (75% of the limit); publishing is blocked at 120.
* Fragments: to use a fragment in a journey or campaign, it must be in the Live status. A fragment cannot reference itself. Contextual attributes are not supported within fragments.
* Fragments: visual fragments are not cross-compatible between the Use Themes and Manual Styling modes. To use a fragment in a content where you want to apply a theme, this fragment must be created in Use Themes mode.
* Fragments: when tracking is enabled in a journey or a campaign, links added to a fragment that is used in a message are tracked like all other links included in the message.

**Prerequisites and permissions:**

* To create, edit, archive, and publish fragments, you need the Manage library items and Publish Fragment permissions included in the Content Library Manager product profile.
* For Adobe Journey Optimizer to correctly display content cards, you must configure the Adobe Experience Platform settings listed on the Content cards configuration page.

**Applicability:**

* Guardrails for Real-time Customer Profile data and segmentation: apply to Adobe Journey Optimizer.
* Select license package limitations: apply to unitary journeys; do not apply to Read Audience or Business Event journeys.
* The 800 KB event payload guidance: does not apply to business events or unitary events, which are subject to the 64 KB limit.
* The orchestration ID requirement for system-generated events: does not apply to rule-based events.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Experience Platform, Platform
* Canonical name: Time-to-live — Acronym: TTL — variants: Time-To-Live, time-to-live
* Canonical name: Service Level Target — Acronym: SLT
* Canonical name: Requests per second — Acronym: RPS
* Canonical name: Data Collection Core Service — Acronym: DCCS
* Canonical name: Unified Profile Service — Acronym: UPS
* Canonical name: Experience Data Model — Acronym: XDM
* Canonical name: Mobile message — variants: Mobile messages, Mobile channel

**FAQ:**

* **How many activities can a journey contain?** A journey is limited to 50 activities, and the limit cannot be increased. If editing, publishing, save or validation issues occur near this limit, split the journey into smaller sub-journeys using jump activities or recreate it in a new version.
* **What happens to an event whose payload exceeds 64 KB?** Events exceeding 64 KB of uncompressed, minified JSON are dropped and do not trigger the journey.
* **What happens when the journey payload size reaches the limit?** From 90% to 99% of the limit, the journey saves and publishes with a warning. At 100% or more, save or publish is blocked with HTTP 413 Request Entity Too Large.
* **What is the difference between the journey payload and the journey instance?** The journey payload is the saved journey definition: by default, the journey version payload that you submit is limited to 2 MB, and the final processed payload, including system-generated processing fields, is limited to 4 MB. The journey instance is the runtime data carried by an individual profile as it progresses through the journey, and is limited to 1 MB.
* **How many Read Audience journeys can start at the same time?** Each organization can run up to five Read Audience instances concurrently, across all sandboxes and journeys. Avoid having more than five journeys with Read Audience starting at the exact same time; spread them 5 to 10 minutes apart.
* **Can events ingested in batch trigger a journey?** No. Events must be streamed to Data Collection Core Service (DCCS). For use cases where you cannot get streamed events, build an audience based on those events and use the Read Audience activity instead.
* **How can I keep engageable profiles within reasonable limits when targeting pseudonymous profiles with inbound channels?** Adobe recommends setting a Time-To-Live (TTL) to automatically delete pseudonymous profiles from the Real-Time Customer Profile, with a TTL value of 14 days to match the current Edge profile TTL.

**Troubleshooting:**

* Journey payload size warning: `Journey payload size is close to the limit. Largest contributing activity: '[ActivityName]' (type: '[ActivityType]', size: [N] bytes).` Displayed when the payload is 90–99% of the limit; the journey still saves and publishes. Review the activity with the largest contribution identified in the message.
* Journey payload size error: `Journey payload size exceeds limit. Largest contributing activity: '[ActivityName]' (type: '[ActivityType]', size: [N] bytes).` Returned with HTTP 413 Request Entity Too Large when the payload is 100% of the limit or more; save or publish is blocked. Review the activity with the largest contribution, simplify complex expressions and conditions, reduce data mappings, remove unnecessary fields or parameters, and consider splitting the journey into smaller journeys if needed. If you believe your organization needs a higher limit, contact your Adobe representative.
* `maxInstanceStackEventsReached`: when the queue of 10 pending events for a profile and journey version is full, additional events are discarded with this reason until the stack drains.
* HTTP 422 on an inbound message request: exceeding the limit of 10 lookups can fail the entire request with an HTTP 422 error, rather than returning a partial response. Perform a lookup once, before any loop, and reuse its result.
* A journey triggered simultaneously to a profile creation that immediately checks or retrieves information from Profile Service might not work properly, because of the delay associated with API based profile creation or update. Add a wait activity after the first event, or set up a journey that does not immediately leverage the profile.
* Valid profiles excluded from journeys or mails wrongly marked as bounces: in rare circumstances, temporary outages in a specific region can cause this. Once services are restored, re-check journey logs, verify consent profile fields, and re-publish the journey if needed. In the case of an ISP outage, remove the profiles from the suppression list.
* Journey publication or Copy to other locales fails due to content size: reduce your message content and try again.

**Examples:**

* Profile creation: if a journey is designed to confirm an account creation, the experience event could contain information needed to send the first confirmation message (first name, last name, email address, etc.), so the journey does not need to immediately leverage the profile.

**Best practices:**

* When a journey starts with an event, it is advised to limit the maximum size of that event payload (for example, below 800 KB) to avoid reaching the 1 MB journey instance limit after a few activities.
* Plan for journey splitting early.
* Spread Read Audience journeys 5 to 10 minutes apart. If multiple teams schedule Read Audience journeys, coordinate start times carefully, and confirm successful execution in the journey logs.
* If multiple audiences are required for a Read Audience activity, merge them into a single audience first.
* For use cases where you cannot get streamed events, audience qualification can technically be used, but is not recommended as it can cause downstream challenges based on the actions used.
* As the responses are now supported, you should use custom actions instead of data sources for external data sources use cases.
* On the Select package, if you need branching logic, wait activities, or multiple actions, use a Read Audience journey instead, or contact your Adobe representative about upgrading your package.
* Email message content: keep authored message content well below 2 MB, ideally under 1 MB, to allow a buffer of 300–400 KB for backend processing overhead. Minimize the number of content variants, optimize and compress images before adding them to messages, remove unused assets and unnecessary HTML elements, and test message size before publishing journeys to production. When copying content to multiple locales, copy to fewer locales at a time to reduce processing overhead.
* To monitor the current payload size of your journey before publishing, use the Current journey payload size indicator in the journey properties panel.

**Related pages:**

* For datasets TTL details: [Learn more about datasets Time-To-Live (TTL) guardrails](/help/using/data/datasets-ttl.md)
* To split a journey that nears the activity limit: [jump activities](/help/using/building-journeys/jump.md)
* For events discarded with the `maxInstanceStackEventsReached` reason: [Events discarded due to a blocked journey instance](/help/using/building-journeys/troubleshooting-execution.md)
* For the global journey timeout and checking the journey payload size: [Define your journey's properties](/help/using/building-journeys/journey-properties.md)
* For business events configuration: [Learn more about configuring business events](/help/using/event/about-creating-business.md)
* For event throughput and events in journeys: [Work with journey events](/help/using/event/about-events.md)
* For data sources in journeys: [Data Sources](/help/using/datasource/about-data-sources.md)
* For journey actions: [Actions](/help/using/building-journeys/about-journey-activities.md)
* For the built-in Reaction event and its guardrails: [Reactions events](/help/using/building-journeys/reaction-events.md)
* For journey versions and reentrance: [versions of the journey](/help/using/building-journeys/publish-journey.md)
* For profile reentrance and journey exit: [Journey ending](/help/using/building-journeys/end-journey.md)
* For custom actions: [Custom Actions](/help/using/action/action.md)
* For custom action limitations: [Configure a custom action](/help/using/action/about-custom-action-configuration.md)
* To raise the custom action cap: [Capping API (configuration/capping.md), Throttling API](/help/using/configuration/throttling.md)
* For how Journey Optimizer connects to external systems: [Integrate Journey Optimizer with external systems](/help/using/configuration/external-systems.md)
* For supplemental identifier guardrails: [Use supplemental identifiers in journeys](/help/using/building-journeys/supplemental-identifier.md)
* For the journey expression editor: [journey expression editor](/help/using/building-journeys/expression/expressionadvanced.md)
* For Audience Qualification guardrails, including streaming vs. batch audiences and composition audience limitations: [Audience Qualification events](/help/using/building-journeys/audience-qualification-events.md)
* For journey processing rates and throughput limits: [Profile entry management](/help/using/building-journeys/entry-management.md)
* For Read Audience recommendations and configuration: [recommendations and configuration](/help/using/building-journeys/read-audience.md)
* To combine audiences for a Read Audience activity: [Learn how to combine audiences using composition workflows](/help/using/audience/get-started-audience-orchestration.md)
* For Content decision activity guardrails: [Content decision activity](/help/using/building-journeys/content-decision.md)
* For Update profile activity guardrails: [Update Profile](/help/using/building-journeys/update-profiles.md)
* For journey pause guardrails: [Pause a journey](/help/using/building-journeys/journey-pause.md)
* For Journey Dry run guardrails: [Journey Dry run](/help/using/building-journeys/journey-dry-run.md)
* For Journey Fragments guardrails: [Journey Fragments](/help/using/building-journeys/journey-fragments.md)
* For wave sending guardrails: [Send using waves](/help/using/delivery/send-using-waves.md)
* For journey simulation limitations: [Simulate your journey](/help/using/building-journeys/simulate-journey.md)
* For Federated audience composition: [Federated audience composition](/help/using/audience/federated-audience-composition.md)
* For removing profiles from the suppression list after an ISP outage: [Manage the suppression list](/help/using/configuration/manage-suppression-list.md)
* For email alerts and validation requirements: [Create an email](/help/using/email/create-email.md)
* For Email Designer guardrails and limitations: [Design emails](/help/using/email/get-started-email-design.md)
* For Copy to other locales: [multilingual content management](/help/using/content-management/multilingual-manual.md)
* For code-based experience prerequisites: [Code-based experience prerequisites](/help/using/code-based/code-based-prerequisites.md)
* For web channel prerequisites: [Web channel prerequisites](/help/using/web/web-prerequisites.md)
* For In-app delivery prerequisites: [In-app channel prerequisites and configuration](/help/using/in-app/inapp-configuration.md)
* For content cards configuration: [Content cards configuration](/help/using/content-card/content-card-configuration-prereq.md)
* For external data lookups: [external data](/help/using/personalization/external-data-lookup.md)
* For Decisioning on the Web and code-based experience channels: [Decisioning](/help/using/experience-decisioning/gs-experience-decisioning.md)
* To check the number of engageable profiles: [license usage dashboard](/help/using/audience/license-usage.md)
* For subdomain delegation guardrails: [Delegate a subdomain](/help/using/configuration/delegate-subdomain.md)
* For Generate Content guardrails: [Get started with Generate Content in Journey Optimizer](/help/using/content-management/gs-generative.md)
* For fragment permissions: [Journey Optimizer built-in Roles](/help/using/administration/ootb-product-profiles.md)
* For decisioning guardrails: [Decisioning guardrails & limitations](/help/using/experience-decisioning/decisioning-guardrails.md)
* For Decision management guardrails: [Decision management guardrails & limitations](/help/using/offers/decision-management-guardrails.md)
* For Campaign Orchestration guardrails: [Guardrails & limitations](/help/using/orchestrated/guardrails.md)

**Personas:**

* **marketer:** Can check the number of activities displayed on the upper left section of the journey canvas. Can check the current number of journeys displayed above the journey canvas. Can monitor the current payload size of a journey before publishing with the Current journey payload size indicator in the journey properties panel. Can configure individual Read Audience activities from 500 to 20,000 profiles per second. The page states that the number of activities in a journey is limited to 50, and the activity limit cannot be increased. Where: "Guardrails".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Use the Current journey payload size indicator in the journey properties panel to monitor the current payload size of your journey before publishing.
* **Success check:** Journey saves and publishes successfully. No warnings or errors displayed.

+++

<!-- ai-section-version: 1 | source-hash: fd1b5035 -->
