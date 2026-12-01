---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to use the Schedule tab to define the schedule of an Action campaign: start date, sending at the recipient's local time, execution frequency, end date, rate control and wave sending.

**Intents:**

* Specify, in the Campaign start section, a date and time at which the message should be sent, when you do not want to execute the campaign right after its activation.
* Send messages based on each recipient's profile timezone by specifying the date and time in the Campaign start section and enabling the Use profile timezone option.
* Define, for Email, Mobile message, and Push notification actions, a frequency at which the campaign's message should be sent, using the Action triggers options in the campaign creation screen to specify if the campaign should be executed daily, weekly, or monthly.
* Specify when a campaign should stop being executed in the Campaign end section.
* Enable rate control for outbound actions (Email, Mobile messages, Push notifications) with the Throttle delivery option in the Delivery settings section, and specify the desired Delivery rate per second.
* Use wave sending by defining the number of waves, their size (by percentage or absolute number), and the schedule for each wave.

**Glossary:**

* Use profile timezone *(product-specific)*: an option that ensures that all recipients receive the message at the same local time, regardless of their geographic location.
* `profile.timeZone` *(product-specific)*: the field of each recipient's Adobe Experience Platform profile that the system uses to determine the recipient's local timezone. If a profile does not have a timezone value, the system uses the timezone in which the campaign was created as the fallback.
* Campaign end *(product-specific)*: the section in which you specify when a campaign should stop being executed. Outside of the specified dates, the campaign is not executed.
* Latest completed audience snapshot: when a campaign targets a batch audience, campaign scheduling and audience evaluation are separate clocks, and the campaign uses the latest completed audience snapshot available when execution begins.
* Rate control: a feature that is particularly useful for preventing overload on downstream systems, such as landing pages or customer care platforms.
* Wave sending: delivering the campaign message in batches over time instead of all at once. Wave sending helps balance load, support deliverability, and avoid overwhelming downstream systems (for example, call centers or landing pages).
* IP warmup plan activation campaigns *(product-specific)*: campaigns that you can create for email actions, whose schedule is driven by the IP warmup plan they are associated with, meaning that the schedule is not defined anymore in the campaign itself.

**Guardrails:**

* Scheduling using profile time zones is available for these outbound channels only: Email, Push, Mobile message, WhatsApp, and LINE.
* The `profile.timeZone` format can be either IANA naming or defined as UTC offsets. Offsets can change over time due to daylight-saving rules and historical updates.
* For IANA naming, the `profile.timeZone` identifiers are case-sensitive and must match the official IANA naming.
* For a campaign that targets a batch audience, changing the campaign start time does not recalculate the audience.
* For a campaign that targets a batch audience, if the audience is still being evaluated or exported, the campaign can use the previous completed snapshot.
* Minimum delivery rate supported: 1 per second.
* Maximum delivery rate supported: 2000 per second when the Throttle delivery option is enabled (hard limit).
* When setting a delivery rate, the maximum timeframe for which the campaign audience can execute is 12 hours (hard limit). If the delivery rate is set to a value that does not allow all the audience to be sent the message in the 12-hour timeframe, the remaining profiles are excluded from the campaign, and the count of these excluded profiles is visible in the campaign report.

**Applicability:**

* The Trigger after batch audience evaluation control applies to supported recurring Read Audience journeys.
* The Trigger after batch audience evaluation control does not apply to Action campaigns.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Mobile message — variants: Mobile messages, SMS
* Canonical name: Push notification — variants: Push, Push notifications
* Canonical name: Profile timezone — variants: profile time zone
* Canonical name: Wave sending — variants: send using waves

**FAQ:**

* **When does an Action campaign start and end by default?** By default, Action campaigns start once they are activated manually, and end as soon as the message has been sent once.
* **What happens to a recurring campaign if the initial scheduled time has already passed?** The campaign rolls over to the next available time slot according to its recurrence rules.
* **Which timezone is used when a profile does not have a timezone value?** When the Use profile timezone option is enabled, the system uses the timezone in which the campaign was created as the fallback.
* **What is the status of a campaign that uses profile timezone while messages are being delivered?** The campaign remains in Live status while messages are being delivered across all timezones. Once all timezones have been processed, the campaign status changes to Completed.
* **Does changing the campaign start time recalculate a batch audience?** No. For a campaign that targets a batch audience, changing the campaign start time does not recalculate the audience.
* **What happens to profiles that cannot be sent the message within the 12-hour timeframe?** When a delivery rate is set, the remaining profiles are excluded from the campaign, and you can see the count of these excluded profiles in the campaign report.

**Examples:**

* Use profile timezone: if you schedule a campaign to send at 9 AM using profile timezone, recipients in New York (ET) receive it at 9 AM ET, while recipients in Los Angeles (PT) receive it at 9 AM PT.
* Rate control: you can set a rate limit of 165 messages per second to ensure steady delivery without overwhelming downstream systems.

**Best practices:**

* When scheduling campaigns in Adobe Journey Optimizer, ensure your start date and time aligns with the desired first delivery.
* For a campaign that targets a batch audience, allow approximately two hours after segmentation completes for the audience to become ready for use, but treat this as a variable planning estimate rather than a guarantee. Actual timing depends on the sandbox, audience size, ingestion volume, export processing, and system load.
* For an Action campaign that targets a batch audience, schedule campaign execution after the expected segmentation and export completion and verify actual sandbox timing.
* IANA naming is the preferred format for `profile.timeZone`, as it automatically adjusts for daylight-saving rules.

**Related pages:**

* To create IP warmup plan activation campaigns for email actions: [Learn how to create IP warmup campaigns](/help/using/configuration/ip-warmup-campaign.md)
* To deliver the campaign message in batches over time: [Learn how to send using waves](/help/using/delivery/send-using-waves.md)
* Once the campaign schedule is ready, to review and activate the campaign: [Review and activate an Action campaign](/help/using/campaigns/review-activate-campaign.md)

**Personas:**

* **marketer:** Can specify, in the Campaign start section, a date and time at which the message should be sent. Can enable the Use profile timezone option to send messages based on each recipient's profile timezone. Can use the Action triggers options, for Email, Mobile message, and Push notification actions, to execute the campaign daily, weekly, or monthly. Can specify in the Campaign end section when a campaign should stop being executed. Can enable the Throttle delivery option in the Delivery settings section and specify the desired Delivery rate per second. The page states that scheduling using profile time zones is available for the Email, Push, Mobile message, WhatsApp, and LINE outbound channels only. Where: "Set a campaign start date".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** In the Schedule tab, specify the date and time when the message should be sent in the Campaign start section.
* **Success check:** When the Use profile timezone option is enabled, the campaign status changes to Completed once all timezones have been processed.

+++

<!-- ai-section-version: 1 | source-hash: 80be14b9 -->
