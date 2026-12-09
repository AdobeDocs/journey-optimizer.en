---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to create a Quiet hours rule in a custom rule set, apply it to journey and campaign actions, and validate and troubleshoot its enforcement.

**Intents:**

* Create a Quiet hours rule in an existing or new custom rule set with the Channel domain.
* Define when quiet hours apply, with a time zone mode and Weekly or Custom date periods.
* Choose how messages are handled during quiet hours: Queue message or Discard message.
* Apply the rule set to channel actions in journeys and to campaign actions.
* Validate quiet hours enforcement and review exclusions in the Live report or the Customer Journey Analytics report.
* Troubleshoot a message delivered during a configured quiet hours period.

**Glossary:**

* **Quiet hours** *(product-specific)*: time-based exclusions that ensure that no messages are sent during specific periods of time.
* **Rule set** *(product-specific)*: the object through which quiet hours are applied; rule sets can be assigned to individual actions in campaigns or journeys.
* **Custom rule set** *(product-specific)*: the kind of rule set in which quiet hours can be defined, either an existing one or a new one.
* **Channel domain** *(product-specific)*: the rule set domain required for Quiet hours rules. The Domain column of the rule sets inventory shows it; for a new rule set, select "Channel" from the Rule Set Domain drop-down.
* **Rule type** *(product-specific)*: the drop-down in which you select Quiet hours when you add a rule.
* **Category** *(product-specific)*: the field that specifies the category of message the rule applies to. For now, it is read-only and defaults to Marketing.
* **Time zone** *(product-specific)*: the drop-down that applies a standard time zone to all recipients in the audience, regardless of their individual time zones.
* **Use recipients local time zone** *(product-specific)*: the option that uses the time zone field from each profile. Quiet hours are enforced only for profiles with a valid time zone value; profiles without a time zone value are not suppressed by the rule.
* **Weekly** *(product-specific)*: a period defined by specific days of the week and a timeslot, or All day. When a weekly period crosses midnight, the selected day is the day the period starts.
* **Custom date** *(product-specific)*: a period defined by specific dates in the calendar and a timeslot, or All day.
* **Queue message** *(product-specific)*: a handling action; messages are sent at the completion of the quiet hours period unless in Paused state.
* **Discard message** *(product-specific)*: a handling action; messages are never sent. When the rule is applied to a journey action, the profile is removed from the message delivery and exited from the journey.
* **Journey Test mode** *(product-specific)*: a journey testing method; test profiles may receive messages during a configured quiet hours period.
* **Journey Simulation** *(product-specific)*: a journey testing method.
* **Journey Dry run** *(product-specific)*: a journey testing method in which channel action nodes are bypassed.

**Guardrails:**

* Supported channels: Email, Mobile message, Push, WhatsApp, and custom channels.
* A Quiet hours rule can take up to 10 minutes to take effect after activation.
* Updates to a quiet hours rule may take up to 12 hours to be applied to channel actions that already use that rule.
* In cases of high-volume communications, the system may take additional time to begin successfully enforcing quiet hour suppressions.
* Up to 5 separate periods can be added with the Add more dates button.
* If a message remains in a queued state for a profile for more than 7 days, the message is discarded.

**Prerequisites and permissions:**

* The rule is saved and the rule set is activated before you apply it to actions in journeys and campaigns. Only activated rule sets display in the list.

**Applicability:**

* Applies to: channel actions in live journey executions and campaign actions.
* Does not apply to: journeys run in Journey Test mode, Journey Simulation, or Journey Dry run. None of these methods validates quiet hours enforcement.

**Terminology:**

* Canonical name: Quiet hours — variants: Quiet hours rule.
* Canonical name: Journey Test mode — variants: Test Mode, Journey Test Mode.
* Canonical name: Customer Journey Analytics — Acronym: CJA.
* Do not confuse: "custom rule set" ≠ "global rule set"; the global rule set does not support quiet hours configuration.
* Do not confuse: "Live report" (data for the last 24 hours) ≠ "Customer Journey Analytics report" (results over a longer period); both show exclusions.

**FAQ:**

* **Which channels support quiet hours?** Email, Mobile message, Push, WhatsApp, and custom channels.
* **Can I define quiet hours in the global rule set?** No. Quiet hours can only be defined in custom rule sets.
* **Can I validate quiet hours with Journey Test mode?** No. To validate quiet hours in a journey, run a controlled live execution during the configured quiet hours period, with recipient profiles whose delivery destinations you control.
* **How do I validate quiet hours for a campaign?** Apply the rule set to the campaign action, then activate and execute the campaign during the configured quiet hours period, with a small, controlled audience with recipient destinations you control.
* **How do I confirm that a profile was discarded from a journey action because of quiet hours?** Query the `journey_step_events` dataset. A discard caused by quiet hours has `actionExecutionError` set to `businessRuleProfileDiscarded` and `eventType` set to `quietHours`.
* **What happens to a profile when Discard message applies to a journey action?** The profile is removed from the message delivery and exited from the journey.

**Troubleshooting:**

* **A message is delivered during a configured quiet hours period:** verify that the Quiet hours rule and its rule set are both active, that the rule set is a custom rule set with the Channel domain, and that it is applied to the specific journey or campaign channel action that sends the message. Also verify that the message was not sent using Journey Test mode, Journey Simulation, or Journey Dry run, that the recipient profile has a valid time zone value when Use recipients local time zone is selected, and that the configured days, dates, times, and time zone match the intended suppression window when a fixed time zone is selected. Check that the handling action matches the expected result and that the rule has had enough time to take effect. After execution, check the relevant Live report or Customer Journey Analytics report.

**Examples:**

* Weekly period crossing midnight: a Monday 9:00 PM–9:00 AM period covers Monday 9:00 PM through Tuesday 9:00 AM; it does not cover Monday 12:00 AM–9:00 AM.
* Weekly coverage gap: a Saturday and Sunday all-day period combined with Monday–Friday 9:00 PM–9:00 AM periods leaves Monday 12:00 AM–9:00 AM uncovered. To extend quiet hours through Monday 9:00 AM, include Sunday in the 9:00 PM–9:00 AM period.

**Best practices:**

* Recommended: apply a standard time zone when your audience is concentrated in a single region and shares the same business hours.
* Recommended: select Use recipients local time zone when your audience spans several regions, so that a window such as 10:00 PM to 7:00 AM uses each recipient's local time. When you use this mode, make sure profiles include a time zone value.
* Recommended: use Queue message for messages that stay relevant later, such as loyalty updates, reward summaries, or offers that are still valid the next morning.
* Recommended: use Discard message for time-sensitive messages that lose their value during the quiet window, such as a flash sale that ends overnight or an abandoned cart reminder that is no longer timely.
* Recommended: combine quiet hours with frequency capping by channel to prevent queued messages from clustering when a quiet window ends.
* Recommended: review weekly periods together to make sure they cover the intended days continuously, especially at midnight and at the start or end of the week.
* Recommended: when you validate quiet hours, use a non-production sandbox when available, and make sure that only controlled test recipients can enter the journey or that the campaign audience contains only recipients you intend to test.

**Related pages:**

* For custom channels, which quiet hours also support: [custom channels](/help/using/custom-channel/get-started-custom-channel.md)
* To create and activate the rule set that contains the rule: [Learn how to create rule sets](/help/using/conflict-prioritization/rule-sets.md)
* For time zone management with the time zone from profiles: [Learn more on time zone management in journeys](/help/using/building-journeys/timezone-management.md)
* To prevent queued messages from clustering when a quiet window ends: [frequency capping by channel](/help/using/conflict-prioritization/channel-capping.md)
* For the journey action to which you apply the rule set: [channel action](/help/using/building-journeys/journey-action.md)
* For Journey Test mode, which does not evaluate quiet hours: [Journey Test mode](/help/using/building-journeys/testing-the-journey.md)
* For Journey Simulation, which does not evaluate quiet hours: [Journey Simulation](/help/using/building-journeys/simulate-journey-gs.md)
* For Journey Dry run, which bypasses channel action nodes: [Journey Dry run](/help/using/building-journeys/journey-dry-run.md)
* To query the rule that caused a profile to not receive a journey action: [query example](/help/using/reports/query-examples.md)
* To review exclusions over a longer period: [Customer Journey Analytics report](/help/using/reports/report-gs-cja.md)
* To review exclusions after execution: [Live report](/help/using/reports/live-report.md)

**Personas:**

* **marketer:** Can create a Quiet hours rule in a custom rule set with the Channel domain, with a time zone and Weekly or Custom date periods. Can select Queue message or Discard message, then apply the rule set to channel actions in journeys and to campaign actions. The page states that you can add up to 5 separate periods with the Add more dates button. Where: "Create Quiet hours rules".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Navigate to Business rules to access the rule sets inventory.
* **Success check:** After the journey or campaign is activated and executed, the Live report lists Quiet hours rules as a possible reason for users excluded from delivery.
* **Next:** When your rule is ready, to activate it and complete the configuration of your rule set: [Learn how to create and activate rule sets](/help/using/conflict-prioritization/rule-sets.md); After your journey or campaign has been activated and executed, to view the number of profiles excluded from the communication: [Live report](/help/using/reports/live-report.md)

+++

<!-- ai-section-version: 1 | source-hash: f8bd229c -->
