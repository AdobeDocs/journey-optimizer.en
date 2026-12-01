---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Use the Schedule tab to define the campaign schedule of an API triggered campaign, with start and end dates.

**Intents:**

* Send the message of an API triggered campaign at a specified date and time instead of right after the campaign is triggered.
* Specify when an API triggered campaign should stop being executed.
* Ensure that the start date and time align with the desired first delivery when scheduling campaigns in Adobe Journey Optimizer.
* Limit the sending rate of an API triggered campaign by pacing the API calls upstream.

**Glossary:**

* **Campaign start** *(product-specific)*: The option in the Schedule tab used to specify a date and time at which the message should be sent, when you do not want to execute the API triggered campaign right after it is triggered.
* **Campaign end** *(product-specific)*: The option in the Schedule tab that allows you to specify when a campaign should stop being executed.

**Guardrails:**

* Outside of the dates specified with Campaign start and Campaign end, the campaign will not be executed.
* The Throttle delivery option is not supported for API triggered campaigns, in standard or High throughput mode.
* For API triggered campaigns, a Delivery rate entered in the Delivery settings section is not applied.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: none

**FAQ:**

* **When do API triggered campaigns start and end by default?** By default, API triggered campaigns start once they are triggered, and end as soon as the message has been sent once.
* **How do I send the message at a later date and time instead of right after the campaign is triggered?** Use the Campaign start option to specify a date and time at which the message should be sent.
* **Is the campaign executed outside of the specified dates?** No. Outside of the specified dates, the campaign will not be executed.
* **Can I use the Throttle delivery option for an API triggered campaign?** No. The Throttle delivery option is not supported for API triggered campaigns, in standard or High throughput mode, and a Delivery rate entered in the Delivery settings section is not applied.
* **How do I limit the sending rate of an API triggered campaign?** Pace your API calls upstream.

**Related pages:**

* To review and activate the campaign once its configuration and content are ready: [Review & activate the API triggered campaign](/help/using/campaigns/review-activate-api-triggered-campaign.md)

**Personas:**

* **developer:** Can use the Campaign start option to specify a date and time at which the message should be sent. Can use the Campaign end option to specify when a campaign should stop being executed. Can limit the sending rate by pacing the API calls upstream. The page states that the Throttle delivery option is not supported for API triggered campaigns, in standard or High throughput mode. Where: "Set start and end dates".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Use the Schedule tab to define the campaign schedule.

+++

<!-- ai-section-version: 1 | source-hash: 18e4707c -->
