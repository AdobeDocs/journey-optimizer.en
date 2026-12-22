---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This use case shows how to configure a journey in Adobe Journey Optimizer that sends emails only on weekdays (Monday through Friday) and queues the emails of profiles that enter on weekends (Saturday or Sunday) for Monday delivery at a specified time.

**Intents:**

* Create the journey from Journey Management > Journeys by selecting Create Journey, configure the journey properties and choose Read Audience or Event as the journey entry point.
* Check whether the current day is Saturday or Sunday with a Condition activity, with Time condition selected as the condition type and Day of the week selected as the time filtering option.
* In the Condition activity, label the first path "Saturday" with Saturday only selected, select Add a path to create a second condition labeled "Sunday" with Day of the week and Sunday only selected, and check Show path for other cases than the one(s) above to create a path for weekday entries (Monday-Friday).
* On the Saturday path and on the Sunday path, add a Wait activity after the condition, select Duration as the wait type and select Advanced mode to enter the custom formula that delays the email until Monday at your desired hour.
* On the weekday path, proceed directly to add an Action activity with the Email channel selected; after the Wait activities on the Saturday and Sunday paths, all three paths (Saturday, Sunday and weekdays) should flow to this same Action activity, with an End activity added after the email.
* Test the journey in test mode with test profiles that have simulated entry times on different days of the week, publish it once testing is complete, and monitor its performance with Journey reporting and live reports.

**Glossary:**

* **Read Audience** *(product-specific)*: journey entry point for batch campaigns targeting a specific audience.
* **Event**: journey entry point for real-time triggered journeys based on customer behavior.
* **Custom formula (Wait activity)**: the formula `toDateTimeOnly(setHours(nowWithDelta(X, "days"), H))` entered in Advanced mode of the Wait activity for weekend entries, where X is the number of days to wait (2 for Saturday and 1 for Sunday, to wait until Monday) and H is the hour you want to send (for example 9 for 9 AM).

**Guardrails:**

* The time zone used for day of week evaluation is defined at the journey level in the journey properties, not at the condition level.
* The journey timezone used in the formula is the journey's configured timezone, not the recipient's.

**Prerequisites and permissions:**

To implement this use case, you need:

* An active Adobe Journey Optimizer instance with a configured email channel surface.
* An audience or an event to trigger the journey.
* A basic understanding of journey conditions and expressions.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO
* Canonical name: business-to-business — Acronym: B2B
* Canonical name: test mode — variants: Test Mode
* Synonyms: "Weekday path" = "the 'other cases' path"
* Synonyms: "weekdays" = "Monday through Friday" = "Monday-Friday"

**FAQ:**

* **Which time zone is used to evaluate the day of the week?** The time zone defined at the journey level in the journey properties, not at the condition level. The journey timezone used in the formula is the journey's configured timezone, not the recipient's.
* **Which value of X does the custom formula use for Saturday and for Sunday?** Use 2 for Saturday and 1 for Sunday, to wait until Monday.
* **Is a Wait activity needed on the weekday path?** No. No Wait activity is needed for weekday entries: on the weekday path, proceed directly to add the Action activity with the Email channel selected.
* **What do I verify in test mode for Saturday, Sunday and Monday-Friday entries?** For a Saturday entry, verify that the profile follows the Saturday path, waits, and receives the email on Monday at the specified hour. For a Sunday entry, verify that the profile follows the Sunday path, waits, and receives the email on Monday at the specified hour. For Monday-Friday entries, verify that emails are sent immediately without any wait. Also verify that the Wait formulas calculate the correct duration for your desired Monday delivery time.
* **What do I do if I changed the journey after validation?** Make sure validation is current and passed: select Validate again and resolve any errors before publishing.
* **Can the formula and conditions be enhanced for more complex business hours?** For more complex business hours, for example only sending between 9 AM and 5 PM on weekdays, you can further enhance the formula and conditions.

**Examples:**

* Custom formula on the Saturday path, to send on Monday at 9 AM in this example: `toDateTimeOnly(setHours(nowWithDelta(2, "days"), 9))`
* Custom formula on the Sunday path, to send on Monday at 9 AM in this example: `toDateTimeOnly(setHours(nowWithDelta(1, "days"), 9))`
* The weekday-only email approach of this use case is ideal for business-to-business (B2B) email campaigns, professional newsletters and communications, business-related announcements, work-related product updates, and any marketing campaign where weekend delivery is not desired.

**Related pages:**

* Email channel surface needed for this use case: [email channel surface](/help/using/configuration/channel-surfaces.md)
* Create a new journey: [create a new journey](/help/using/building-journeys/journey-gs.md)
* Configure the journey properties: [journey properties](/help/using/building-journeys/journey-properties.md)
* Read Audience journey entry point: [Read Audience](/help/using/building-journeys/read-audience.md)
* Create different paths in your journey: [Optimize activities](/help/using/building-journeys/optimize.md)
* Detailed guide on journey conditions: [Use conditions in a journey](/help/using/building-journeys/conditions.md)
* Journey timezone used in the formula: [timezone](/help/using/building-journeys/timezone-management.md)
* Configure wait durations and formulas: [Wait activity](/help/using/building-journeys/wait-activity.md)
* Reference for date and time functions: [Date functions](/help/using/building-journeys/functions/date-functions.md)
* Build complex expressions: [Expression editor](/help/using/building-journeys/expression/expressionadvanced.md)
* Validate the journey: [Learn about journey validation](/help/using/building-journeys/publish-journey.md)
* Enable test mode: [test mode](/help/using/building-journeys/testing-the-journey.md)
* Create test profiles with simulated entry times: [test profiles](/help/using/audience/creating-test-profiles.md)
* Check for errors or warnings in the journey: [errors or warnings](/help/using/building-journeys/troubleshooting.md)
* Monitor the journey performance: [Journey reporting](/help/using/building-journeys/report-journey.md)
* Monitor the journey performance: [live reports](/help/using/reports/journey-live-report.md)

**Personas:**

* **marketer:** Can build a journey that sends emails only on weekdays and queues the emails of weekend entries for Monday delivery at a specified time. Can configure a Condition activity with Time condition and Day of the week to branch Saturday, Sunday and weekday entries. Can add Wait activities for weekend entries, with Duration as the wait type and the custom formula `toDateTimeOnly(setHours(nowWithDelta(X, "days"), H))` in Advanced mode. Can use 2 as X for Saturday and 1 for Sunday, and set H to the hour to send, for example 9 for 9 AM. Can add an Action activity with the Email channel selected directly on the weekday path, where no Wait activity is needed. Can test the journey in test mode with test profiles that have simulated entry times on different days of the week. Can publish the journey once testing is complete and monitor its performance with Journey reporting and live reports. The page states that the time zone for day of week evaluation is defined in the journey properties, not at the condition level. Where: "Implementation steps".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Navigate to Journey Management > Journeys and select Create Journey to create a new journey.
* **Success check:** In test mode, a profile with a Saturday or Sunday entry follows that path, waits, and receives the email on Monday at the specified hour. Emails for Monday-Friday entries are sent immediately without any wait.
* **Previous:** To implement this use case, you need a configured email channel surface: [email channel surface](/help/using/configuration/channel-surfaces.md); To implement this use case, you need a basic understanding of journey conditions: [journey conditions](/help/using/building-journeys/conditions.md)
* **Next:** Monitor the journey performance once the journey is published: [Journey reporting](/help/using/building-journeys/report-journey.md); Monitor the journey performance once the journey is published: [live reports](/help/using/reports/journey-live-report.md)

+++

<!-- ai-section-version: 1 | source-hash: 77931611 -->
