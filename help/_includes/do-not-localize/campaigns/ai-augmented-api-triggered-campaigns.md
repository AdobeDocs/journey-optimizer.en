---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** API triggered campaigns let you create a campaign in Journey Optimizer and launch its execution through a REST API call, for marketing communications or transactional/operational messages that can be personalized with profile attributes and real-time context data.

**Intents:**

* Create an API triggered campaign in Journey Optimizer and launch its execution through an API call.
* Send marketing communications to an audience at the right time, or transactional/operational messages to an individual, such as a password reset.
* Personalize messages with profile attributes and real-time context data passed in the REST API payload.
* Check the channels, volume, recipients, contextual data and execution limits before triggering a campaign.
* View API-triggered campaign schedules in the unified Calendar menu.
* Follow the key steps to create, activate and trigger an API triggered campaign.

**Glossary:**

* **API triggered campaign** *(product-specific)*: A campaign created in Journey Optimizer whose execution is launched through an API call.
* **Interactive Message Execution REST API** *(product-specific)*: The REST API used to launch the execution of an API triggered campaign.
* **Real-time context data** *(product-specific)*: Context data in the trigger, which is a REST API payload, used for personalization in addition to profile attributes. Contextual attributes are passed in the API payload.
* **High throughput mode** *(product-specific)*: A mode of API triggered campaigns that supports higher transaction volumes than standard mode; see Guardrails.
* **Marketing communications**: Communications sent through an API triggered campaign to reach out to an audience at the right time.
* **Transactional messages** *(product-specific)*: Transactional/operational messages sent to an individual, like a password reset.

**Guardrails:**

* **Channels:** Direct mail is not available for API-triggered campaigns. Custom channels are available for Marketing API-triggered campaigns only. Other available channels vary based on your licensing model and add-ons.
* **Push Rapid delivery:** The push Rapid delivery mode is not available in API triggered campaigns.
* **Volume:** Journey Optimizer supports a peak volume of 500 transactional messages per second in campaigns. High throughput mode supports up to 5000 transactions per second. High throughput mode is available across all regions except Switzerland, with the High throughput transactional messaging add-on.
* **Throttling:** The Throttle delivery option is not supported, in standard or High throughput mode. To limit the sending rate, pace your API calls upstream.
* **Recipients per call:** For transactional API triggered campaigns, a single API call supports up to 20 unique recipients. Duplicate user IDs are not permitted.
* **Contextual data:** Contextual attributes passed in the API payload cannot exceed 200 KB (hard limit). They are always considered of type string and are not stored against the profile.
* **Decisioning:** Decisioning based on context attributes is not supported in API triggered campaigns. This capability is available in Limited Availability. Contact your Adobe representative to gain access.
* **One audience execution at a time:** Only one batch execution can run at a time for a campaign. If you trigger the campaign while a previous execution is still running, the API returns a 422 error.
* **Unique x-request-id:** Generate a new `x-request-id` header value for every API call. If you reuse a value, the call can be treated as a duplicate and skipped, even when the calls target different campaigns.
* **Campaign dates and timeout:** API calls fail outside the campaign start and end dates. The API call has a timeout of 60 seconds, with internal retries in case of unexpected timeouts.

**Terminology:**

* Canonical name: API triggered campaign. Variants: API-triggered campaign.
* Do not confuse: marketing communications (reach out to an audience at the right time) ≠ transactional/operational messages (sent to an individual, like a password reset).
* Do not confuse: Marketing API-triggered campaign ≠ transactional API triggered campaign.
* Do not confuse: standard mode ≠ High throughput mode (separate volume limits, see Guardrails).

**FAQ:**

* **Can I use the Throttle delivery option in an API triggered campaign?** No. It is not supported, in standard or High throughput mode. To limit the sending rate, pace your API calls upstream.
* **What happens if I trigger the campaign while a previous execution is still running?** Only one batch execution can run at a time for a campaign, so the API returns a 422 error.
* **How many recipients can a single API call target?** For transactional API triggered campaigns, a single API call supports up to 20 unique recipients, and duplicate user IDs are not permitted.
* **Can I reuse an x-request-id value?** No. Generate a new `x-request-id` header value for every API call, or the call can be treated as a duplicate and skipped.
* **Where can I view API-triggered campaign schedules?** Use the unified Calendar menu.
* **Is the push Rapid delivery mode available in API triggered campaigns?** No. It is not available in API triggered campaigns.

**Related pages:**

* To find other Journey Optimizer APIs: [Work with Journey Optimizer APIs](/help/using/configuration/ajo-apis.md)
* To view API-triggered campaign schedules: [Learn how to use the Calendar](/help/using/start/calendar.md)
* For the supported channels: [Channels in journeys & campaigns](/help/using/channels/gs-channels.md)
* For the push mode that is not available in API triggered campaigns: [Rapid delivery mode](/help/using/push/create-push.md)
* For the High throughput mode guardrails: [High throughput mode](/help/using/campaigns/api-triggered-high-throughput.md)
* For the campaign prerequisites and the complete creation workflow: [complete campaign creation workflow with type-specific guides](/help/using/campaigns/get-started-with-campaigns.md)
* To define the campaign properties: [Define the campaign properties](/help/using/campaigns/api-triggered-campaign-properties.md)
* To configure the campaign action: [Configure the campaign action](/help/using/campaigns/api-triggered-campaign-action.md)
* To edit the campaign content and contextual attributes: [Edit the campaign content](/help/using/campaigns/api-triggered-campaign-content.md)
* To define the campaign audience and recipients per call: [Define the campaign audience](/help/using/campaigns/api-triggered-campaign-audience.md)
* To schedule the campaign and pace the sending rate: [Schedule the campaign](/help/using/campaigns/api-triggered-campaign-schedule.md)
* To review and activate the campaign: [Review & activate the campaign](/help/using/campaigns/review-activate-api-triggered-campaign.md)
* To trigger the campaign execution, and for execution, x-request-id, dates and timeout details: [Trigger the campaign execution](/help/using/campaigns/trigger-campaigns.md)

**Personas:**

* **developer:** Can launch the execution of an API triggered campaign through an API call using the Interactive Message Execution REST API. Can pass real-time context data in the REST API payload to personalize messages with profile attributes and context data. Can generate a new `x-request-id` header value for every API call. The page states that contextual attributes passed in the API payload cannot exceed 200 KB and are always considered of type string. Where: "Guardrails and limitations".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Create an API triggered campaign in Journey Optimizer, then launch its execution through an API call.
* **Previous:** Before starting with campaigns, check the campaign prerequisites: [complete campaign creation workflow with type-specific guides](/help/using/campaigns/get-started-with-campaigns.md)
* **Next:** Once the prerequisites are met, start creating your campaign by defining its properties: [Define the campaign properties](/help/using/campaigns/api-triggered-campaign-properties.md); After you review and activate the campaign, trigger its execution: [Trigger the campaign execution](/help/using/campaigns/trigger-campaigns.md)

+++

<!-- ai-section-version: 1 | source-hash: 567c9b93 -->
