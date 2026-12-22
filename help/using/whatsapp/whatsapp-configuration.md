---
solution: Journey Optimizer
product: journey optimizer
title: Configure the WhatsApp channel
description: Learn how to configure your environment to send WhatsApp messages with Journey Optimizer
feature: Whatsapp, Channel Configuration
role: Admin
level: Intermediate
exl-id: d1f40cd8-f311-4df6-b401-8858095cef3e
TQID: 'https://experienceleague.adobe.com/Csk1JNk8W6SGjoga5chRRE7-LUzUKK-X8sZcwszCxRE'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: d0a62d3c-b79e-47e4-929e-40ef3cffa037
    internal-label: Communication channels
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
  - id: bb359667-ec7d-4d4b-8663-5850fc219d32
    internal-label: Administration
subfeature_v2:
  - id: e30b0a1a-b594-47b8-af94-1e3a2be6df11
    internal-label: Get started
  - id: b8df23d2-98a2-4406-86cc-2babe8728d36
    internal-label: WhatsApp channel
  - id: cf64c7f6-7428-4ae5-b158-8df9771f38f4
    internal-label: Channel configurations
  - id: 3c5473a1-8c61-58ed-83fe-e928ccbe0743
    internal-label: Channel Configuration
role_v2:
  - id: c66ffd68-0f65-42bb-aa23-b4020f12e0bd
    internal-label: Admin
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
topic_v2:
  - id: aa2f3246-cb95-4b30-8899-fdf7d73550cc
    internal-label: Reporting
  - id: c1579802-ddd4-4214-8a91-97b2066abe11
    internal-label: Troubleshooting
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
  - id: eddd9b14-83bd-4ff4-9072-54a4a484abb7
    internal-label: Administration
  - id: f4e6943a-c91a-4134-a2c7-f4f20cfff2f0
    internal-label: Privacy
---
# Get started with WhatsApp configuration {#whatsapp-config}

>[!BEGINSHADEBOX]

**On this page:** Set up WhatsApp API credentials, webhooks, and a channel configuration to connect your WhatsApp Business account, so your environment is ready to send WhatsApp messages with Journey Optimizer.

>[!ENDSHADEBOX]

Before sending your WhatsApp message, you must configure your Adobe Journey Optimizer environment and associate with your WhatsApp account. To perform this:

1. [Create your WhatsApp API credentials](#WhatsApp-credentials)
1. [Create your WhatsApp Webhooks](#WhatsApp-webhook)
1. [Create your WhatsApp configuration](#WhatsApp-configuration)

These steps must be performed by an Adobe Journey Optimizer [System Administrator](../start/path/administrator.md).

## Create WhatsApp API credentials {#whatsapp-credentials}

>[!CONTEXTUALHELP]
>id="ajo_admin_whatsapp_config_name"
>title="Name"
>abstract="Enter a unique name for this API credential set. You will select it when you configure WhatsApp webhooks and channel configurations."

>[!CONTEXTUALHELP]
>id="ajo_admin_whatsapp_config_api_token"
>title="API Token"
>abstract="Use a Meta access token from a System User in the same Business Manager as your WhatsApp assets. This user needs whatsapp_business_management, whatsapp_business_messaging, and business_management permissions, plus asset-level access to your WhatsApp Business Account. Meta tokens expire after about 60 days, renew the token before it lapses."

>[!CONTEXTUALHELP]
>id="ajo_admin_whatsapp_config_business_account_id"
>title="Business Account ID"
>abstract="Enter your Meta Business portfolio ID, also called the Business Manager ID. Do not enter your WhatsApp Business Account ID in this field."

To create the API credentials used by your WhatsApp configurations, follow these steps:

1. In the left rail, browse to **[!UICONTROL Administration]** `>` **[!UICONTROL Channels]** and select the **[!UICONTROL API Credentials]** menu. Click the **[!UICONTROL Create new API credentials]** button.

1. Configure your API credentials, as detailed below:

    * **API Token**: Enter your API token. Learn more in [Meta Documentation](https://developers.facebook.com/blog/post/2022/12/05/auth-tokens/)
    * **Business Account ID**: Enter the unique number related to your business portfolio. Learn more in [Meta Documentation](https://www.facebook.com/business/help/1181250022022158?id=180505742745347).

    ![WhatsApp Credentials Initial Setup form for new API credentials](assets/whatsapp-api.png)

1. Click **[!UICONTROL Continue]**.

1. Choose the **WhatsApp Business Account** you want to connect to your WhatsApp API credentials.

    ![Select Business Account drop-down on the Create WhatsApp API credentials page](assets/whatsapp-api-2.png)

1. Select the **Sender name** used to send your WhatsApp messages.

1. Your phone number settings are automatically filled:

    * **Quality Rating**: reflects customer feedback on messages sent in the past 24 hours.
        * Green: High quality
        * Yellow: Medium quality
        * Red: Low quality
        
        Learn more about [Quality rating](https://www.facebook.com/business/help/766346674749731#)

    * **Throughput**: indicates the rate at which your phone number can send messages.

1. Click **[!UICONTROL Submit]** when you have finished the configuration of your API credentials.

After creating and configuring your API credential, you now need to create your Webhook for WhatsApp messages. [Learn more](#whatsapp-webhook)

## Create Webhook {#WhatsApp-webhook}

>[!CONTEXTUALHELP]
>id="ajo_admin_whatsapp_webhook_inbound_keyword_category"
>title="Inbound keyword category"
>abstract="<b>Opt-In</b>: sends your defined auto-response when a user subscribes. <br/><b>Opt-Out</b>: sends your defined auto-response when a user unsubscribes. <br/><b>Help</b>:  sends your defined auto-response when a user requests help or support. <br/><b>Default</b>: sends your fallback auto-response when no keywords match.."

>[!CONTEXTUALHELP]
>id="ajo_admin_whatsapp_webhook_inbound_keyword"
>title="Enter your keywords"
>abstract="You can define keywords to trigger specific auto-responses based on what users text. Keywords are not case-sensitive, e.g., stop and STOP are treated the same."

>[!CONTEXTUALHELP]
>id="ajo_admin_whatsapp_webhook_webhook_url"
>title="Callback URL"
>abstract="The validation request and webhook notifications for this object are sent to the specified URL."

>[!CONTEXTUALHELP]
>id="ajo_admin_whatsapp_webhook_verify_token"
>title="Verify Token"
>abstract="The token that Meta echoes back to confirm and verify the callback URL during the verification process."

>[!NOTE]
>
>Without specified opt-in or opt-out keywords, standard consent messages are not enabled.

Once your WhatsApp API credentials have been successfully created, you can now configure Webhooks to:

* **Capture inbound responses** for managing opt-in and opt-out consent
* **Receive delivery reports** such as read receipts (where available) and message delivery status
* **Enable tracking events** for analytics and reporting in Adobe Experience Platform datasets

>[!NOTE]
>
>* Delivery feedback (the statuses available depend on the provider and event) is captured in the **AJO Message Feedback Event Dataset**.
>* Inbound interactions (responses, reactions, quick replies, and WhatsApp Flow template submissions) are captured in the **AJO Channel Tracking Event Dataset**, under the `whatsAppChannelContext` field group.
>
>A profile must have at least one message sent from [!DNL Journey Optimizer] before incoming messages are captured. [Learn more](../data/get-started-datasets.md#system-datasets)

For WhatsApp delivery analysis, use the normalized `messageDeliveryfeedback.feedbackStatus` field in the AJO Message Feedback Event Dataset. The statuses available depend on the provider and event. For the field paths and values, see the [Adobe Journey Optimizer Schema Reference](https://experienceleague.adobe.com/en/tools/ajo-schemas){target="_blank"}.

The WhatsApp-specific `whatsAppChannelContext.status.feedbackStatus` field represents send-level status. Provider-specific statuses can be available in `whatsAppChannelContext.status.providerFeedbackStatus`.

Webhooks act as the communication bridge between Meta's WhatsApp Business Platform and Adobe Journey Optimizer, allowing you to receive real-time notifications about message events and user interactions.

Meta allows only one webhook, callback URL, and Verify Token per **WhatsApp Business Account**, shared across sandboxes, API credentials, and channel configurations using that account. **Feedback events** (Sent, Delivered, Read, Error, button click) are captured in every sandbox. **Inbound events** (replies, opt-in/opt-out/help keywords) are received only in the sandbox whose webhook is registered in Meta, regardless of where the original message was sent. We recommend registering the webhook from your **production sandbox** to receive inbound events there.

### Webhook setup best practices {#whatsapp-webhook-recommendations}

* Create a primary WhatsApp API credential and webhook in the **production sandbox**, and register its Webhook URL and Verify Token in Meta. If Meta currently uses a webhook from another sandbox, replace that registration with the production webhook's values.
* Verify that the primary webhook receives inbound responses and delivery information before adding other sender configurations.
* Create additional WhatsApp API credentials and webhooks for each sender phone number. Subsequent webhooks in the **same sandbox** do not generate a new Webhook URL or Verify Token.
* Once the connection is working, keep the Meta registration and primary webhook unchanged when adding sender configurations. Production receives feedback and inbound events, Stage and Dev receive feedback only.

### Create the webhook {#create-whatsapp-webhook}

To create a webhook for your WhatsApp channel, follow these steps:

1. In the left rail, navigate to **[!UICONTROL Administration]** `>` **[!UICONTROL Channels]**, select the **[!UICONTROL WhatsApp Webhooks]** menu under **[!UICONTROL WhatsApp settings]**, and click the **[!UICONTROL Create Webhook]** button.

    ![Create Webhook button on the WhatsApp webhooks page](assets/webhook-1.png)

1. Enter a **[!UICONTROL Name]** for your webhook.

1. From the **[!UICONTROL Select configuration]** drop-down, select the [API Credentials](#whatsapp-credentials) you previously created.

    ![Select Configuration drop-down in the WhatsApp Webhook Settings](assets/webhook-2.png)

1. Choose your **[!UICONTROL Inbound keyword category]** such as:

    * **[!UICONTROL Opt-in Keywords]**
    * **[!UICONTROL Opt-out Keywords]**
    * **[!UICONTROL Help Keywords]**
    * **[!UICONTROL Default]** - Fallback category for all inbound messages that do not match other keywords. Use this category to enable tracking events (opens, delivery reports) in Adobe Experience Platform datasets.

1. Enter your **[!UICONTROL Keywords]** and click ![add](assets/do-not-localize/Smock_AddCircle_18_N.svg).

    ![Enter a keyword field with the add button in the WhatsApp Webhook Settings](assets/webhook-3.png)

1. From the **[!UICONTROL Reply Message]** field, enter the message sent when a configured keyword is received, or select a pre-defined option from the drop-down menu.

    ![Reply Message drop-down with predefined replies in the webhook settings](assets/webhook-4.png)

<!--
1. Click **[!UICONTROL View payload editor]** to validate and customize your request payloads. 
    
    You can dynamically personalize your payload using profile attributes, and ensure accurate data is sent for processing and response generation with the help of built-in helper functions.
-->
1. Click ![add](assets/do-not-localize/Smock_AddCircle_18_N.svg) to add additional **[!UICONTROL Inbound keyword]**.

1. Click **[!UICONTROL Submit]** when you have finished the configuration of your WhatsApp Webhook.

1. In the **[!UICONTROL Webhooks]** menu, click the ![bin icon](assets/do-not-localize/Smock_Delete_18_N.svg) to delete your WhatsApp Webhook.

    ![Delete button of a webhook in the WhatsApp webhooks list](assets/webhook-5.png)

1. To access the generated webhook values, locate the webhook you submitted and click **[!UICONTROL Edit]**.

1. Copy the **[!UICONTROL Webhook URL]** and **Verify Token** from this webhook. Use both values from the same webhook in the sandbox selected to receive inbound events.

    ![Webhook URL field with the copy button in the WhatsApp webhook settings](assets/webhook-6.png)

1. In Meta's webhook configuration for the connected WhatsApp Business Account, paste the **Webhook URL** into **Callback URL** and the **Verify Token** into **Verify Token**, then complete the verification. The Verify Token is not your API Token. For Meta's setup and subscription steps, see [Meta documentation](https://developers.facebook.com/documentation/business-messaging/whatsapp/webhooks/overview).

Now that your Webhook is configured, you can create your WhatsApp configuration.

## Create WhatsApp configuration {#whatsapp-configuration}

To create a WhatsApp channel configuration for your messages, follow these steps:

1. In the left rail, browse to **[!UICONTROL Administration]** > **[!UICONTROL Channels]** and select **[!UICONTROL General settings]** > **[!UICONTROL Channel configurations]**. Click the **[!UICONTROL Create channel configuration]** button.

    ![Create channel configuration button on the Channel configurations page](assets/whatsapp-config-1.png)

1. Enter a name and a description (optional) for the configuration.

    >[!NOTE]
    >
    > Names must begin with a letter (A-Z). They can only contain alpha-numeric characters. You can also use underscore `_`, dot `.` and hyphen `-` characters.

1. Select **[!DNL WhatsApp]** as your channel.

    ![Select channel field set to WhatsApp in the channel configuration details](assets/whatsapp-config-2.png){width=80%}

1. Select **[!UICONTROL Marketing action(s)]** to associate consent policies to the messages using this configuration. All consent policies associated with the marketing action are leveraged in order to respect the preferences of your customers. [Learn more](../action/consent.md#surface-marketing-actions)

1. In the **[!UICONTROL WhatsApp Settings]** section, select the previously created **[!UICONTROL WhatsApp configuration]**.

    ![WhatsApp configuration drop-down in the WhatsApp Settings section](assets/whatsapp-config-3.png){width=80%}

1. Enter the **[!UICONTROL Sender Phone Number]** you want to use for your communications. Do not include a '+' sign before the number, as this can prevent the opt-out flow from working correctly.

1. Use the **[!UICONTROL WhatsApp Execution Field]** to select amongst the profile attributes the phone number that you want to use in priority if several numbers are available in the database. [Learn more](../configuration/primary-email-addresses.md#override-execution-address-channel-config)

    >[!NOTE]
    >
    >By default, [!DNL Journey Optimizer] uses the phone number specified in the [general settings](../configuration/primary-email-addresses.md) at the sandbox level. Updating this field overrides the default value for the journeys and campaigns using this configuration.

1. Once all the parameters have been configured, click **[!UICONTROL Submit]** to confirm. You can also save the channel configuration as draft and resume its configuration later on.

1. Once the channel configuration has been created, it displays in the list with the **[!UICONTROL Processing]** status.

    >[!NOTE]
    >
    >If the checks are not successful, learn more on the possible failure reasons in [this section](../configuration/channel-surfaces.md).  

1. Once the checks are successful, the channel configuration gets the **[!UICONTROL Active]** status. It is ready to be used to deliver messages.

Once configured, you can leverage all out-of-the-box channel capabilities such as message authoring, personalization, link tracking, and reporting.

You are now ready to send WhatsApp messages with Journey Optimizer.

## Troubleshoot WhatsApp channel setup {#troubleshooting}

### HTTP 500 errors during API credential setup

If you encounter an HTTP 500 error when configuring WhatsApp API credentials, follow these troubleshooting steps:

1. **Verify entitlements**: Confirm that your organization has the `cjm_whatsapp` entitlement provisioned. Without this entitlement, the WhatsApp channel cannot be configured.

1. **Validate business account fields**: Ensure all mandatory fields are correctly filled:
    * **API Token**: Must be a valid Meta access token with appropriate permissions. [Learn more](https://developers.facebook.com/blog/post/2022/12/05/auth-tokens/)
    * **Business Account ID**: Must match your Meta business portfolio ID exactly. [Learn more](https://www.facebook.com/business/help/1181250022022158?id=180505742745347)

1. **Test credentials externally**: Verify your credentials directly with the Meta API to confirm whether the issue is with the credentials or with Journey Optimizer credential handling.

1. **Enable advanced logging**: To identify internal server or authentication misconfigurations, enable advanced logs in your Journey Optimizer environment to provide detailed information about the API call failures.

1. **Contact support**: If the environment and entitlements are confirmed valid but the HTTP 500 error persists, contact your Adobe representative.

## How-to video {#video}

The video below shows how to set up the WhatsApp channel in Adobe Journey Optimizer.

+++ See video

>[!VIDEO](https://video.tv.adobe.com/v/3470268/?learn=on)

+++

{{$include /help/_includes/do-not-localize/whatsapp/ai-augmented-whatsapp-configuration.md}}
