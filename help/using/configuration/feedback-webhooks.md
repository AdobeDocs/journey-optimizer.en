---
solution: Journey Optimizer
product: journey optimizer
title: Create feedback webhooks for API triggered campaigns in Journey Optimizer
description: Learn how to create feedback webhooks for API triggered campaigns in Journey Optimizer.
feature: Channel Configuration
topic: Administration
role: Admin
level: Experienced
exl-id: a46f29a4-5115-4feb-8b2c-751765be2b36
TQID: 'https://experienceleague.adobe.com/RPopgwZfOcaw-uHvqVnforixMTAH57urwF2ViaZQemQ'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: bb359667-ec7d-4d4b-8663-5850fc219d32
    internal-label: Administration
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
  - id: fe338112-e2ce-4876-8989-fc4d497613f1
    internal-label: Email
subfeature_v2:
  - id: cf64c7f6-7428-4ae5-b158-8df9771f38f4
    internal-label: Channel configurations
  - id: 3c5473a1-8c61-58ed-83fe-e928ccbe0743
    internal-label: Channel Configuration
role_v2:
  - id: c66ffd68-0f65-42bb-aa23-b4020f12e0bd
    internal-label: Admin
level_v2:
  - id: d378ca77-2da1-4f39-ad92-1917fe974a38
    internal-label: Experienced
topic_v2:
  - id: eddd9b14-83bd-4ff4-9072-54a4a484abb7
    internal-label: Administration
---
# Create feedback webhooks for API triggered campaigns {#webhooks}

>[!CONTEXTUALHELP]
>id="ajo_channels_feedback_webhook_settings_configuration"
>title="Basic Configuration"
>abstract="In this section, enter a descriptive name to identify the webhook and select the channel(s) for which this webhook should receive feedback (Email and/or Mobile). In the Webhook URL field, provide the HTTPS endpoint where feedback events must be delivered."

>[!CONTEXTUALHELP]
>id="ajo_channels_feedback_webhook_settings_create"
>title="Feedback Webhooks"
>abstract="Feedback webhooks allows you to receive real-time feedback on the execution status of messages sent with transactional API triggered campaigns. Only one webhook configuration per Organization + sandbox combination is allowed."

>[!BEGINSHADEBOX]

**On this page:** Learn how to create and configure feedback webhooks that deliver real-time message status updates to your systems for transactional API-triggered campaigns in Adobe Journey Optimizer.

>[!ENDSHADEBOX]

Feedback webhooks allow you to receive real-time status updates for messages sent through transactional API triggered campaigns. By configuring a webhook, you can automatically receive delivery outcomes directly to your systems, enabling monitoring, logging, and automated processing.  

You can manage webhook configurations from the **[!UICONTROL Administration]** / **[!UICONTROL Channels]** / **[!UICONTROL Feedback webhook settings]** menu. 

![Feedback Webhooks page in the Feedback webhook settings menu](assets/webhook-list.png)  

>[!NOTE]
>Only one webhook configuration per **Organization + sandbox** combination is allowed.  

## Create a feedback webhook {#feedback-webhook}

>[!CONTEXTUALHELP]
>id="ajo_channels_feedback_webhook_settings_authentication"
>title="Authentication"
>abstract="If your endpoint requires JWT authentication, select **JWT Authentication** from the list and provide the required details."

>[!CONTEXTUALHELP]
>id="ajo_channels_feedback_webhook_settings_header_parameters"
>title="Header Parameters"
>abstract="In this section, you can configure additional custom headers to be sent with each webhook request."

>[!CONTEXTUALHELP]
>id="ajo_channels_feedback_webhook_relay_url"
>title="Relay URL"
>abstract="The HTTPS endpoint Journey Optimizer calls to deliver events for this webhook, including delivery-status updates and, where enabled, inbound Mobile messages relayed as-is."

To create a webhook, follow these steps:  

1. Navigate to **[!UICONTROL Administration]** / **[!UICONTROL Channels]** / **[!UICONTROL Feedback webhook settings]**. 

1. Click **Create Feedback Webhook**.

1. In the **[!UICONTROL Basic Configuration]** section, provide the following details:

    ![Basic Configuration section of the Create feedback webhook page](assets/webhook-config.png)

    * **Webhook Name** - Enter a descriptive name to identify the webhook.  
    * **Channels** - Select the channel(s) for which this webhook should receive feedback (Email and/or Mobile).  
    * **Webhook URL** - Provide the HTTPS endpoint where feedback events must be delivered.

1. In the **[!UICONTROL Authentication]** section, select the authentication method:  

    ![Authentication section with JWT Authentication selected for a feedback webhook](assets/webhook-authentication.png)  

    * **No Authentication** – No authentication headers are added.  
    * **JWT Authentication** – Provide the required details if your endpoint requires JWT authentication.  

1. In the **[!UICONTROL Header Parameters]** section, configure additional custom headers to be sent with each webhook request.

    ![Header Parameters section of the Create feedback webhook page](assets/webhook-header.png)  

1. Click **[!UICONTROL Submit]** to save the configuration.

>[!NOTE]
>
>You can edit a webhook at any time. To do so, open it from the inventory then click the **[!UICONTROL Edit]** button.

## Webhook payload structure

After a message execution, **[!DNL Journey Optimizer]** sends the following payload to the configured endpoint.

For the definition of the message feedback event fields, such as `messageExclusion`, see the [Adobe Journey Optimizer Schema Reference](https://experienceleague.adobe.com/en/tools/ajo-schemas){target="_blank"}.

The payload includes the following campaign and Mobile delivery details:

* **`messageExecution.campaignType`** - Type of campaign: `Scheduled` or `ApiTriggered`.
* **`messageDeliveryFeedback.encoding`** - SMS encoding reported by the provider, such as `GSM` or `UNICODE`.
* **`messageDeliveryFeedback.numberOfMessageParts`** - Number of SMS parts (segments) the message was split into, sent as a string.
* **`messageDeliveryFeedback.deliveryTimestamp`** - Provider-reported event time in ISO-8601 format.

>[!NOTE]
>
>The `encoding`, `numberOfMessageParts`, and `deliveryTimestamp` fields are currently populated only for the Sinch SMS provider. Fields without a value are sent as `null`.

### Email sample payload

```json
{
  "requestId": "8NoByJneShCdCGRnrGS1t1m3CdA73dhR",
  "imsOrg": "myImsOrg",
  "sandbox": {
    "id": "068abf40-575e-11ea-8512-9b1bfdb82603",
    "name": "prod"
  },
  "channel": "email",
  "eventType": "message.feedback",
  "messageExecution": {
    "messageExecutionID": "HUMA-26362805",
    "messageType": "transactional",
    "campaignID": "16f24a15-7e21-477c-848a-d5695ca7f137",
    "campaignVersionID": "2ca10c10-56dd-4505-87cd-fa5da84e7a5d",
    "campaignType": "ApiTriggered"
  },
  "messageDeliveryFeedback": {
    "feedbackStatus": {
      "value": "bounce"
    },
    "offers": null,
    "messageExclusion": null,
    "messageFailure": {
      "category": "sync",
      "type": "Ignored",
      "code": "25",
      "reason": "Admin Failure"
    },
    "retryCount": 0,
    "encoding": null,
    "numberOfMessageParts": null,
    "deliveryTimestamp": null
  },
  "identityMap": {
    "email": [
      {
        "id": "john.doe@luma.com",
        "primary": true
      }
    ]
  }
}

```

### SMS sample payload

The following example shows delivery feedback for an SMS message sent through Sinch:

```json
{
  "requestId": "4f1c2d9e-...",
  "imsOrg": "XXXX@AdobeOrg",
  "sandbox": {
    "id": "...",
    "name": "prod"
  },
  "channel": "sms",
  "eventType": "message.feedback",
  "channelContext": {
    "profileAddress": null,
    "profileNumber": "+15555550123"
  },
  "messageExecution": {
    "messageExecutionID": "UMA-...",
    "messageType": "marketing",
    "campaignID": "...",
    "campaignVersionID": "...",
    "messageID": "...",
    "messageProfileID": "...",
    "campaignType": "ApiTriggered"
  },
  "messageDeliveryFeedback": {
    "feedbackStatus": {
      "value": "delivered"
    },
    "offers": null,
    "messageExclusion": null,
    "messageFailure": null,
    "retryCount": null,
    "responseCode": null,
    "responseDurationMillis": null,
    "encoding": "GSM",
    "numberOfMessageParts": "2",
    "deliveryTimestamp": "2026-10-06T18:22:41.512Z"
  },
  "identityMap": {
    "Phone": [
      {
        "id": "+15555550123"
      }
    ]
  }
}
```

The webhook can capture the following events:

* Sent
* Delivered
* Bounce (see example above)
* Errors

Every incoming request also includes a unique `requestId` that is sent back to the webhook.

## Next steps {#next}

Once a feedback webhook has been created, you can enable it when configuring a **transactional API triggered campaign** audience. Learn more in this section: [Enable webhooks](../campaigns/api-triggered-campaign-audience.md#webhook)

{{$include /help/_includes/do-not-localize/configuration/ai-augmented-feedback-webhooks.md}}
