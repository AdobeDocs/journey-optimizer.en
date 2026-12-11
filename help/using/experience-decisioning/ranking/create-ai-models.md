---
solution: Journey Optimizer
product: Journey Optimizer
title: Create AI models
description: Learn how to create AI models to rank offers
feature: Ranking, Decisioning
topic: Artificial Intelligence
role: User
level: Intermediate
exl-id: 532392d6-3637-4381-984d-f5b630f6d32d
version: Journey Orchestration
TQID: 'https://experienceleague.adobe.com/Mmplq31zfIn3ieSWbe4Kc3EeJoMJ45vjI51t8GsgGgs'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: a4cb03e1-327e-499d-9de8-e0c0db8a63a2
    internal-label: Decision capabilities
  - id: a984631b-2bae-4860-9b15-69c41a799dcb
    internal-label: APIs and SDKs
  - id: 69102627-e6ba-56f5-ae85-9cc5357f529e
    internal-label: Offers
subfeature_v2:
  - id: a7a194a0-75e2-4913-8a83-14714fbf68e6
    internal-label: Decisioning API
  - id: eb547372-2a95-4d13-b0fd-f720c9895880
    internal-label: Edge Decisioning
  - id: 687cafea-8a14-5656-a74f-20be1c58b419
    internal-label: Ranking
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
topic_v2:
  - id: aa2f3246-cb95-4b30-8899-fdf7d73550cc
    internal-label: Reporting
  - id: bbbea26f-9621-49eb-9ab8-e06fb3bbce8c
    internal-label: Artificial intelligence
  - id: cdd65e7e-8839-44a2-bc21-0e03623b5dd1
    internal-label: Optimization
---
# Create AI models {#create-ai-models}

>[!BEGINSHADEBOX]

**On this page:** Build auto-optimization or personalized optimization AI models and connect them to your conversion datasets, so the decisioning engine can automatically rank offers and serve the highest-converting one to each profile.

>[!ENDSHADEBOX]

[!DNL Journey Optimizer] enables you to create **AI models** to rank offers based on your business goals.

>[!CAUTION]
>
>To create, edit, or delete AI models, you must have the **Manage Ranking Strategies** permission. [Learn more](../../administration/high-low-permissions.md#manage-ranking-strategies)

## Access AI models {#access-ai-models}

To access the list of AI models, go to **[!UICONTROL Decisioning]** > **[!UICONTROL Strategy setup]** and select **[!UICONTROL AI models]**. All AI models created in your instance are listed there.

## Create an AI model {#create-ranking-strategy}

>[!CONTEXTUALHELP]
>id="ajo_exd_ai_model_metric"
>title="Optimization metric"
>abstract="[!DNL Journey Optimizer] rank offers based on the **conversion rate** (Conversion rate = Total number of conversion events / Total number of impression events). The conversion rate is calculated using two types of metrics: **Impression events** (offers that are displayed) and **Conversion events** (offers that result in clicks via email or web). These events are automatically captured using the Web SDK or the Mobile SDK that has been provided."

To create an AI model, follow the steps below:

>[!NOTE]
>
>If you plan to use profile or context features in a **[!UICONTROL Personalized optimization]** model, make sure the data is available before you start. Profile attributes must exist in your organization's profile schema. Context data is sent by the Web SDK or Mobile SDK and defined in your datastream configuration. [Learn how to set up context data](../context-data.md)

1. Create a dataset where conversion events will be collected. [Learn how](../data-collection/create-dataset.md)

1. Navigate to the **[!UICONTROL Decisioning]** > **[!UICONTROL Strategy setup]** menu and select **[!UICONTROL AI models]**.

    ![AI models list with AI models highlighted under Strategy setup, a Create AI model button, and Name, Model type, Status and Modified columns.](../assets/ai-model-list.png)

    All the AI models created so far on your instance are listed there.

1. Click the **[!UICONTROL Create AI model]** button.

1. Specify a unique name and if needed a description for the AI model.

1. Select the type of AI model you want to create:
    
    * **[!UICONTROL Auto-optimization]** optimizes offers based on past offer performance. [Learn more](auto-optimization-model.md)
    * **[!UICONTROL Personalized optimization]** optimizes and personalizes offers based on audiences and offer performance. [Learn more](personalized-optimization-model.md)

    ![Create AI model page with the Model type drop-down highlighted and open, offering Auto optimization and Personalized optimization.](../assets/ai-model-types.png)

1. The **[!UICONTROL Optimization metric]** section provides information on the conversion event used by the AI model to calculate offers' ranking.

    [!DNL Journey Optimizer] rank offers based on the **conversion rate** (Conversion rate = Total number of conversion events / Total number of impression events). The conversion rate is calculated using two types of metrics:
    * **Impression events** (offers that are displayed)
    * **Conversion events** (offers that result in clicks via email or web).

    These events are automatically captured using the Web SDK or the Mobile SDK that has been provided. Learn more in the [Adobe Experience Platform Web SDK](https://experienceleague.adobe.com/docs/experience-platform/edge/home.html) overview.

    +++ Optimizing models on custom [!DNL Customer Journey Analytics] metrics

    >[!NOTE]
    >
    >This capability is only available to [!DNL Customer Journey Analytics] customers with admin rights.
    >
    >Before starting, make sure you have integrated Journey Optimizer with Customer Journey Analytics in order to export Journey Optimizer datasets into your default data views. [Learn how to leverage [!DNL Journey Optimizer] data in [!DNL Customer Journey Analytics]](../../reports/cja-ajo.md)

    **[!UICONTROL Personalized optimization]** models are a type of AI model that allow you to define business goals and utilizes customer data to train business-oriented models to serve personalized offers and maximize KPIs.

    By default, personalized optimization models use **offer clicks** as the optimization metric. If you are working with [!DNL Customer Journey Analytics], [!DNL Decisioning] allows you to leverage your own custom metrics to optimize your model on.

    To do this, select the **[!UICONTROL Personalized optimization]** model type and expand the **[!UICONTROL Conversion event]** drop-down. All metrics from your default [!DNL Customer Journey Analytics] [data view](https://experienceleague.adobe.com/en/docs/analytics-platform/using/cja-dataviews/data-views){target="_blank"} display in the list. Select the metric that you want to optimize your model on.

    ![Optimization metric section with the Conversion event drop-down open, listing Offer Clicked and seven-day metrics such as Product Views and Purchases.](../assets/ai-model-custom-metrics.png){width=85%}

    >[!NOTE]
    >
    >By default, metrics in [!DNL Customer Journey Analytics] use a "Last Touch" attribution model, which assigns 100% of the credit to the touchpoint that occurs most recently before conversion.
    >
    >While it is possible to modify the attribution model, not all attribution models are ideal for AI model optimization. We recommend carefully selecting an attribution model that aligns with your optimization goals to ensure model accuracy and performance.
    >
    >For more details on available attribution models and guidance on their use, refer to the [[!DNL Customer Journey Analytics] documentation](https://experienceleague.adobe.com/en/docs/analytics-platform/using/cja-dataviews/component-settings/attribution){target="_blank"}

    +++

1. Select the dataset(s) where the conversion and impression events are collected. Learn how to create such datasets in [this section](../data-collection/create-dataset.md).

    ![Dataset section with a Dataset drop-down and a selected dataset, above an Audiences section with an Add audiences button.](../assets/ai-model-datasets.png){width=85%}
    
    >[!CAUTION]
    >
    >Only the datasets created from schemas associated with the **[!UICONTROL Experience Event - Proposition Interactions]** field group (previously known as mixin) are displayed in the drop-down list.

1. If you are creating a **[!UICONTROL Personalized optimization]** AI model, you can select the audience(s) to use to train the AI model.

    <!--➡️ [Discover this feature in video](#video)-->

    >[!NOTE]
    >
    >You can select up to 50 audiences.

1. If you are creating a **[!UICONTROL Personalized optimization]** AI model, you can also select profile and context attributes to use as features to train the AI model, in addition to or instead of audiences. [Learn more about feature types](personalized-optimization-model.md#how)

    ![Profile features section with a Manage profile features button, above a Context features section with 9 selected and a Manage context features button.](../assets/ai-model-profile-context-attributes.png){width=100%}

    >[!AVAILABILITY]
    >
    >Profile features and context features are currently available as a Limited Availability release. Contact your Adobe representative to gain access.

    +++ Selecting profile and context features

    >[!CAUTION]
    >
    >During Limited Availability, only add profile and context features when creating a new AI model. Do not edit an existing AI model to add these features.

    * In the **[!UICONTROL Profile features]** section, click **[!UICONTROL Manage profile features]** and select up to 50 attributes from your profile schema, such as loyalty tier or churn propensity score. Your selection displays in the right pane. Click **[!UICONTROL Save]**.

      If applicable, data governance (DULE) policies are automatically applied to the selected profile features.

    * In the **[!UICONTROL Context features]** section, click **[!UICONTROL Manage context features]** to define the context attributes sent with the decision request, such as device type, language, or country code. Automatic features (always included) and recommended features (can be removed) are pre-selected. You can add up to 20 additional context features. Click **[!UICONTROL Save]**.

      Context features are only available for decisioning policies used in inbound channels. Context values must be sent in the decision request, using the Web SDK or Mobile SDK and your datastream configuration.

    +++

1. Save and activate the AI model. Once your model is live, you can [monitor its training status and performance](ai-model-observability.md).

Now each time an offer is displayed and/or clicked, you want the corresponding event to be automatically captured by the **[!UICONTROL Experience Event - Proposition Interactions]** field group using the [Adobe Experience Platform Web SDK](https://experienceleague.adobe.com/docs/experience-platform/edge/web-sdk-faq.html#what-is-adobe-experience-platform-web-sdk%3F){target="_blank"} or Mobile SDK.

To be able to send in event types (offer displayed or offer clicked), you must set the correct value for each event type in an experience event that is sent into Adobe Experience Platform. [Learn how](../data-collection/schema-requirement.md)

## Use the AI model {#use-ai-model}

Once the AI model is active, use it as the ranking method of a [selection strategy](../selection-strategies.md#ai-ranking), then add that strategy to a [decision policy](../create-decision-policy.md). Selection strategies and decision policies are built the same way whether they use an auto-optimization or a personalized optimization model.

If your model uses context features, the decision request must also carry the context values. [Learn more](personalized-optimization-model.md#pass-context)

<!--
## How-to video {#video}

Learn how to create a personalized optimization model and how to apply it to a decision.

>[!VIDEO](https://video.tv.adobe.com/v/3419954?quality=12)
-->

{{$include /help/_includes/do-not-localize/experience-decisioning/ai-augmented-ranking-create-ai-models.md}}
