---
solution: Journey Optimizer
product: journey optimizer
title: Email opt-out management
description: Learn how to manage opt-out with emails
feature: Email Design, Consent Management
topic: Content Management
role: User
level: Intermediate
keywords: opt-out, email, link, unsubscribe
exl-id: 4bb51bef-5dab-4a72-8511-1a5e528f4b95
TQID: https://experienceleague.adobe.com/F77MDJH94Db-fXGpbhKBUGok48jNIiFu3x2R6x2DYeA
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
  - id: fe338112-e2ce-4876-8989-fc4d497613f1
    internal-label: Email
  - id: bb359667-ec7d-4d4b-8663-5850fc219d32
    internal-label: Administration
subfeature_v2:
  - id: a9cf78bf-e9e4-4836-85a5-b6b3cf93bf56
    internal-label: Consent management
  - id: fae48155-b23f-40d2-a252-a25bce350b4d
    internal-label: Email configuration
  - id: ee5bb250-0884-4d71-86eb-d8489e8bcadd
    internal-label: Email design
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
topic_v2:
  - id: b5ce8718-c3af-4fdb-a1a9-fca32f83a87c
    internal-label: Implementation
  - id: c7d04a2c-412a-4c9d-9d7a-4456eaa5adeb
    internal-label: Governance
  - id: d095671a-1355-40aa-8b5f-06c33c68080b
    internal-label: Security
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
  - id: f4e6943a-c91a-4134-a2c7-f4f20cfff2f0
    internal-label: Privacy
---
# Email opt-out management {#email-opt-out}

>[!BEGINSHADEBOX]

**On this page:** Learn how to add unsubscribe options to your emails, including one-click opt-out links in the email header or body and two-step opt-out through a landing page, so recipients can stop future communications.

>[!ENDSHADEBOX]

When sending messages from journeys or campaigns, you must always ensure that customers can unsubscribe from future communications. Once unsubscribed, the profiles are automatically removed from the audience of future marketing messages.  [Learn more about privacy & opt-out management](../privacy/opt-out.md)

>[!NOTE]
>
>All your marketing messages must include an opt-out link. This is not required for transactional messages. The message category - **[!UICONTROL Marketing]** or **[!UICONTROL Transactional]** - is defined at the [channel configuration](email-settings.md#email-type) level and when creating the message.

To insert an unsubscription link in your email content, you can:

* Add a one-click unsubscribe URL in the email header. The **[!UICONTROL Enable List-Unsubscribe]** option at the channel configuration level adds an opt-out link to the email header. [Learn more about opt-out in email header](#unsubscribe-header)

* Enable the **one-click opt-out link** for your email.  [Learn how to add a one-click opt-out link](#one-click-opt-out)

* Insert a **link to a landing page**. [Learn how to add an opt-out landing page](#opt-out-external-lp)

When a recipient clicks the opt-out link, their unsubscribe request is processed accordingly.

To check that the corresponding profile's choice has been updated, go to Experience Platform and [browse to that profile](https://experienceleague.adobe.com/en/docs/experience-platform/profile/ui/user-guide?lang=en#browse-tab){target="_blank"}. In the [Attributes tab](https://experienceleague.adobe.com/en/docs/experience-platform/profile/ui/user-guide#attributes){target="_blank"}, you can see the value for **[!UICONTROL choice]** has changed to **[!UICONTROL no]**. Learn more about consent processing in the [Experience Platform documentation](https://experienceleague.adobe.com/docs/experience-platform/landing/governance-privacy-security/consent/adobe/overview.html){target="_blank"}.

![Profile Attributes tab with the marketing email consent choice set to no](assets/opt-out-profile-choice.png)

>[!NOTE]
>
>Occasionally, unsubscribe events may take longer to reflect at the profile level due to downstream data processing. Allow some time for the system to update.

## Compare opt-out methods {#compare-opt-out-methods}

| Method | How it works | Where you set it |
|---|---|---|
| [One-click unsubscribe URL in the email header](#unsubscribe-header) | Recipients opt out with a single click from a link or button displayed next to the sender information. | **[!UICONTROL Enable List-Unsubscribe]** option in the channel configuration |
| [One-click opt-out link in the email content](#one-click-opt-out) | Recipients opt out with one click from a link in the email body, then land on a confirmation page of your choice. | **[!UICONTROL One click Opt-out]** link type in the Email Designer |
| [Two-step opt-out through a landing page](#opt-out-external-lp) | Recipients click the opt-out link, then confirm their unsubscription on a landing page that you create and publish. | Unsubscription link in your message that points to your landing page |

## One-step opt-out {#opt-out-one-step}

With [!DNL Adobe Journey Optimizer], you can configure your [email configuration settings](email-settings.md#list-unsubscribe) with an auto-generated one-click unsubscribe URL and mailto address in the email header, or include a one-click opt-out URL in your email body.

### One-click unsubscribe URL in the email header {#unsubscribe-header}

The one-click list unsubscribe URL is an unsubscribe link or button displayed next to the email sender information and lets recipients instantly opt out of your mailing lists with a single click. Learn how to manage the **[!UICONTROL List unsubscribe]** option in [this section](list-unsubscribe.md).

### One-click opt-out from the email content {#one-click-opt-out}

To set a personalized unsubscribe URL, insert a one-click opt-out link into the email message content and enter the URL of your choice, as described below:

1. Access your email content and [insert a link](../email/message-tracking.md#insert-links).
1. Select **[!UICONTROL One click Opt-out]** as the type of link.

    ![One click Opt-out link type in the Email Designer link settings](assets/message-tracking-opt-out.png)

1. Enter the URL of the landing page where the user is redirected once unsubscribed. This page is here to confirm that opting out was successful.

    >[!NOTE]
    >
    >If you enabled the **[!UICONTROL List-Unsubscribe]** option at the [channel configuration level](email-settings.md#list-unsubscribe) and have the default **[!UICONTROL One-click unsubscribe URL]** option unchecked, this landing page URL is also used when users click the unsubscribe link in the email header. [Learn more](list-unsubscribe.md)

    ![Url field of a One click Opt-out link in the Email Designer](assets/message-tracking-opt-out-confirmation.png)

    You can personalize your links. Learn more about personalized URLs in [this section](../personalization/personalization-syntax.md).

1. Select how you want to apply the opting out: at the channel or identity level.

    ![Output Level drop-down for the One click Opt-out link](assets/message-tracking-opt-out-level.png)

    * **[!UICONTROL Channel]**: The opt-out applies to future messages sent to the profile's target (i.e. email address) for the current channel. If several targets are associated with a profile, the opt-out applies to all targets (i.e. email addresses) in the profile for that channel.
    * **[!UICONTROL Identity]**: The opt-out applies to future messages sent to the specific target (i.e. email address) being used for the current message.
    [Learn more about consent levels and how to choose one](consent-level.md)

    <!--* **[!UICONTROL Subscription]**: The opt-out applies to future messages associated with a specific subscription list. This option can only be selected if the current message is associated with a subscription list.-->

1. Save your changes.


## Two-step opt-out {#opt-out-external-lp}

The standard opt-out mechanism relies on two steps: the subscriber clicks the opt-out link in an email, then they are redirected to an opt-out landing page to confirm their unsubscription. 

To implement this unsubscription mode, you must create and publish an opt-out landing page, and add an unsubscription link in your email messages, with a link to the landing page. These steps are outlined below.


### Prerequisites {#prereq-lp}

To set up a two-step opt-out mechanism, you must create your own unsubscription landing pages. The first landing page will be linked from your message and must contain a call-to-action button. A confirmation message should display when the user clicks on the button.

Learn how to create a landing page in Adobe Journey Optimizer to manage unsubscriptions on [this page](../landing-pages/lp-use-cases.md#opt-out).

You can also use an external landing page. In that case, configure the API to send the information to Adobe Journey Optimizer when a recipient has unsubscribed.

+++ Learn how to implement an opt-out API call

To have your recipients opted out when they submit their choice from the landing page, you must implement a **Subscription API call** through [Adobe Developer](https://developer.adobe.com){target="_blank"} to update the corresponding profiles' preferences.

This POST call is as follows:

Endpoint: https://platform.adobe.io/journey/imp/consent/preferences

Query parameters:

* **params**: contains the encrypted payload
* **pid**: encrypted profile ID

These two parameters will be included into the third-party landing page URL sent to your recipient:

![Third-party landing page URL with the params and pid parameters](assets/opt-out-parameters.png)

Header requirements:

* x-api-key
* x-gw-ims-org-id
* x-sandbox-name 
* authorization (user token from your technical account)

Request body:

```
{
   "marketing": [
       {
            "type": "email",           
            "choice": "no",          
            "scope": "channel"       
        }
    ],
 
}
```

[!DNL Journey Optimizer] uses these parameters to update the corresponding profile's choice through the [Adobe Developer](https://developer.adobe.com){target="_blank"} API call.

+++


### Add an unsubscribe link {#add-unsubscribe-link}

You first need to add an unsubscribe link into a message. To do this, follow the steps below:

1. Create a message and [insert a link](../email/message-tracking.md#insert-links) using the contextual toolbar.

    ![Insert link button in the Email Designer contextual toolbar](assets/opt-out-insert-link.png)

1. Select the **[!UICONTROL Landing page]** from the **[!UICONTROL Type]** drop-down list, and select your opt-out landing page in the **[!UICONTROL Landing page]** field.

    If you are using an external landing page, select **[!UICONTROL External Opt-out/Unsubscription]** from the **[!UICONTROL Type]** drop-down list.

    ![Type drop-down list of link types in the Email Designer link settings](assets/opt-out-link-type.png)
    
    In the **[!UICONTROL Link]** field, paste the link to your third-party landing page.

    ![Url field in the External Opt-out/Unsubscription link settings](assets/opt-out-link-url.png)

1. Click **[!UICONTROL Save]**.


### Understand the unsubscribe flow {#send-message-unsubscribe-link}

Once you configured the unsubscribe link to your landing page, you can complete and send your message to your subscribers.

![Two-step opt-out flow from the email click to the consent update](assets/opt-out-two-step-flow.png){width="70%" zoomable="yes"}

For the entire landing page opt-out flow to complete successfully, the following events are expected to occur in order:

1. **Click** - Once the message is received, the recipient clicks the unsubscribe link in the email.

1. **Visit** - The landing page loads and is displayed to the recipient.

    ![Unsubscribe landing page with a reason drop-down and an Unsubscribe button](assets/opt-out-lp-example.png)

1. **Submit** - The recipient submits the opt-out form by clicking the unsubscribe button on the landing page.

    >[!WARNING]
    >
    >Clicking the unsubscribe link in the email only opens the landing page. The recipient must **submit the form by clicking the opt-out button in the landing page** to complete the unsubscription and update their profile consent.

1. **Unsubscribe** - The system processes the unsubscription request. The opted-out recipient is redirected to a confirmation message screen indicating that opting out was successful.

    ![Opt-out confirmation message shown after unsubscribing](assets/opt-out-confirmation-example.png)

1. **Consent update** - The profile data is updated with the consent in profile attributes through the API call, which excludes the profile from future email sends.

    As a result, this user will not receive communication from your brand unless subscribed again.

This event sequence ensures that the unsubscription process is properly tracked and the profile's consent preferences are accurately reflected in the system. If any step in this flow is missing or occurs out of order, it may indicate an issue with the opt-out implementation that should be investigated.

{{$include /help/_includes/do-not-localize/email/ai-augmented-email-opt-out.md}}
