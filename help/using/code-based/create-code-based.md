---
title: Create code-based experiences
description: Learn how to create code-based experiences in Journey Optimizer
feature: Code-based Experiences
topic: Content Management
role: User
level: Experienced
exl-id: 25c2c448-9380-47b0-97c5-16d9afb794c5
TQID: 'https://experienceleague.adobe.com/sXmKdCTKfU1Kjq2k7CeibiUw6z1DlW3J2vVOtCSiVFQ'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: d0a62d3c-b79e-47e4-929e-40ef3cffa037
    internal-label: Communication channels
  - id: a984631b-2bae-4860-9b15-69c41a799dcb
    internal-label: APIs and SDKs
  - id: 1210f62b-45d9-5d36-8d8d-0f9049ffa368
    internal-label: Code-based Experiences
subfeature_v2:
  - id: f88eedcc-cf3e-46b8-9e94-0293589325f3
    internal-label: Code based channel
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: d378ca77-2da1-4f39-ad92-1917fe974a38
    internal-label: Experienced
topic_v2:
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
---
# Create code-based experiences {#create-code-based}

>[!BEGINSHADEBOX]

**On this page:** Learn how to create code-based experiences in a journey or campaign and edit their content using the personalization editor.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_journey_action_code_based"
>title="Code-based experience action"
>abstract="A code-based experience inbound action delivers a code-based experience to profiles when they reach this step of the journey. The label identifies the activity in the journey canvas, and the action references a code-based configuration that defines the content shown. The **Optimization** section can include content experiments or targeting rules. A **Wait** node is automatically inserted after this activity (3 days by default), giving profiles time to view the experience."
>additional-url="https://experienceleague.adobe.com/en/docs/journey-optimizer/using/orchestrate-journeys/about-journey-building/journey-action#add-action" text="Get started with channel actions"

In [!DNL Journey Optimizer], you can create code-based experiences in a journey or a campaign.

## Add a code-based experience through a journey or a campaign {#create-code-based-experience}

To start building your code-based experience through a journey or a campaign, follow the steps below.

>[!BEGINTABS]

>[!TAB Add a code-based experience to a journey]

To add a **code-based experience** activity to a journey, follow these steps:

1. [Create a journey](../building-journeys/journey-gs.md).

1. Start your journey with an [Event](../building-journeys/general-events.md) or a [Read Audience](../building-journeys/read-audience.md) activity.

1. Drag and drop an **[!UICONTROL Action]** activity from the **[!UICONTROL Actions]** section of the palette. Learn more about the [Action activity](../building-journeys/journey-action.md).

    >[!IMPORTANT]
    >
    >Legacy native channel activities (Email, Push, Mobile, In-app, Web, Code-based experience, and Content Card) are deprecated as of the March 2026 release. Existing journeys using these activities continue to work without any changes—no migration is required.

1. Select **[!UICONTROL Code-based experience]** as the action type.

   ![Code-based experience action on the journey canvas with its configuration pane](assets/code-based-activity-journey.png)

    >[!NOTE]
    >
    >As **Code-based experience** is an inbound experience activity, it comes with a 3-day **Wait** activity. [Learn more](../building-journeys/wait-activity.md#auto-wait-node)

1. Enter a **[!UICONTROL Label]** to identify your action in the journey canvas.

1. Click the **[!UICONTROL Configure action]** button.

1. You are directed to the **[!UICONTROL Actions]** tab. From there, select or create the code-based experience configuration to use. [Learn more](code-based-configuration.md)

    ![Actions tab with the Code-based experience configuration field](assets/code-based-activity-config.png)

    >[!NOTE]
    >
    >When you have multiple code-based experience actions using the same channel configuration, the journey's **[!UICONTROL Priority score]** determines what is delivered to the end-user if they qualify for more than one action. [Learn more on priority scores](../conflict-prioritization/priority-scores.md)

1. Select the **[!UICONTROL Edit content]** button and edit your content as desired using the personalization editor. [Learn more](#edit-code)

    You can also use an existing content template as a basis for your code content. Note that the templates available to choose are scoped to either HTML or JSON based on the channel configuration that has been chosen beforehand. [Learn how to use content templates](../content-management/use-content-templates.md)

1. You can add one or more inbound actions to your code-based experience by clicking the **[!UICONTROL Add action]** button. [Learn more](../delivery/multiple-inbound-actions.md)

1. Go back to the journey canvas. If necessary, complete your journey flow by dragging and dropping additional actions or events. [Learn more](../building-journeys/about-journey-activities.md)

For more information on how to create, configure and publish a journey, refer to [this page](../building-journeys/journey-gs.md).

>[!TAB Create a code-based experience campaign]

To start building your **code-based experience** through a campaign, follow the steps below.

1. Create a campaign. [Learn more](../campaigns/create-campaign.md)

1. Select the **Scheduled - Marketing** campaign type.

1. Complete the steps to create a campaign, such as the campaign properties, [audience](../audience/about-audiences.md), and [schedule](../campaigns/create-campaign.md#schedule). For more information on how to configure a campaign, refer to [this page](../campaigns/get-started-with-campaigns.md).

    >[!CAUTION]
    >
    >Custom upload (CSV) audiences are not supported for code-based experiences. [Learn more](../audience/target-audiences.md#guardrails)

1. Select the **[!UICONTROL Code-based experience]** action.

1. Select or create the code-based experience configuration to use. [Learn more](code-based-configuration.md)

    ![Action section of a campaign with the Code-based experience configuration field](assets/code-based-campaign-surface.png)

    >[!NOTE]
    >
    >When you have multiple code-based experience actions using the same channel configuration, the campaign's **[!UICONTROL Priority score]** determines what is delivered to the end-user if they qualify for more than one action. [Learn more on priority scores](../conflict-prioritization/priority-scores.md)

1. Edit your content as desired using the personalization editor. [Learn more](#edit-code)

    You can also use an existing content template as a basis for your code content. Note that the templates available to choose are scoped to either HTML or JSON based on the channel configuration that has been chosen beforehand. [Learn how to use content templates](../content-management/use-content-templates.md)

    <!--![](assets/code-based-campaign-edit-content.png)-->

For more information on how to create, configure and activate a campaign, refer to [this page](../campaigns/get-started-with-campaigns.md).

➡️ [Learn how to create a code-based experience campaign in this video](#video)

>[!ENDTABS]

## Edit the code content {#edit-code}

>[!CONTEXTUALHELP]
>id="ajo_code_based_experience"
>title="Use the personalization editor"
>abstract="Insert and edit the code you want to deliver as part of this code-based experience action."
>additional-url="https://experienceleague.adobe.com/en/docs/journey-optimizer/using/content-management/personalization/personalization-build-expressions" text="Work with the personalization editor"

To edit the content of your code-based experience, follow the steps below.

1. From the journey activity or the campaign edition screen, select **[!UICONTROL Edit code]**.

    ![Edit code button in the Code-based experience pane of a campaign](assets/code-based-campaign-edit-code.png)

    >[!NOTE]
    >
    >If you are using a code-based experience content template with predefined editable form fields, you can manage the content of these fields without opening the personalization editor. [Learn more](code-based-form-fields.md)

1. The [personalization editor](../personalization/personalization-build-expressions.md) opens. It is a non-visual experience creation interface which allows you to author your code.

1. You can switch the authoring mode from HTML to JSON, and vice versa.

    ![Mode drop-down in the personalization editor for switching between HTML and JSON](assets/code-based-campaign-code-editor.png)

    >[!CAUTION]
    >
    >Changing the authoring mode will result in losing all of your current code, so make sure to switch modes before you start authoring.

1. Enter your code as needed. You can leverage the [!DNL Journey Optimizer] personalization editor with all its personalization and authoring capabilities. [Learn more](../personalization/personalization-build-expressions.md)

1. You can add HTML or JSON expression fragments if needed. [Learn how](../personalization/use-expression-fragments.md)

    You can also save part of your code content as a fragment. [Learn how](../content-management/fragments.md#visual-expression)

1. With code-based experiences, you can use the Decisioning feature. Select the **[!UICONTROL Decision policy]** icon from the left bar and click **[!UICONTROL Add decision policy]**. [Learn more](../experience-decisioning/create-decision.md#create-decision)

    ![Decision policy section of the code editor with the Add decision policy button](assets/code-based-campaign-create-decision.png)

    <!--![](../experience-decisioning/assets/decision-code-based-create.png)-->

    From the journey or campaign edition screen, you can also directly add a decision policy without opening the personalization editor. Use the dedicated icon on the right rail to display the **[!UICONTROL Decisioning]** section.

    ![Decisioning section displayed in the right rail of a code-based experience campaign.](assets/code-based-campaign-show-decisioning.png)

    If a decision policy is already associated with your code-based experience, for example through a content template, the **[!UICONTROL Decisioning]** section displays it. You can then change or edit it from there, without opening the code editor. [Learn more](code-based-form-fields.md#edit-form-fields)

    The detailed steps to create a decision policy are presented in [this section](../experience-decisioning/create-decision.md#create-decision).

1. Click **[!UICONTROL Save and close]** to confirm your changes.

Now as soon as your developer makes an API or SDK call to fetch content for the surface defined in your channel configuration, the changes will be applied to your web page or app.

## How-to video{#video}

The video below shows how to create a code-based experience campaign, configure its properties, test, and publish it.

>[!VIDEO](https://video.tv.adobe.com/v/3428868/?quality=12&learn=on)

{{$include /help/_includes/do-not-localize/code-based/ai-augmented-create-code-based.md}}
