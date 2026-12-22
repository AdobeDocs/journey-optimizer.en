---
solution: Journey Optimizer
product: journey optimizer
title: Manage opt-out
description: Learn how to manage opt-out and privacy
feature: Privacy, Consent Management
topic: Content Management
role: User
level: Intermediate
exl-id: c5bae757-a109-45f8-bf8d-182044a73cca
TQID: 'https://experienceleague.adobe.com/aZO-1xrS-34tIqadKDzZQBr-1x3W3tKgkQAM7q3FhLM'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: aeebb91a-f216-4d5f-8da1-3a7e6f696ed0
    internal-label: Data management activity
  - id: bb359667-ec7d-4d4b-8663-5850fc219d32
    internal-label: Administration
  - id: 9bb0ff1a-29d5-5edf-a6a2-8ec9c30e28c8
    internal-label: Privacy
subfeature_v2:
  - id: a9cf78bf-e9e4-4836-85a5-b6b3cf93bf56
    internal-label: Consent management
  - id: c8d5f2ce-ba44-43e9-a2bf-94a3d7d85ec3
    internal-label: Data privacy requests
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
topic_v2:
  - id: b23e006f-0a29-4f1d-8fd0-77aa56f3d12b
    internal-label: Data modeling
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
  - id: f4e6943a-c91a-4134-a2c7-f4f20cfff2f0
    internal-label: Privacy
---
# Manage opt-out {#consent}

>[!BEGINSHADEBOX]

**On this page:** Manage how recipients unsubscribe from communications and opt out of personalization, so you can honor their consent choices and meet your legal and brand-reputation obligations.

>[!ENDSHADEBOX]

Providing to recipients the capability to unsubscribe from receiving communications from a brand is a legal requirement, as well as ensuring this choice is honored. Failing to comply with these regulations introduces regulatory legal risks for your brand. It helps you avoid sending unsolicited communications to your recipients, which could make them mark your messages as spam and harm your reputation.

Learn more about the applicable legislation in the [Experience Platform documentation](https://experienceleague.adobe.com/docs/experience-platform/privacy/regulations/overview.html#regulations){target="_blank"}.

## Manage unsubscriptions in journeys and campaigns {#opt-out-ajo}

When sending messages from journeys or campaigns, you must always ensure that customers can unsubscribe from future communications. Once unsubscribed, the profiles are automatically removed from the audience of future marketing messages. 

While **[!DNL Journey Optimizer]** provides ways of managing opt-out in emails and mobile messages, push notifications do not require any action on your side, as recipients can unsubscribe through their devices themselves. For example, upon downloading or when using your app, they can select to stop notifications. Similarly, they can change the notification settings through the mobile operating system.

>[!NOTE]
>
>In addition, you can leverage Journey Optimizer **Suppression REST API** to control your outgoing messages using suppression and allow lists. [Learn how to work with the Suppression REST API](https://developer.adobe.com/journey-optimizer-apis/references/suppression){target="_blank"}

### Check push opt-out status {#push-opt-out-status}

Push opt-out for mobile apps is handled at the device level: when a user disables notifications on their device, the push token is removed from their profile. The **presence of a push token** on a profile is therefore the indicator of implicit push consent.

To verify a profile's push consent status in Adobe Experience Platform:

1. Open the profile in the **[!UICONTROL Profiles]** section of Adobe Experience Platform.
1. Go to the **[!UICONTROL Attributes]** tab and look for the **[!UICONTROL Push Notification Details]** field group.
1. If a push token is present, the profile has implicitly consented to receive push notifications. If no token is found, the user has opted out at the device level.

>[!NOTE]
>
>For compliance use cases requiring explicit push consent tracking, use the **`consents.marketing.push.val`** attribute from the [Consents and Preferences field group](https://experienceleague.adobe.com/docs/experience-platform/xdm/field-groups/profile/consents.html){target="_blank"}. A value of `y` indicates explicit opt-in; `n` indicates explicit opt-out.

Learn how to manage opt-out in Journey Optimizer email and mobile messages in these sections: 

<table style="table-layout:fixed"><tr style="border: 0;">
<td>
<a href="../email/email-opt-out.md">
<img alt="Email opt-out management" src="../assets/do-not-localize/privacy-email-optout.jpeg" width="50%">
</a>
<div><a href="../email/email-opt-out.md"><strong>Email opt-out management</strong></a>
</div>
<p>
</td>
<td>
<a href="../mobile/mobile-opt-out.md">
<img alt="Mobile opt-out management" src="../assets/do-not-localize/privacy-sms-opt-out.jpeg" width="50%">
</a>
<div>
<a href="../mobile/mobile-opt-out.md"><strong>Mobile opt-out management</strong></a>
</div>
<p></td>
</tr></table>

>[!NOTE]
>
>In [!DNL Journey Optimizer], consent is handled by the Experience Platform [Consent schema](https://experienceleague.adobe.com/docs/experience-platform/xdm/field-groups/profile/consents.html){target="_blank"}. By default, the value for the consent field is empty and treated as consent to receive your communications. You can modify this default value while onboarding to one of the possible values listed [here](https://experienceleague.adobe.com/docs/experience-platform/xdm/data-types/consents.html#choice-values){target="_blank"}, or use [consent policies](../action/consent.md) to override the default logic.

## Implement personalization consent {#opt-out-personalization}

Your customers can also opt out from being presented personalized contents. Once a profile has opted out from personalization, you need to ensure that their data is not used for personalization and you must replace any personalized content with a fallback variant.

### In decision management {#opt-out-decision-management}

When leveraging offers, personalization preferences are not automatically implemented in [decision scopes](../offers/offer-activities/create-offer-activities.md#add-decision-scopes) used from a [decisioning](../offers/api-reference/offer-delivery-api/decisioning-api.md) API request or [edge decisioning](../offers/api-reference/offer-delivery-api/edge-decisioning-api.md) API request. In this case, you need to manually enforce personalization consent. To do so, follow the steps below.

>[!NOTE]
>
>Decision scopes used in [!DNL Journey Optimizer] authored channels satisfy this requirement from the journey or campaign they belong to.

1. Create an [Adobe Experience Platform audience](../audience/about-audiences.md) using the [Segmentation Service](https://experienceleague.adobe.com/docs/experience-platform/segmentation/ui/overview.html){target="_blank"} and use a profile attribute such as **[!UICONTROL Personalize Content = Yes (opt-in)]** to target users who have consented to personalization.

    ![Audience rule builder with Personalize Content Choice Value equals Yes opt-in](assets/perso-consent-od-audience.png)

1. When creating a [decision](../offers/offer-activities/create-offer-activities.md), add a decision scope and define an eligibility constraint based on this audience for each evaluation criteria collection that contains personalized offers.

    ![Decision scope eligibility showing the Consent for personalization audience](assets/perso-consent-od-audience-decision.png)

1. Create a [fallback offer](../offers/offer-library/creating-fallback-offers.md) that does not include personalized content.

1. [Assign](../offers/offer-activities/create-offer-activities.md#add-fallback) the non-personalized fallback offer to the decision.

    ![Decision summary with the Non-personalized fallback offer assigned](assets/perso-consent-od-audience-fallback.png)

1. [Review and save](../offers/offer-activities/create-offer-activities.md#review) the decision.

If a user has:

* consented for personalization, the decision scope will determine the best offer for that profile.

* not consented for personalization, the corresponding profile will not be eligible for any of the offers that are in the evaluation criteria and will therefore receive the non-personalized fallback offer.

>[!NOTE]
>
>Consent for having profile data used in [data modeling](../offers/ranking/ai-models.md) is not supported yet in [!DNL Journey Optimizer].

### In the personalization editor {#opt-out-expression-editor}

The [personalization editor](../personalization/personalization-build-expressions.md) itself does not perform any consent checks or enforcement as it is not involved in the delivery of messages.

However, the use of right-based access control labels allows to restrict which fields can be used for personalization. The [message preview](../content-management/preview.md) and [email rendering service](../content-management/rendering.md) will mask the fields identified with sensitive information.

>[!NOTE]
>
>Learn more about Object level access control (OLAC) in [this section](../administration/object-based-access.md).

In [!DNL Journey Optimizer] campaigns, the consent policy is enforced as follows:

* You can include consent policy definitions as part of the audience creation to ensure that the audience selected for the campaign has already **filtered out profiles that do not match the consent criteria**.

* [!DNL Journey Optimizer] will perform a general consent check at the channel level to **ensure that profiles have opted in** to receive marketing communications on the corresponding channel.

    >[!NOTE]
    >
    >The [!DNL Journey Optimizer] campaign object itself does not perform any additional consent policy enforcement checks at this time. 

To manually enforce personalization consent in campaigns, follow one of the options below.

### Using the segment rule builder

You can use the segment rule builder to create an audience containing opt-out profiles.

1. Create an [Adobe Experience Platform audience](../audience/about-audiences.md) using the [Segmentation Service](https://experienceleague.adobe.com/docs/experience-platform/segmentation/ui/overview.html){target="_blank"}.

    ![Create audience dialog with the Build rule creation method selected](assets/perso-consent-audience-build-rule.png)

1. Select a profile attribute such as **[!UICONTROL Personalize Content = No (opt-out)]** to exclude users who have not consented to personalization.

    ![Audience rule builder with Personalize Content Choice Value equals No opt-out](assets/perso-consent-audience-no.png)

1. Click **[!UICONTROL Save]**.

You can now use this audience to filter out the profiles that have not given consent to personalization from your campaigns.

### Using a split activity in a composition workflow

You can also add a personalization consent check to an audience by adding a split activity to a composition workflow.

1. Create an audience using the **[!UICONTROL Compose Audience]** option. [Learn more about creating a composition workflow](../audience/get-started-audience-orchestration.md)

    ![Create audience dialog with the Compose audience creation method selected](assets/perso-consent-audience-compose.png)

1. Add your starting audience using the dedicated button on the right.

1. Click the **+** icon and select a **[!UICONTROL Split]** activity to create a split audience.

    ![Split option in the add activity menu of a composition workflow](assets/perso-consent-audience-split.png)

1. In the right pane, select **[!UICONTROL Attribute split]** as the split type.

    ![Split type dropdown in the right pane of the Split activity](assets/perso-consent-audience-attribute-split.png)

1. Click the pencil icon next to the **[!UICONTROL Attribute]** field to bring up the **[!UICONTROL Select a profile attribute]** window.

1. Search for the personalization consent attribute (`profile.consents.personalize.content.val`) and select it.

    ![Select a profile attribute window with the personalization consent attribute selected](assets/perso-consent-audience-consent-attribute.png)

1. **[!UICONTROL Path 1]** will be the non-personalized audience. Choose a relevant label.

1. Choose the appropriate value from this [list](https://experienceleague.adobe.com/docs/experience-platform/xdm/data-types/consents.html#choice-values){target="_blank"}.

    In this case we will use `n` to signify that users do not consent to the use of their data for personalization.

    ![Path 1 of the Attribute split with an opt-out label and the value n](assets/perso-consent-audience-path-1-n.png)

1. You can create a separate path for other choice values. You can also choose to delete the remaining paths and turn on **[!UICONTROL Other profiles]** to include all other profiles that did not have a choice value of `n`.

1. Once finished, click **[!UICONTROL Save Audience]** for each path to save the result of your workflow into a new audience. One audience will be saved into Adobe Experience Platform for each path.

1. Once finished, publish the composition workflow.

You can now use this audience to filter out the profiles that have not given consent to personalization from your campaigns.

>[!NOTE]
>
>If you create an audience that has not given consent for personalization and you then select this audience in a campaign, the personalization tools will remain available. It is up to your marketing users to understand that if they are working with an audience that should not receive personalization, they should not use personalization tools.

{{$include /help/_includes/do-not-localize/privacy/ai-augmented-opt-out.md}}
