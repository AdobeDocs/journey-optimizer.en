---
solution: Journey Optimizer
product: journey optimizer
title: Work with API triggered campaigns
description: Learn how to trigger campaigns using Journey Optimizer APIs.
feature: Campaigns, API
topic: Content Management
role: Developer
level: Experienced
keywords: campaigns, API-triggered, REST, optimizer, messages
exl-id: 0ef03d33-da11-43fa-8e10-8e4b80c90acb
TQID: 'https://experienceleague.adobe.com/DNNZWQjgdcranVpuJV9WCKW8RRENVJ6iZnIt1k-Easc'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: a653cc2e-bc85-4353-a306-399e5b247978
    internal-label: Journey Optimizer campaigns
  - id: 629f438c-ea49-5ade-aa39-c2a256ff3036
    internal-label: API
subfeature_v2:
  - id: f7479fa1-474b-479d-8c98-f6cee5865a38
    internal-label: API triggered campaigns
  - id: ee67bd4a-25ee-4cdd-9eab-0d7549fde0c6
    internal-label: Campaign management
role_v2:
  - id: ff6a42d2-313e-452e-93a6-792e4fad9ff8
    internal-label: Developer
level_v2:
  - id: d378ca77-2da1-4f39-ad92-1917fe974a38
    internal-label: Experienced
topic_v2:
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
---
# Work with API triggered campaigns {#trigger-campaigns}

>[!BEGINSHADEBOX]

**On this page:** Create and launch API triggered campaigns through a REST API call so you can send real-time marketing and transactional messages using profile and contextual data.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="campaigns_overview_api_triggered"
>title="API triggered campaigns"
>abstract="**Transactional API triggered campaigns**<br/>Trigger real-time messages through API calls<br/><br/>**Marketing messages**<br/>Promotional content (requires opt-in, subject to business rules)<br/><br/>**Transactional messages**<br/>Service-related content (confirmation, alerts, not subject to marketing consent)<br/><br/>**Available channels**<br/>Email, Mobile messages, Push notifications, and custom channels (Marketing campaigns only)"

## About API triggered campaigns {#about}

API triggered campaigns allow either for marketing communications to reach out to an audience at the right time, or for transactional/operational messages to an individual like a password reset, where the need may involve personalization not just using profile attributes but also real-time context data in the trigger, which is a REST API payload.

To do this, you first need to create an API triggered campaign in Journey Optimizer, and then launch its execution through an API call using the [Interactive Message Execution REST API](https://developer.adobe.com/journey-optimizer-apis/references/messaging#tag/execution). To find other Journey Optimizer APIs, see [Work with Journey Optimizer APIs](../configuration/ajo-apis.md).

To view API-triggered campaign schedules, use the unified **[!UICONTROL Calendar]** menu. [Learn how to use the Calendar](../start/calendar.md).

➡️ [Discover this feature in video](#video) 

## Guardrails and limitations {#guardrails}

* **Channels** - Direct mail is not available for API-triggered campaigns, and custom channels are available for Marketing API-triggered campaigns only. Other available channels vary based on your licensing model and add-ons. For more information on the supported channels, refer to the table in this section: [Channels in journeys & campaigns](../channels/gs-channels.md#channels).

* **Push Rapid delivery** - The push [Rapid delivery mode](../push/create-push.md#rapid-delivery) is not available in API triggered campaigns.

* **Volume** - [!DNL Journey Optimizer] supports a peak volume of 500 transactional messages per second in campaigns. [High throughput mode](api-triggered-high-throughput.md#guardrails) supports up to 5000 transactions per second. It is available across all regions except Switzerland, with the High throughput transactional messaging add-on.

* **Throttling** - The **[!UICONTROL Throttle delivery]** option is not supported, in standard or High throughput mode. To limit the sending rate, pace your API calls upstream. [Learn more](api-triggered-campaign-schedule.md)

* **Recipients per call** - For transactional API triggered campaigns, a single API call supports up to 20 unique recipients, and duplicate user IDs are not permitted. [Learn more](api-triggered-campaign-audience.md)

* **Contextual data** - Contextual attributes passed in the API payload cannot exceed 200 KB, are always considered of type string, and are not stored against the profile. [Learn more](api-triggered-campaign-content.md#contextual)

* **Decisioning** - Decisioning based on context attributes is not supported in API triggered campaigns. This capability is available in Limited Availability. Contact your Adobe representative to gain access.

* **One audience execution at a time** - Only one batch execution can run at a time for a campaign. If you trigger the campaign while a previous execution is still running, the API returns a 422 error. [Learn more](trigger-campaigns.md#must-read)

* **Unique x-request-id** - Generate a new `x-request-id` header value for every API call. If you reuse a value, the call can be treated as a duplicate and skipped, even when the calls target different campaigns. [Learn more](trigger-campaigns.md#must-read)

* **Campaign dates and timeout** - API calls fail outside the campaign start and end dates. The API call has a timeout of 60 seconds, with internal retries in case of unexpected timeouts. [Learn more](trigger-campaigns.md#must-read)

## Key steps for API triggered campaigns creation {#steps}

Before starting with campaigns, check the following prerequisites listed [in this section](get-started-with-campaigns.md#prerequisites). Once these prerequisites are met, you can start creating your campaign:

1. [Define the campaign properties](api-triggered-campaign-properties.md)
1. [Configure the campaign action](api-triggered-campaign-action.md)
1. [Edit the campaign content](api-triggered-campaign-content.md)
1. [Define the campaign audience](api-triggered-campaign-audience.md)
1. [Schedule the campaign](api-triggered-campaign-schedule.md)
1. [Review & activate the campaign](review-activate-api-triggered-campaign.md)
1. [Trigger the campaign execution](trigger-campaigns.md)

Learn more about the [complete campaign creation workflow with type-specific guides →](get-started-with-campaigns.md#workflow)

## How-to videos {#video}

Learn how to create a campaign and trigger it from an external system based on user interactions, using the Interactive Message Execution REST API.

>[!VIDEO](https://video.tv.adobe.com/v/3425358?quality=12)

{{$include /help/_includes/do-not-localize/campaigns/ai-augmented-api-triggered-campaigns.md}}
