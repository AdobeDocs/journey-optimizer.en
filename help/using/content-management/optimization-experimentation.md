---
solution: Journey Optimizer
product: journey optimizer
title: Use experimentation in message optimization
description: Learn how to use content experiments to test multiple versions of content and determine which performs best.
role: User
level: Intermediate
keywords: experimentation, optimization, A/B testing, content experiment, treatments
exl-id: 4e8537c4-944f-4a39-be2b-af8ebfb6e099
TQID: https://experienceleague.adobe.com/2ponHAr61o0hTMYuG5l9mQuh79-WeQz9eRuCF7dZjdA
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: dc22c819-3f29-4e91-8b7d-5c6719831141
    internal-label: Content management
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
topic_v2:
  - id: aa2f3246-cb95-4b30-8899-fdf7d73550cc
    internal-label: Reporting
  - id: bcc5edb5-84c3-4940-9f84-ed88b6c16274
    internal-label: Experimentation
  - id: cdd65e7e-8839-44a2-bc21-0e03623b5dd1
    internal-label: Optimization
  - id: e1e0219c-f879-479f-8427-888ed2a6e9c2
    internal-label: Insights
subfeature_v2:
  - id: f29a52db-c90c-4345-902e-b586d1406d8d
    internal-label: Content experiment
---
# Use experimentation {#experimentation}

>[!BEGINSHADEBOX]

**On this page:** Learn how to use content experiments to test multiple content variations within a journey or campaign and identify which one performs best against your success metrics.

>[!ENDSHADEBOX]

>[!NOTE]
>
>This page provides an overview of how to use experimentation within content optimization. For detailed information about content experiments, including configuration options, metrics, and analysis, see the [Content experiment documentation](../content-management/get-started-experiment.md).

Experimentation allows you to test multiple versions of content to determine which performs best based on predefined success metrics.

To set up experimentation, follow the steps below.

Let's say you want to test the following promotional messages in a campaign:

* **Treatment A**: "20% off your next purchase"
* **Treatment B**: "Free shipping on orders over $50"
* **Treatment C**: "Get your $10 gift card"

To set up experimentation and determine which message drives the most purchases, follow the steps below.

1. Create a [journey](../building-journeys/journey-gs.md#jo-build) or a [campaign](../campaigns/create-campaign.md).

    >[!NOTE]
    >
    >If you are in a journey, add an **[!UICONTROL Action]** activity, choose a channel activity and select **[!UICONTROL Configure action]**. [Learn more](../building-journeys/journey-action.md#add-action)

1. From the **[!UICONTROL Actions]** tab, select two inbound actions, for example [code-based experience](../code-based/get-started-code-based.md) and [In-app](../../rp_landing_pages/in-app-landing-page.md).

1. In the **[!UICONTROL Optimization]** section, select **[!UICONTROL Create experiment]**.

    ![Create experiment button in the Optimization section of the Actions tab](../campaigns/assets/msg-optimization-select-experiment.png){width=85%}

1. Design and configure your content experiment as wanted. [Learn how](../content-management/content-experiment.md)

    ![Create experiment screen with treatments and their distribution](../campaigns/assets/msg-optimization-create-experiment.png){width=85%}

    Once the experiment is defined, it applies to all the actions inserted in that campaign or through the journey **[!UICONTROL Action]** activity, meaning that the same customers see the same offers across all surfaces.

    >[!NOTE]
    >
    >You can select other actions: the experimentation applies to all actions added to the campaign or to the journey [Action activity](../building-journeys/journey-action.md).

1. [Activate](../campaigns/review-activate-campaign.md) your journey or campaign.

Once the journey/campaign is live, users are randomly assigned the different content variations. [!DNL Journey Optimizer] tracks which variation drives more purchases and provides actionable insights.

Follow the success of your campaign with the [journey](../reports/journey-global-report-cja.md) and [campaign](../reports/campaign-global-report-cja-experimentation.md) reports. <!--Link to Experimentation journey reportis missing-->
