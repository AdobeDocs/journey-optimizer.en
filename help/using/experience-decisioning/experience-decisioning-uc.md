---
title: Decisioning use case
description: Learn how to create decisions and use them in content experiments with the code-based experience channel
feature: Decisioning, Use Cases
topic: Integrations
role: User
level: Intermediate, Experienced
exl-id: 09770df2-c514-4217-a71b-e31c248df543
version: Journey Orchestration
TQID: 'https://experienceleague.adobe.com/aDWJPWR3IA1EOvCxgqg9vf7KGgw3w4bzsJIZdaUphu4'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: a4cb03e1-327e-499d-9de8-e0c0db8a63a2
    internal-label: Decision capabilities
  - id: a984631b-2bae-4860-9b15-69c41a799dcb
    internal-label: APIs and SDKs
  - id: df64005d-8f9a-422e-ba4d-c6f6dc3454b4
    internal-label: Use cases
subfeature_v2:
  - id: a7a194a0-75e2-4913-8a83-14714fbf68e6
    internal-label: Decisioning API
  - id: eb547372-2a95-4d13-b0fd-f720c9895880
    internal-label: Edge Decisioning
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
  - id: d378ca77-2da1-4f39-ad92-1917fe974a38
    internal-label: Experienced
topic_v2:
  - id: aa2f3246-cb95-4b30-8899-fdf7d73550cc
    internal-label: Reporting
  - id: b5ce8718-c3af-4fdb-a1a9-fca32f83a87c
    internal-label: Implementation
  - id: bcc5edb5-84c3-4940-9f84-ed88b6c16274
    internal-label: Experimentation
---
# Use decisioning in a code-based experience with content experiment {#experience-decisioning-uc}

>[!BEGINSHADEBOX]

**On this page:** Follow a use case that builds two selection strategies and compares ranking methods in a code-based experience content experiment, so you can determine which decisioning approach performs best for your audience.

>[!ENDSHADEBOX]

This use case presents all the steps needed to use Decisioning with the [!DNL Journey Optimizer] code-based channel.

➡️ [Discover a use case in video](#video)

>[!NOTE]
>
>The legacy Decision management capability is not supported with the code-based experience channel.

In this example, you are unsure if a specific ranking formula will perform better than the pre-assigned offer priorities. To measure which one performs best for your target audience, you create a campaign using [Content experiment](../content-management/content-experiment.md) where you define two delivery treatments:

* The first treatment uses **priority** as the ranking method.
* The second treatment uses **a formula** as the ranking method.

>[!NOTE]
>
>For implementation details on testing and deduplication when using decisioning in code-based experiences, refer to [this page](../code-based/code-based-decisioning-implementations.md).

## Create selection strategies

First, you need to build two selection strategies: one with priority as the ranking method, and another one with a formula as the ranking method.

>[!NOTE]
>
>You can also create single decision items without having to run through a selection strategy. The priority set for each item will apply.

### Create a strategy using priority

To build the first selection strategy with priority as the ranking method, follow the steps below.

1. Create a decision item. [Learn how](items.md)

1. Set the **[!UICONTROL Priority]** of the decision item compared to others. If a profile qualifies for multiple items, a higher priority grants the item precedence over others.

    ![Create offer item screen on the Attributes step, with the Priority field set to 10 highlighted by a red box, below the Offer name, Description and date fields.](assets/exd-uc-item-priority.png){width="90%"}

    >[!NOTE]
    >
    >The priority is an integer data type. All attributes that are integer data types should contain integer values (no decimals).

1. Set the decision item's eligibility:

    * Define audiences or rules to restrict the item to specific profiles only. [Learn more](items.md#eligibility)

    * Set capping rules to define the maximum number of times an offer can be presented. [Learn more](items.md#capping)

1. If needed, repeat the steps above to create additional decision items.

1. Create a **collection** where your decision item(s) will be included. [Learn more](collections.md)

1. Create a [selection strategy](selection-strategies.md#create-selection-strategy) and select the [collection](collections.md) that contains the offer(s) to consider.

1. [Choose the ranking method](#select-ranking-method) to use to select the best offer for each profile. In this case, select **[!UICONTROL Offer priority]**: if multiple offers are eligible for this strategy, the Decisioning engine uses the value set as **[!UICONTROL Priority]** in the offer(s). [Learn more](selection-strategies.md#offer-priority)

    ![Create selection strategy screen with a red box around the Ranking method section, where Offer priority is selected, below the name, catalog, collection and eligibility fields.](assets/exd-uc-strategy-priority.png){width="90%"}

### Create another strategy using a formula

To build the second selection strategy with a formula as the ranking method, follow the steps below.

1. Create a decision item. [Learn how](items.md)

    <!--Do you need to set the same **[!UICONTROL Priority]** as for the first decision item, or it won't be considered at all?-->

1. Set the decision item's eligibility:

    * Define audiences or rules to restrict the item to specific profiles only. [Learn more](items.md#eligibility)

    * Set capping rules to define the maximum number of times an offer can be presented. [Learn more](items.md#capping)

1. If needed, repeat the steps above to create additional decision items.

1. Create a **collection** where your decision item(s) will be included. [Learn more](collections.md)

1. Create a [selection strategy](selection-strategies.md#create-selection-strategy) and select the [collection](collections.md) that contains the offer(s) to consider.

1. [Choose the ranking method](#select-ranking-method) you want to use to select the best offer for each profile. In this case, select **[!UICONTROL Formula]** to use a specific calculated score to determine which eligible offer to deliver. [Learn more](selection-strategies.md#ranking-formula)

    ![Create selection strategy screen with a red box around the Ranking method section, where Formula is selected and the formula name is shown above an Edit button.](assets/exd-uc-strategy-formula.png){width="90%"}

## Build a code-based experience campaign

Once you have configured the two selection strategies, create a code-based experience campaign where you define a different treatment for each strategy, in order to compare which one performs best.

1. Create a campaign, and select the **[!UICONTROL Code-base experience]** action. [Learn more](../code-based/create-code-based.md)

1. From the campaign summary page, click **[!UICONTROL Create experiment]** to configure your content experiment. [Learn how](../content-management/content-experiment.md)

    ![Code-based experience campaign screen with a red box around the Create experiment button in the Content experiment section, below the Action section and its configuration field.](assets/exd-uc-create-experiment.png){width="90%"}

1. From the campaign summary page, select a code-based configuration, and click **[!UICONTROL Edit content]**.

    ![Campaign Action section with a red box around the code-based experience configuration field and an arrow pointing to the highlighted Edit content button, above the Content experiment section.](assets/exd-uc-edit-cbe-content.png){width="90%"}

1. From the content edition window, to start personalizing **Treatment A**, click **[!UICONTROL Edit code]**.

    ![Content editing window with a red box around the Treatments pane listing Treatment A and its Code-based experience, an arrow to the empty preview, and a red box around the Edit code button.](assets/exd-uc-experiment-treatment-a.png){width="90%"}

1. From the [code editor](../code-based/create-code-based.md#edit-code), select **[!UICONTROL Decision policy]**, click **[!UICONTROL Add decision policy]** and fill in the decision details. [Learn more](create-decision.md#add)

   ![Code editor with the Decision policy item highlighted in the left menu and the Add decision policy button highlighted in the center pane, next to an empty code area.](assets/decision-code-based-create.png){width="90%"}

1. In the **[!UICONTROL Strategy sequence]** section, click the **[!UICONTROL Add]** button, and choose **[!UICONTROL Selection strategy]**. [Learn more](create-decision.md#select)

    ![Create decision policy dialog on the Strategies step, with the cursor on the Add button and its menu open showing Selection strategy and Decision item, above a Select fallback button.](assets/decision-code-based-strategy-sequence.png){width="80%"}

    >[!NOTE]
    >
    >You can also select **[!UICONTROL Decision item]** to add single items without having to run through a selection strategy. The priority set for each item will apply.

1. Select the first strategy that you created - the one with priority as the ranking method.

    ![Add a selection strategy dialog listing strategies with collection, ranking method, eligibility and last modified columns, with one strategy using the Offer priority ranking method checked.](assets/exd-uc-experiment-strategy-priority.png){width="90%"}

1. Save your changes and click **[!UICONTROL Create]**. The new decision is added under **[!UICONTROL Decision policy]**.

1. Click the **[!UICONTROL Insert policy]** button. The code corresponding to the decision policy is added. Then add all the attributes you want to the code, including profile attributes. [Learn more](create-decision.md#create-decision)

    ![Code editor with the decision policy name highlighted in a red box, an arrow pointing to the Insert policy button, and the inserted loop over the policy items shown in the code area.](assets/exd-uc-experiment-insert-policy.png){width="90%"}

1. Save your changes.

1. Go back to the content edition window, select the + button to add **Treatment B**, select it and click **[!UICONTROL Edit code]**.

    ![Treatments pane with the plus button highlighted and the cursor on it, Treatment A and Treatment B each listing a Code-based experience, and the Edit code button highlighted below the empty preview.](assets/exd-uc-experiment-treatment-b.png){width="90%"}

1. Repeat steps 5 and 6 above to create another decision policy and select the second selection strategy that you created - the one with the formula as the ranking method. <!--Do you need to create exactly the same content to compare only the ranking method?-->

    ![Add a selection strategy dialog with the strategy using the Formula ranking method checked, in the list of strategies with their collection, ranking method, eligibility and last modified date.](assets/exd-uc-experiment-strategy-formula.png){width="90%"}

1. Edit your decision policy as wanted (see steps 8 and 9 above).

1. Save your changes and [publish your code-based-experience campaign](../code-based/publish-code-based.md).

After running the experiment, track how your campaign treatments are performing with the [experimentation campaign report](../reports/campaign-global-report-cja-experimentation.md).<!-- and [report on decisioning](cja-reporting.md).--> You can then interpret the results of your experiment. [Learn how](../content-management/get-started-experiment.md#interpret-results)

If the result is conclusive:

* You can push the treatment with the best performing ranking to all your customers.
* Or you can create a new campaign using the selection strategy where the best performing ranking method is replicated.

## How-to video {#video}

Discover an end-to-end walkthrough showing how to use Decisioning in a code-based experience.

>[!VIDEO](https://video.tv.adobe.com/v/3451100/?learn=on&enablevpops)

{{$include /help/_includes/do-not-localize/experience-decisioning/ai-augmented-experience-decisioning-uc.md}}
