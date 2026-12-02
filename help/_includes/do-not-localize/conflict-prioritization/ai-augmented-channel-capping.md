---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Channel rule sets let you set frequency caps by channel and communication type, so you can limit how many messages a profile receives and avoid overloading customers with similar messages.

**Intents:**

* Create a channel capping rule in an existing rule set with the "channel" domain, or in a new rule set created with "Channel" selected from the Rule Set Domain drop-down.
* Set the Capping count, the Reset capping frequency and the Every value of a channel capping rule.
* Select one or several channels for a rule (Email, Mobile message, Push notification, Direct mail, WhatsApp, or any custom channel you have created) to apply capping across all selected channels as a total count.
* Apply an activated rule set to a journey or campaign message with Add Business Rule in the content edition screen.
* View the number of profiles excluded from delivery in the Customer Journey Analytics report and in the Live report, where frequency rules are listed as a possible reason for users excluded from delivery.

**Glossary:**

* **Channel rule set** *(product-specific)*: A rule set that applies capping rules to communication channels, for example to not send more than 1 email or mobile communication per day.
* **Domain** *(product-specific)*: The rule set information shown in the Domain column of the rule sets list. Channel capping rules can only be added to rule sets with the "channel" domain.
* **Category** *(product-specific)*: The field of a rule that specifies the category of message the rule applies to.
* **Capping count** *(product-specific)*: The field that sets the maximum number of messages that can be sent to an individual user profile each month, week, day or hour, according to the selection in the following fields.
* **Reset capping frequency** *(product-specific)*: The drop-down list where you select whether the capping is applied hourly, daily, weekly or monthly. The frequency cap is based on the selected calendar period and is reset at the beginning of the corresponding time frame.
* **Every** *(product-specific)*: The field that repeats the frequency capping rule over multiple hours, days, weeks or months, depending on the specified duration (for example, apply the frequency capping rule for 2 weeks).

**Guardrails:**

* The profile counter value updates once the communication is delivered.
* You can create up to 10 active local rule sets for each channel domain and for the journey domain.
* For now, the Category field is read-only, as only the Marketing category is available.
* Make sure you enter an Every value that matches the selected duration type: 1-23 for Hourly, 1-30 for Daily, 1-4 for Weekly, and 1-3 for Monthly.
* Only activated rule sets display in the list of rule sets you can select for a message.
* Several rules can apply to the same channel, but once the lower cap is reached, the profile is excluded from the next deliveries.
* Once a profile's frequency cap is reached, there is no way to reset the counter until the next period. Deactivating a rule allows capped profiles to receive messages, but it does not remove or delete any counter increments.
* Before activating a journey or campaign, make sure you schedule its execution at least 10 minutes into the future. If you activate the campaign immediately, the rule set counter values do not populate on the profiles of the recipients, and the message is not counted toward their frequency capping rules for the custom rule sets.
* The capping may not work correctly for journeys and campaigns activated immediately and for API triggered campaigns.

**Applicability:**

* Channel capping works for all identity namespaces selected while authoring a campaign or journey. Capping is applied independently per namespace: profile counters are tracked separately for each namespace, so capping on one namespace does not affect capping on any other namespace.
* Frequency capping rules also apply when sending proofs.

**Terminology:**

* Canonical name: Customer Journey Analytics — Acronym: CJA

**FAQ:**

* **When does each frequency cap expire?** Hourly: the counter resets at the beginning of each time window. Daily: valid until 23:59:59 UTC, then resets to 0 at the start of the next day. Weekly: valid until Saturday 23:59:59 UTC of that week, regardless of when the rule was created. Monthly: valid until the last day of the month at 23:59:59 UTC.
* **How do time windows work for a cap of several hours?** For a 1-hour frequency cap, the counter resets every hour, coinciding with the end of a UTC hour. For caps of several hours, the time windows are fixed and start at the hour (UTC) when the rule was created.
* **What happens when several channels are selected in one rule?** Capping applies across all selected channels as a total count.
* **Why schedule a journey or campaign at least 10 minutes into the future?** It allows sufficient time to populate the counter values on the profile for the business rule you selected.
* **Can a frequency rule be tested on a profile that already reached its cap?** Once a profile's frequency cap is reached, there is no way to reset the counter until the next period, so it is recommended to use a newly created test profile.

**Troubleshooting:**

* Proofs show as finished but no email is delivered: the test profile has already reached the frequency cap limit.

**Examples:**

* Communication types: create one rule set to limit the number of promotional communications sent to your customers and another rule set to limit the number of newsletters, then apply either rule set depending on the type of campaign that you are creating.
* Hourly windows: with a 6-hour cap on a rule created at 22:21 UTC, the windows are 22:00-04:00, 04:00-10:00, 10:00-16:00 and 16:00-22:00 UTC, so two emails sent at 14:25 and 16:45 UTC can both be delivered.
* Weekly expiry: if the rule is created on Thursday, the rule is valid until Saturday at 23:59:59.
* Monthly expiry: the monthly expiration for January is 01-31 23:59:59 UTC.
* Every field: for a 2-day frequency cap, the counter resets to 0 every two days at midnight UTC.
* Total count across channels: with capping set to 5 and both the Email and Mobile message channels selected, a profile that has already received 3 marketing emails and 2 marketing mobile messages for the selected period is excluded from the very next delivery of any marketing email or mobile message.

**Best practices:**

* When sending large volumes of communications, the recipient can get the email minutes or even hours after the initiation of the communication, which matters when a recipient receives two communications close together. Spacing communications apart by at least two hours where possible is suggested, to give sufficient time for the recipient to receive the communication and the counter value to update.
* When testing frequency rules, it is recommended to use a newly created test profile.

**Related pages:**

* To select a custom channel in a channel capping rule: [custom channel](/help/using/custom-channel/get-started-custom-channel.md)
* To activate the rule set and the rule when the capping rule is ready: [Learn how to activate rule sets](/help/using/conflict-prioritization/rule-sets.md)
* To view the number of profiles excluded from delivery: [Customer Journey Analytics report](/help/using/reports/report-gs-cja.md)
* To view frequency rules listed as a possible reason for users excluded from delivery: [Live report](/help/using/reports/live-report.md)
* To test frequency rules with a newly created profile: [test profile](/help/using/audience/creating-test-profiles.md)
* To understand that frequency capping rules also apply to proofs: [proofs](/help/using/content-management/proofs.md)

**Personas:**

* **marketer:** Can create a channel capping rule with Add Rule in a rule set with the "channel" domain. Can set the Capping count of the rule. Can select in the Reset capping frequency drop-down list whether the capping is applied hourly, daily, weekly or monthly. Can use the Every field to repeat the frequency capping rule over multiple hours, days, weeks or months. Can select several channels to apply capping across all selected channels as a total count. Can apply an activated rule set to a journey or campaign message with Add Business Rule in the content edition screen. Can view the number of profiles excluded from delivery in the Customer Journey Analytics report. Can view frequency rules listed as a possible reason for users excluded from delivery in the Live report. The page states that the capping may not work correctly for journeys and campaigns activated immediately and API triggered campaigns. Where: "Create a channel capping rule".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Access the Rules sets list, then select Create rule set.
* **Next:** When the capping rule is ready to be applied to messages, activate the rule set and the rule where it has been added: [Learn how to activate rule sets](/help/using/conflict-prioritization/rule-sets.md)

+++

<!-- ai-section-version: 1 | source-hash: 2ae4facc -->
