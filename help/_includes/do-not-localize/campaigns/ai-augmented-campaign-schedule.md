---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Scheduling an Action campaign covers the campaign start and end in the Schedule tab, delivery at each recipient's local time, the execution frequency, rate control with the Throttle delivery option of the Delivery settings section, and wave sending.

**Intents:**

* Specify the date and time at which an Action campaign message should be sent instead of sending it right after activation.
* Send the message at the same local time for every recipient, based on each recipient's profile timezone.
* Define a daily, weekly, or monthly execution frequency for the campaign.
* Specify when the campaign should stop being executed.
* Set a delivery rate per second to avoid overwhelming downstream systems.
* Deliver the campaign message in batches over time with wave sending.

**Glossary:**

* **Schedule tab** *(product-specific)*: the campaign tab used to define the campaign schedule.
* **Campaign start** *(product-specific)*: the section where you specify the date and time at which the message should be sent.
* **Campaign end** *(product-specific)*: the section where you specify when a campaign should stop being executed. Outside of the specified dates, the campaign is not executed.
* **Use profile timezone** *(product-specific)*: the option that sends messages based on each recipient's profile timezone, so that all recipients receive the message at the same local time, regardless of their geographic location.
* **`profile.timeZone`** *(product-specific)*: the field of each recipient's Adobe Experience Platform profile that the system uses to determine the recipient's local timezone.
* **Action triggers** *(product-specific)*: the options in the Schedule tab used to specify if the campaign should be executed daily, weekly, or monthly.
* **Rate control**: a feature for outbound actions that is particularly useful for preventing overload on downstream systems, such as landing pages or customer care platforms.
* **Throttle delivery** *(product-specific)*: the option in the Delivery settings section that you enable to set rate control, then you specify the desired Delivery rate per second.
* **Wave sending** *(product-specific)*: delivering the campaign message in batches over time instead of all at once. You define the number of waves, their size (by percentage or absolute number), and the schedule for each wave.
* **IP warmup plan activation campaign** *(product-specific)*: a campaign for email actions whose schedule is driven by the IP warmup plan it is associated with, so the schedule is not defined anymore in the campaign itself.

**Guardrails:**

* Minimum delivery rate supported: 1 per second (hard limit).
* Maximum delivery rate supported: 2000 per second when the Throttle delivery option is enabled (hard limit).
* When setting a delivery rate, the maximum timeframe for which the campaign audience can execute is 12 hours (hard limit). If the delivery rate does not allow all the audience to be sent the message in the 12 hour timeframe, the remaining profiles are excluded from the campaign, and the count of these excluded profiles is shown in the campaign report.
* For IANA naming, the `profile.timeZone` identifiers are case-sensitive and must match the official IANA naming.

**Applicability:**

* Use profile timezone: available for these outbound channels only: Email, Push, Mobile message, WhatsApp, and LINE.
* Execution frequency (Action triggers): applies to Email, Mobile message, and Push notification actions.
* Rate control: applies to outbound actions (Email, Mobile messages, Push notifications).
* Trigger after batch audience evaluation: applies to supported recurring Read Audience journeys; does not apply to Action campaigns.

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform.
* Canonical name: Mobile message — variants: SMS.
* Status labels (with Use profile timezone): **Live** while messages are being delivered across all timezones; **Completed** once all timezones have been processed. Do not confuse: Live ≠ Completed.
* Do not confuse: campaign scheduling ≠ audience evaluation. For a batch audience, they are separate clocks.
* Do not confuse: IANA naming ≠ UTC offsets. They are the two formats accepted for `profile.timeZone`.
* Do not confuse: rate control (Throttle delivery, a Delivery rate per second) ≠ wave sending (batches over time, with a number of waves, their size, and a schedule for each wave).

**FAQ:**

* **When does an Action campaign start and end by default?** By default, Action campaigns start once they are activated manually, and end as soon as the message has been sent once.
* **Does changing the campaign start time recalculate a batch audience?** No. The campaign uses the latest completed audience snapshot available when execution begins. If the audience is still being evaluated or exported, the campaign can use the previous completed snapshot.
* **What happens to a recurring campaign whose initial scheduled time has already passed?** The campaign rolls over to the next available time slot according to its recurrence rules.
* **What timezone is used when a profile has no timezone value?** The system uses the timezone in which the campaign was created as the fallback.
* **Can the Trigger after batch audience evaluation control be used for Action campaigns?** No. It applies to supported recurring Read Audience journeys, not Action campaigns.

**Examples:**

* Use profile timezone: if you schedule a campaign to send at 9 AM using profile timezone, recipients in New York (ET) receive it at 9 AM ET, while recipients in Los Angeles (PT) receive it at 9 AM PT.
* Rate control: you can set a rate limit of 165 messages per second to ensure steady delivery without overwhelming downstream systems.

**Best practices:**

* When scheduling campaigns, ensure your start date and time aligns with the desired first delivery.
* For a batch audience, allow approximately two hours after segmentation completes for the audience to become ready for use, but treat this as a variable planning estimate rather than a guarantee: actual timing depends on the sandbox, audience size, ingestion volume, export processing, and system load. Schedule campaign execution after the expected segmentation and export completion and verify actual sandbox timing.
* IANA naming is the preferred format for `profile.timeZone`, as it automatically adjusts for daylight-saving rules.

**Related pages:**

* To create IP warmup plan activation campaigns for email actions: [Learn how to create IP warmup campaigns](/help/using/configuration/ip-warmup-campaign.md)
* To deliver the campaign message in batches over time: [Learn how to send using waves](/help/using/delivery/send-using-waves.md)
* Once the campaign schedule is ready, to review and activate the campaign: [Review and activate the campaign](/help/using/campaigns/review-activate-campaign.md)

**Personas:**

* **marketer:** Can set the Campaign start and Campaign end in the Schedule tab, enable Use profile timezone, and define a daily, weekly, or monthly frequency. It can also enable Throttle delivery in the Delivery settings section and specify a Delivery rate per second, from 1 to 2000. The page states that the maximum timeframe for which the campaign audience can execute is 12 hours when setting a delivery rate. Where: "Set rate control".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** In the Campaign start section, specify the date and time when the message should be sent.
* **Success check:** With Use profile timezone enabled, the campaign status changes to Completed once all timezones have been processed.
* **Next:** Once your campaign schedule is ready, you can review and activate the campaign: [Review and activate the campaign](/help/using/campaigns/review-activate-campaign.md)

+++

<!-- ai-section-version: 1 | source-hash: a71c4519 -->
