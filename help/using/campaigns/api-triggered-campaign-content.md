---
solution: Journey Optimizer
product: journey optimizer
title: Edit the API triggered campaign content
description: Learn how to edit the API triggered campaign content.
feature: Campaigns, API
topic: Content Management
role: Developer
level: Experienced
keywords: campaigns, API-triggered, REST, optimizer, messages
exl-id: b7f12c65-c1af-4c49-b126-c13a51940a43
TQID: 'https://experienceleague.adobe.com/bGwpeOAxkX8JWh2c-CNrq7-L1YphGT0aoQvUJBia4IE'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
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
# Edit the API triggered campaign content {#api-content}

>[!BEGINSHADEBOX]

**On this page:** Design and personalize your API triggered campaign content with contextual data passed in the API payload so each message is tailored in real time for every recipient.

>[!ENDSHADEBOX]

To configure the message content, navigate to the **[!UICONTROL Content]** tab or click the **[!UICONTROL Edit content]** button.

![Content tab of a campaign for configuring an email message](assets/campaign-content.png)

## Design the content {#design}

The content creation process depends on the channel you selected. Learn detailed steps to create your message content in the following pages:

<table style="table-layout:fixed"><tr style="border: 0;">
<td><a href="../email/create-email.md"><img alt="email" src="../channels/assets/do-not-localize/email.png"></a>
<div align="center"><a href="../email/create-email.md"><strong>Email</strong></a></div></td>
<td><a href="../mobile/create-mobile-message.md"><img alt="sms" src="../channels/assets/do-not-localize/sms.png"></a>
<div align="center"><a href="../mobile/create-mobile-message.md"><strong>Mobile message</strong></a></div></td>
<td><a href="../push/create-push.md"><img alt="push" src="../channels/assets/do-not-localize/push.png"></a>
<div align="center"><a href="../push/create-push.md"><strong>Push notification</strong></a></div></td>
</tr></table>

>[!IMPORTANT]
>
>[High Throughput campaigns](../campaigns/api-triggered-high-throughput.md) do not rely on Adobe profiles: all personalization must be included in the API payload as context data, as detailed below. This mode is available only for the email channel, across all regions except Switzerland. Note that High Throughput channel configurations themselves do not support contextual or profile-based personalization. [Learn more](../campaigns/api-triggered-high-throughput.md#guardrails). For other guardrails and limitations, see [API triggered campaign guardrails](api-triggered-campaigns.md#guardrails).

## Attach personalized PDF files {#attachments}

For transactional API-triggered email campaigns, you can include up to five PDF attachments in an email, including both static and personalized attachments. Each recipient can receive different personalized PDFs. [Learn how to attach personalized PDF files](../email/pdf-attachments.md#personalized-attachments)

## Personalize content using contextual data {#contextual}

You can pass additional data into the API payload that you can leverage to personalize your message.

Let us take this example, where customers want to reset their password, and you want to send them a password reset URL that is generated in a third-party tool. With API triggered campaigns, you can pass this generated URL into the API payload, and leverage it into the campaign to add it into the message.

To do this, you need to pass them into the API payload, and add them in your message using the personalization editor. Use the `{{context.<contextualAttribute>}}` syntax, where `<contextualAttribute>` should match the name of the variable in your API payload containing the data that you want to pass.

Note that, for now, no contextual attribute is available for use in the left rail menu. Attributes must be typed directly in your personalization expression, with no check being performed by [!DNL Journey Optimizer].

![Personalization editor with a contextual attribute typed in the message](assets/api-triggered-context.png)

**Must read**

* The contextual attributes passed into the request cannot exceed 200kb and are always considered of type string.
* The `context.system` syntax is restricted to Adobe internal usage only, and should not be used to pass contextual attributes.
* Unlike profile-enabled events, the contextual data passed in the REST API is used for one-off communication and not stored against profile. At maximum, profile is created with the namespace details, if it was found missing.
* Using a large number or heavy contextual data in your content may impact performance.
* Because no check is performed, make sure the contextual attribute path entered manually in your expression matches the payload structure exactly, including nesting and key names.
* Decisioning based on context attributes is not supported in API triggered campaigns. This capability is available in Limited Availability. Contact your Adobe representative to gain access.

For other guardrails and limitations, see [API triggered campaign guardrails](api-triggered-campaigns.md#guardrails).

## Test and check your content

Once your content is defined, use the **[!UICONTROL Simulate content]** button to preview and test your content. You can use either simulation method:

* Click **[!UICONTROL Simulate content]** to test content variations with sample input data or AI auto-generation.
* Click **[!UICONTROL Simulate content]**, then select **[!UICONTROL Simulate content (AEP profiles)]** from the dropdown to preview with test profiles.

[Learn how to preview and test content](../content-management/preview-test.md). To browse back to the campaign creation screen, click the left arrow.

![Left arrow at the top left of the Edit content screen of a campaign](assets/create-campaign-design.png)

## Next steps {#next}

Once your campaign configuration and content are ready, you can define the campaign audience. [Learn more](api-triggered-campaign-audience.md)

{{$include /help/_includes/do-not-localize/campaigns/ai-augmented-api-triggered-campaign-content.md}}
