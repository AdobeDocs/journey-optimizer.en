---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to create Quiet hours rules in custom rule sets so that no messages are sent during specific periods of time, and how to apply them to actions in journeys and campaigns.

**Intents:**

* Create a Quiet hours rule in an existing or a new custom rule set that has the Channel domain.
* Define when quiet hours apply, with a standard time zone or each recipient's local time zone, and with Weekly or Custom date periods.
* Choose whether messages are queued or discarded during quiet hours.
* Apply a rule set containing a Quiet hours rule to an Action activity in a journey or to the actions of a campaign.
* View the number of profiles excluded from the communication in the Customer Journey Analytics report and in the Live report.

**Glossary:**

* **Quiet hours** *(product-specific)*: Time-based exclusions that ensure no messages are sent during specific periods of time. They are applied through rule sets, which can be assigned to individual actions in campaigns or journeys.
* **Time zone** *(product-specific)*: Drop-down of the Dates & times section that applies a standard time zone to all recipients in the audience, regardless of their individual time zones.
* **Use recipients local time zone** *(product-specific)*: Setting that uses the time zone field from each profile.
* **Weekly** *(product-specific)*: Period type where you choose specific days of the week and a timeslot, or enforce the rule All day. When a weekly period crosses midnight, the selected day is the day the period starts.
* **Custom date** *(product-specific)*: Period type where you choose specific dates in the calendar and a timeslot, or enforce the rule All day.
* **Queue message** *(product-specific)*: Handling action where messages are sent at the completion of the quiet hours period unless in Paused state.
* **Discard message** *(product-specific)*: Handling action where messages are never sent. When this rule is applied to a journey action, the profile is removed from the message delivery and exited from the journey.

**Guardrails:**

* Supported channels: Email, Mobile message, Push, WhatsApp, and custom channels.
* Quiet hours can only be defined in custom rule sets. The global rule set does not support quiet hours configuration.
* Quiet hours rules can only be added to rule sets with the "channel" domain.
* The Category field is read-only for now and defaults to Marketing.
* The Add more dates button adds up to 5 separate periods.
* If a message remains in a queued state for a profile for more than 7 days, the message is discarded.
* If a profile has no time zone value, quiet hours are not enforced for that profile, and there is no fallback to a default time zone.
* Updates to a quiet hours rule may take up to 12 hours to be applied to channel actions that already use that rule.
* In cases of high-volume communications, the system may take additional time to begin successfully enforcing quiet hour suppressions.
* Only activated rule sets display in the list when you select a rule set for a journey or a campaign.

**Terminology:**

* Canonical name: Quiet hours — variants: Quiet hours rule, time-based rule
* Canonical name: Mobile message — variants: SMS
* Canonical name: Customer Journey Analytics — Acronym: CJA

**FAQ:**

* **Can quiet hours be defined in the global rule set?** No. Quiet hours can only be defined in custom rule sets, and the global rule set does not support quiet hours configuration.
* **What happens when a profile has no time zone value?** Quiet hours are not enforced for that profile, and there is no fallback to a default time zone.
* **What happens to a message that stays queued for a long time?** If a message remains in a queued state for a profile for more than 7 days, the message is discarded.
* **What happens to the profile when a Discard message rule is applied to a journey action?** The profile is removed from the message delivery and exited from the journey.
* **How long do updates to a quiet hours rule take to apply?** Updates may take up to 12 hours to be applied to channel actions that already use that rule.
* **Where can I view the number of profiles excluded from the communication?** In the Customer Journey Analytics report and in the Live report, where Quiet hours rules are listed as a possible reason for users excluded from delivery.

**Troubleshooting:**

* **Recipient-based quiet hours do not apply as expected:** Missing time zone data on profiles is the most common reason.

**Examples:**

* A Weekly period of Monday 9:00 PM–9:00 AM covers Monday 9:00 PM through Tuesday 9:00 AM; it does not cover Monday 12:00 AM–9:00 AM.
* A Saturday and Sunday all-day period combined with Monday–Friday 9:00 PM–9:00 AM periods leaves Monday 12:00 AM–9:00 AM uncovered. To extend quiet hours through Monday 9:00 AM, include Sunday in the 9:00 PM–9:00 AM period.

**Best practices:**

* Review weekly periods together to make sure they cover the intended days continuously, especially at midnight and at the start or end of the week.
* Apply a standard time zone when your audience is concentrated in a single region and shares the same business hours. The same window then applies uniformly to every recipient.
* Select Use recipients local time zone when your audience spans several regions, so that a window such as 10:00 PM to 7:00 AM uses each recipient's local time rather than a single reference time. When you use this mode, make sure profiles include a time zone value.
* Use Queue message for messages that stay relevant later, such as loyalty updates, reward summaries, or offers that are still valid the next morning.
* Use Discard message for time-sensitive messages that lose their value during the quiet window, such as a flash sale that ends overnight or an abandoned cart reminder that is no longer timely.
* Combine quiet hours with frequency capping by channel to prevent queued messages from clustering when a quiet window ends and several messages could otherwise be released at once.

**Related pages:**

* For the custom channels that quiet hours support: [custom channels](/help/using/custom-channel/get-started-custom-channel.md)
* To create and activate the custom rule set that holds the Quiet hours rule: [Learn how to create rule sets](/help/using/conflict-prioritization/rule-sets.md#Create)
* For the time zone from profiles in journeys: [Learn more on time zone management in journeys](/help/using/building-journeys/timezone-management.md#timezone-from-profiles)
* To prevent queued messages from clustering when a quiet window ends: [frequency capping by channel](/help/using/conflict-prioritization/channel-capping.md)
* To select the journey action that receives the rule set: [channel action](/help/using/building-journeys/journey-action.md)
* To view the number of profiles excluded from the communication: [Customer Journey Analytics report](/help/using/reports/report-gs-cja.md)
* To view Quiet hours rules listed as a reason for users excluded from delivery: [Live report](/help/using/reports/live-report.md)

**Personas:**

* **marketer:** Can create a Quiet hours rule in a custom rule set with the Channel domain, with Weekly or Custom date periods. Can choose Queue message or Discard message to define how messages are treated during the selected period of time. Can apply the rule set to a channel action in a journey or to the actions of a campaign. The page states that if a profile has no time zone value, quiet hours are not enforced for that profile. Where: "Create Quiet hours rules".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Navigate to Business rules to access the rule sets inventory.
* **Success check:** The rule now displays in the rule set, and you can select it to display its details in the properties pane.
* **Next:** If your rule is ready, to activate it and complete the configuration of your rule set: [Learn how to create and activate rule sets](/help/using/conflict-prioritization/rule-sets.md); Once your journey or campaign has been activated and executed, to view the number of profiles excluded from the communication: [Live report](/help/using/reports/live-report.md)

+++

<!-- ai-section-version: 1 | source-hash: 19eb950c -->
