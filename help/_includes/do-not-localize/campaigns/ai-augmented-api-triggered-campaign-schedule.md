---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Use the Schedule tab of an API triggered campaign to set the Campaign start and Campaign end dates, and know which rate control settings do not apply to these campaigns.

**Intents:**

* Define the schedule of an API triggered campaign in the Schedule tab.
* Send the message at a specific date and time instead of right after the campaign is triggered.
* Specify when an API triggered campaign should stop being executed.
* Know which rate control settings are not supported or not applied for API triggered campaigns.

**Glossary:**

* **Schedule tab** *(product-specific)*: The tab used to define the schedule of an API triggered campaign.
* **Campaign start** *(product-specific)*: The option to specify a date and time at which the message should be sent, when you do not want to execute the campaign right after it is triggered.
* **Campaign end** *(product-specific)*: The option to specify when a campaign should stop being executed. Outside of the specified dates, the campaign is not executed.

**Guardrails:**

* The Throttle delivery option is not supported for API triggered campaigns, in standard or High throughput mode.
* A Delivery rate entered in the Delivery settings section is not applied to API triggered campaigns.

**Terminology:**

* Canonical name: API triggered campaign.
* Canonical name: Adobe Journey Optimizer — Acronym: AJO.

**FAQ:**

* **What happens if I do not set a schedule?** By default, API triggered campaigns start once they are triggered, and end as soon as the message has been sent once.
* **How do I send the message later than the trigger?** Use the Campaign start option to specify a date and time at which the message should be sent.
* **Is the campaign executed outside of the Campaign start and Campaign end dates?** No. Outside of the specified dates, the campaign is not executed.
* **Can I use Throttle delivery or a Delivery rate to limit the sending rate of an API triggered campaign?** No. Throttle delivery is not supported, in standard or High throughput mode, and a Delivery rate entered in the Delivery settings section is not applied. Pace your API calls upstream instead.

**Best practices:**

* When scheduling campaigns in Adobe Journey Optimizer, ensure your start date and time aligns with the desired first delivery.
* To limit the sending rate of an API triggered campaign, pace your API calls upstream.

**Related pages:**

* For other guardrails and limitations of API triggered campaigns: [API triggered campaign guardrails](/help/using/campaigns/api-triggered-campaigns.md)

**Personas:**

* **developer:** Can limit the sending rate of an API triggered campaign by pacing API calls upstream. The page states that Throttle delivery is not supported and a Delivery rate entered in the Delivery settings section is not applied. Where: "Set rate control".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Use the Campaign start option in the Schedule tab to specify a date and time at which the message should be sent.
* **Next:** Once your campaign configuration and content are ready, you can review and activate it: [Review & activate the API triggered campaign](/help/using/campaigns/review-activate-api-triggered-campaign.md)

+++

<!-- ai-section-version: 1 | source-hash: 68131d6a -->
