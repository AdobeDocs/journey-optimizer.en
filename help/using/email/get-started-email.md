---
solution: Journey Optimizer
product: journey optimizer
title: Get started with email
description: Learn how to create an email in Journey Optimizer
feature: Email
topic: Content Management
role: User
level: Beginner
keywords: email, start, creation, preview
exl-id: 621c4256-449d-4376-96cd-02cbdcd4de05
TQID: 'https://experienceleague.adobe.com/-qzd-EVJ7zdf8MnBb8onuapLtdLloci20rTeSzF2Tys'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
  - id: dc22c819-3f29-4e91-8b7d-5c6719831141
    internal-label: Content management
  - id: fe338112-e2ce-4876-8989-fc4d497613f1
    internal-label: Email
  - id: bb359667-ec7d-4d4b-8663-5850fc219d32
    internal-label: Administration
subfeature_v2:
  - id: fae48155-b23f-40d2-a252-a25bce350b4d
    internal-label: Email configuration
  - id: ee5bb250-0884-4d71-86eb-d8489e8bcadd
    internal-label: Email design
  - id: e30b0a1a-b594-47b8-af94-1e3a2be6df11
    internal-label: Get started
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
topic_v2:
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
---
# Get started with email {#get-started-email}

>[!BEGINSHADEBOX]

**On this page:** Get started with the email channel in Adobe Journey Optimizer and learn how to create, design, personalize, and preview email messages in journeys and campaigns using the Email Designer.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_homepage_card4"
>title="Design emails"
>abstract="Use **Adobe Journey Optimizer** to send email messages to your customers. You can create, personalize, and preview messages in the Email Designer."

Use [!DNL Journey Optimizer] to send email messages to your customers. You can create, personalize, and preview messages in the Email Designer.

For an overview of the parts of an email, see [Email content model](get-started-email-design.md#email-content-model).

Email deliveries can be created:

* In a **Journey**: once you added an **[!UICONTROL Action]** activity with the **[!UICONTROL Email]** channel selected to your journey, and defined basic settings, use the **[!UICONTROL Actions: Email]** right pane to create the content for the message. [Learn how to create a journey](../building-journeys/journey-gs.md)

* In a **Campaign**: once you created a campaign, select **[!UICONTROL Email]** as your action and define basic settings. Learn how to create [an action campaign](../campaigns/campaign-action.md#action-campaign-action) | [an API-triggered campaign](../campaigns/api-triggered-campaigns.md) | [an orchestrated campaign](../orchestrated/create-orchestrated-campaign.md#create)


>[!IMPORTANT]
>
>If this is your first time creating an email, make sure the email channel has been configured. [Learn more](email-settings.md)

## Email workflow {#email-workflow}

Sending an email follows three steps:

1. [Create the email](create-email.md): add an email action to a journey or campaign, then define its subject line and sender information.
1. [Design the content](get-started-email-design.md): build the email body in the Email Designer.
1. [Check and send](create-email.md#check-and-send-your-email): preview your content, then activate the journey or campaign to send the message.

## Before you begin {#before-you-begin}

* Configure the email channel: delegate your subdomains, create IP pools, and create an email channel configuration. [Learn more](get-started-email-config.md)
* Choose the email type of the configuration: **Marketing** messages require user consent and must include an opt-out link, while **Transactional** messages are for non-commercial emails such as order confirmations. [Learn more about email types](email-settings.md#email-type) | [Learn more about opt-out](email-opt-out.md)

<table style="table-layout:fixed"><tr style="border: 0;">
<td>
<a href="create-email.md">
<img alt="Create" src="../assets/do-not-localize/email-create.jpeg">
</a>
<div><a href="create-email.md"><strong>Create an email</strong></a>
</div>
<p>
</td>
<td>
<a href="get-started-email-design.md">
<img alt="Design" src="../assets/do-not-localize/email-design.jpg">
</a>
<div>
<a href="get-started-email-design.md"><strong>Design an email</strong></a>
</div>
<p></td>
<td>
<a href="email-opt-out.md">
<img alt="Opt-out" src="../assets/do-not-localize/email-opt-out.jpg">
</a>
<div>
<a href="email-opt-out.md"><strong>Email opt-out management</strong></a>
</div>
<p>
</td>
<td>
<a href="email-settings.md">
<img alt="Configure" src="../assets/do-not-localize/email-config.jpg">
</a>
<div>
<a href="email-settings.md"><strong>Configure email channel</strong></a>
</div>
<p>
</td>
</tr></table>

<table style="table-layout:fixed"><tr style="border: 0;">
<td>
<a href="../content-management/generative-full-content.md">
<img alt="Generate Content" src="../assets/do-not-localize/email-generate.jpg">
</a>
<div><a href="../content-management/generative-full-content.md"><strong>Generate Content</strong></a>
</div>
<p>
</td>
<td>
<a href="../content-management/fragments.md">
<img alt="Content fragments" src="../assets/do-not-localize/patterns.jpg">
</a>
<div>
<a href="../content-management/fragments.md"><strong>Use email content fragments</strong></a>
</div>
<p></td>
<td>
<a href="../personalization/personalize.md">
<img alt="Personalize your content" src="../assets/do-not-localize/personalize.jpg">
</a>
<div>
<a href="../personalization/personalize.md"><strong>Personalize your email content</strong></a>
</div>
<p>
</td>
<td>
<a href="../integrations/assets.md">
<img alt="Combine your solutions" src="../assets/do-not-localize/colors.jpeg">
</a>
<div>
<a href="../integrations/assets.md"><strong>Combine Adobe apps and solutions</strong></a>
</div>
<p>
</td>
</tr></table>

## Additional resources

* **[Create an email](create-email.md)** - Learn how to create email messages in campaigns and journeys with step-by-step instructions.
* **[Design email content](get-started-email-design.md)** - Discover the different ways to design your email content, from scratch or using templates.
* **[Email configuration](get-started-email-config.md)** - Understand how to configure email settings including email surfaces, subdomains, and IP pools.
* **[Email personalization and styling](get-started-email-style.md)** - Master styling techniques including custom CSS, alignment, padding, and dark mode support.
* **[Track and monitor emails](message-tracking.md)** - Learn how to track message opens, clicks, and manage URL tracking for performance analysis.
* **[Email channel tutorials](https://experienceleague.adobe.com/en/docs/journey-optimizer-learn/tutorials/channels/email-channel){target="_blank"}** - Explore step-by-step video tutorials on email features and best practices.

{{$include /help/_includes/do-not-localize/email/ai-augmented-get-started-email.md}}
