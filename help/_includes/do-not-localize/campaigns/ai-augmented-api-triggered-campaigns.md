---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** API triggered campaigns are created in Journey Optimizer and their execution is launched through an API call using the Interactive Message Execution REST API, to send marketing communications to an audience or transactional/operational messages to an individual.

**Intents:**

* Create an API triggered campaign in Journey Optimizer by following the key steps, from defining the campaign properties to triggering the campaign execution.
* Launch the execution of an API triggered campaign through an API call using the Interactive Message Execution REST API.
* Personalize messages using profile attributes and real-time context data in the trigger.
* View API-triggered campaign schedules in the unified Calendar menu.
* Find other Journey Optimizer APIs.

**Glossary:**

* **API triggered campaign** *(product-specific)*: A campaign that allows either for marketing communications to reach out to an audience at the right time, or for transactional/operational messages to an individual, like a password reset. Its execution is launched through an API call.
* **Trigger** *(product-specific)*: For an API triggered campaign, the trigger is a REST API payload. It can carry real-time context data used for personalization, in addition to profile attributes.
* **Interactive Message Execution REST API** *(product-specific)*: The API used to launch the execution of an API triggered campaign.

**Guardrails:**

* Available channels vary based on your licensing model and add-ons.
* Direct mail and the push Rapid delivery mode are not available in API triggered campaigns, and custom channels are not available in transactional API triggered campaigns.
* Journey Optimizer supports a peak volume of 500 transactional messages per second in campaigns. High throughput mode supports up to 5000 transactions per second, across all regions except Switzerland, with the High throughput transactional messaging add-on.
* The Throttle delivery option is not supported, in standard or High throughput mode. To limit the sending rate, pace your API calls upstream.
* For transactional API triggered campaigns, a single API call supports up to 20 unique recipients, and duplicate user IDs are not permitted.
* Contextual attributes passed in the API payload cannot exceed 200 KB, are always considered of type string, and are not stored against the profile.
* Decisioning based on context attributes is not supported in API triggered campaigns. This capability is available in Limited Availability. Contact your Adobe representative to gain access.
* Only one batch execution can run at a time for a campaign. If you trigger the campaign while a previous execution is still running, the API returns a 422 error.
* Generate a new x-request-id header value for every API call. If you reuse a value, the call can be treated as a duplicate and skipped, even when the calls target different campaigns.
* API calls fail outside the campaign start and end dates. The API call has a timeout of 60 seconds, with internal retries in case of unexpected timeouts.

**Prerequisites and permissions:**

* Check the campaign prerequisites listed in Get started with campaigns. Once these prerequisites are met, you can start creating your campaign.

**Terminology:**

* Canonical name: API triggered campaign — variants: API-triggered campaign
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer

**FAQ:**

* **How do I launch the execution of an API triggered campaign?** You first create an API triggered campaign in Journey Optimizer, and then launch its execution through an API call using the Interactive Message Execution REST API.
* **What data can personalize the messages of an API triggered campaign?** Personalization may involve not just profile attributes but also real-time context data in the trigger, which is a REST API payload.
* **What kinds of messages can an API triggered campaign send?** Marketing communications that reach out to an audience at the right time, or transactional/operational messages to an individual, like a password reset.
* **Where can I view API-triggered campaign schedules?** In the unified Calendar menu.
* **Is Decisioning based on context attributes supported in API triggered campaigns?** No. This capability is available in Limited Availability. Contact your Adobe representative to gain access.
* **Which channels can I use?** The supported channels are listed in the table of Channels in journeys & campaigns. Available channels vary based on your licensing model and add-ons.

**Related pages:**

* To find other Journey Optimizer APIs: [Work with Journey Optimizer APIs](/help/using/configuration/ajo-apis.md)
* To use the Calendar to view campaign schedules: [Learn how to use the Calendar](/help/using/start/calendar.md)
* For the table of supported channels: [Channels in journeys & campaigns](/help/using/channels/gs-channels.md)
* For the campaign prerequisites and the complete campaign creation workflow with type-specific guides: [Get started with campaigns](/help/using/campaigns/get-started-with-campaigns.md)
* Step 1 of API triggered campaign creation: [Define the campaign properties](/help/using/campaigns/api-triggered-campaign-properties.md)
* Step 2 of API triggered campaign creation: [Configure the campaign action](/help/using/campaigns/api-triggered-campaign-action.md)
* Step 3 of API triggered campaign creation: [Edit the campaign content](/help/using/campaigns/api-triggered-campaign-content.md)
* Step 4 of API triggered campaign creation: [Define the campaign audience](/help/using/campaigns/api-triggered-campaign-audience.md)
* Step 5 of API triggered campaign creation: [Schedule the campaign](/help/using/campaigns/api-triggered-campaign-schedule.md)
* Step 6 of API triggered campaign creation: [Review & activate the campaign](/help/using/campaigns/review-activate-api-triggered-campaign.md)
* Step 7 of API triggered campaign creation: [Trigger the campaign execution](/help/using/campaigns/trigger-campaigns.md)

**Personas:**

* **developer:** Can launch the execution of an API triggered campaign through an API call using the Interactive Message Execution REST API, once the campaign is created in Journey Optimizer. Can use real-time context data in the trigger, which is a REST API payload, in addition to profile attributes for personalization. Where: "About API triggered campaigns".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Check the campaign prerequisites before starting with campaigns.
* **Next:** To start creating the campaign once the prerequisites are met: [Define the campaign properties](/help/using/campaigns/api-triggered-campaign-properties.md)

+++

<!-- ai-section-version: 1 | source-hash: ca2a40c2 -->
