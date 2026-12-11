---
title: Build rules
description: Learn how to work with rules
feature: Decisioning, Campaigns, Journeys, Activities
topic: Integrations, Content Management
role: User
level: Intermediate
exl-id: 033a11b8-c848-4e4a-b6f0-62fa0a2152bf
version: Journey Orchestration
TQID: 'https://experienceleague.adobe.com/yfeFpaNi0rYVeyXdzaZ7SfoZnu-BkyivCMDzED7dpsM'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: a4cb03e1-327e-499d-9de8-e0c0db8a63a2
    internal-label: Decision capabilities
  - id: a984631b-2bae-4860-9b15-69c41a799dcb
    internal-label: APIs and SDKs
  - id: a653cc2e-bc85-4353-a306-399e5b247978
    internal-label: Journey Optimizer campaigns
  - id: d998adac-2f81-400b-a669-d07bb196e4eb
    internal-label: Journeys
  - id: b3538224-471e-4c63-a444-9b19d89ae29c
    internal-label: Activities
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
topic_v2:
  - id: cdd65e7e-8839-44a2-bc21-0e03623b5dd1
    internal-label: Optimization
---
# Build rules {#rules}

>[!BEGINSHADEBOX]

**On this page:** Build reusable decision rules and targeting rules, so you can control which decision items and personalized content are shown to which audiences across your campaigns and journeys.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_exd_config_rules"
>title="Create rules"
>abstract="You can create two types of rules: **decision rules** that can be used in decision items or selection strategies, to control which items should be presented to which audience, or **targeting rules** to determine specific audience segments eligible to receive personalized content, or to enter a specific journey path.<br/><br/>When creating a decision rule, you can select **[!UICONTROL Enable dataset lookup]** to use Adobe Experience Platform data. This allows you to define eligibility criteria based on dynamic, external attributes, ensuring decision items are only shown when relevant."

## About rules {#about}

In [!DNL Journey Optimizer], you can create two types of reusable rules:

* [Decision rules](#decision-rules)
* [Targeting rules](#targeting-rules)

>[!BEGINSHADEBOX]

![Coworker icon](../start/assets/coworker-icon.png){width="20"} **Ask Coworker** - If you have access to Coworker, you can also create, explain, simulate, and optimize rules conversationally using the **Decisioning Rule Workflow** skill.

Try this prompt: *Create an eligibility rule targeting loyalty members in tier 2 or above.*

[Explore Coworker skills for Decisioning](experience-decisioning-coworker-skills.md#rules-ranking)

>[!ENDSHADEBOX]

### Decision rules {#decision-rules}

Decision rules allow you to define the audience for decision items by applying constraints, either directly at the decision item level, or within a specific selection strategy. This enables you to precisely control which items should be presented to whom.

For instance, let's consider a scenario where you have decision items featuring Yoga-related products designed for women. With decision rules, you can specify that these items should only be displayed to profiles whose gender is 'Female' and who have indicated a 'Point of Interest' in 'Yoga'.

>[!NOTE]
>
>In addition to item and selection strategy level decision rules, you can also define your intended audience at the campaign level. [Learn more](../campaigns/create-campaign.md#audience)

### Targeting rules {#targeting-rules}

>[!AVAILABILITY]
>
>Targeting rules are currently in Limited Availability. Contact your Adobe representative to gain access.
>
>Please note this capability is only available to organizations that have purchased the **Decisioning** add-on offering. It will be progressively rolled out to all customers.

Targeting rules allow to determine specific qualifications that must be met for a customer to be eligible to receive personalized content or to enter a specific journey path, based on specific audience segments, which enables you to target sub-audiences in your journeys and campaigns.

Many times, they are a combination of multiple attributes, in addition to customer behavior events and context data. To save you time and effort, you can create targeting rules once and reuse them across your journeys and campaigns, with the ability to quickly modify them inline at the time of authoring.

You can use these rules either:

* When creating [content optimization targeting](../building-journeys/path-targeting.md) in journeys or campaigns;
* When building [journey path optimization](../building-journeys/path-targeting.md).

➡️ [Discover this feature in video](#video)

## Access rules {#access}

The list of rules is accessible in the **[!UICONTROL Decisioning]** > **[!UICONTROL Strategy setup]** menu.

The following actions are available:

* You can filter on the rule entity (**[!UICONTROL Decision item]** or **[!UICONTROL Targeting]** - [Learn more](#about)).

* Select a rule by clicking its name and edit it using the rule builder. [Learn how](#create)

* From the **[!UICONTROL More actions]** button located next to each item, you can:

    * If you selected the **[!UICONTROL Decision item]** entity, add the rule to a package in order to export it to another sandbox. Learn how to [export objects to another sandbox](../configuration/copy-objects-to-sandbox.md).
    * Duplicate a rule.
    * Delete a rule.

![Rules list filtered by a search term, with the Rule entity filters Decision item and Targeting on the left and the More actions menu open showing Add to package, Duplicate and Delete.](assets/rules-list.png){width=100%}

* Click the **[!UICONTROL More info]** icon to display the formula that makes up the rule.

![Rules list with the cursor on the More info icon next to a rule name, displaying a tooltip with the formula that makes up the rule.](assets/rule-formula.png){width=60%}

## Create a rule {#create}

To create a rule, follow these steps:

1. Navigate to **[!UICONTROL Decisioning]** > **[!UICONTROL Strategy setup]** > **[!UICONTROL Rules]**, then click the **[!UICONTROL Create rule]** button.

1. In the **[!UICONTROL Create rule]** dialog, choose one of the following tabs:

    * **[!UICONTROL Create from scratch]** to continue in the rule creation flow.
    * **[!UICONTROL Create with AI]** to use AI-assisted authoring. Describe the rule you want to create then and confirm. You are redirected to the rule builder and AI Assistant generates a rule suggestion in the right pane. For more information on how to generate a rule using AI, refer to [Build a rule with AI](#build-rule-with-ai) section.

        >[!NOTE]
        >
        >This capability is available to organizations with access to Adobe AI capabilities.

1. If you chose **[!UICONTROL Create from scratch]**, select the rule entity to specify which type of object the rule is being created for.

    ![Create rule dialog on the Create from scratch tab, with the Decision item rule entity selected, the Enable dataset lookup toggle, the Schemas checkboxes and the cursor on the Confirm button.](assets/rules-select-entity.png){width=90%}

    * **[!UICONTROL Decision item]** - The rule can be applied on a [decision item](#decision-rules) in the context of Decisioning;
    * **[!UICONTROL Targeting]** - The rule can be used when building [targeting](#targeting-rules) rules, either as part of [content optimization](../building-journeys/path-targeting.md) in a campaign or a journey, either in the [Optimize journey activity](../building-journeys/path-targeting.md).

    If you create a **[!UICONTROL Decision item]** rule, you can select **[!UICONTROL Enable dataset lookup]** to use data from Adobe Experience Platform to enrich your decision logic with external data. This is especially useful for attributes that frequently change, such as product availability, or real-time pricing. [Learn how to use Adobe Experience Platform data for decisioning](../experience-decisioning/aep-data-exd.md)

1. The rule creation screen opens. Name your rule and provide a description.

1. Build the rule to suit your needs using the Adobe Experience Platform Segment Builder. To do this, you can leverage various data sources such as:
    * Profile attributes;
    * Decision item attributes - only available when creating a **[!UICONTROL Decision item]** rule;
    * Audiences;
    * Context data coming from Adobe Experience Platform. [Learn how to leverage context data](context-data.md)

    ![Rule builder with the Fields pane on the left, two conditions joined by And in the center, and the Audience properties pane with Name and Description fields on the right.](assets/decision-rules-build.png){width=85%}

    The Segment Builder provided to create rules presents some specificities compared to the one used with the Adobe Experience Platform Segmentation service. However, the global process described in the documentation is valid to build rules in [!DNL Journey Optimizer]. [Learn how to build segment definitions](../audience/creating-a-segment-definition.md)

    >[!NOTE]
    >
    >Rules do not support attributes that you reach through a relationship between schemas. A campaign that uses a decision policy with such a rule cannot be activated.

1. As you are adding and configuring new fields in the workspace, the **[!UICONTROL Audience properties]** pane displays information on the estimated profiles belonging to the audience. Click **[!UICONTROL Refresh estimate]** to update data.

    ![Segment builder canvas with a red box around the Audience properties pane, showing the estimated profiles count, a percentage gauge and the Refresh estimate, View profiles and Code view links.](assets/decision-rule-audience-properties.png){width=85%}

    >[!NOTE]
    >
    >Profile estimates are unavailable when the rule parameters include data that are not stored in the profile, such as context data.

1. Once your rule is ready, click **[!UICONTROL Create]**. The created rule appears in the list and, according to the entity you created, is available for use:

    * In **decision items** and **selection strategies** to govern the presentation of decision items to profiles;
    * Or when building **targeting** in content optimization or path optimization.

>[!NOTE]
>
>The nesting depth in a rule is limited to 30 levels. This is measured by counting the closing parentheses `)` in the PQL string.
>
>A rule string can be up to 15KB in size for UTF-8 encoded characters. This is equivalent to 15,000 ASCII characters (1 byte each), or 3,750–7,500 non-ASCII characters (2–4 bytes each).
>
>[Learn more about Eligibility rules Guardrails & limitations](decisioning-guardrails.md#eligibility-rules)

## Build a rule with AI {#build-rule-with-ai}

>[!NOTE]
>
>This capability is available to organizations with access to Adobe AI capabilities. It is only available for a set of organizations (Limited Availability). To gain access, contact your Adobe representative.
>
>At this time, AI-assisted rule generation does not support Journey context data-based expression generation.

You can start AI-assisted rule authoring from two places:

* From the Create rule dialog, in the **[!UICONTROL Create with AI]** tab:

    ![Create rule dialog on the Create with AI tab, showing four example prompts, a text box with a prompt typed in, and the Cancel and Confirm buttons.](assets/rule-ai-create.png){width=85%}

* From the rule builder, using the **[!UICONTROL AI Assistant]** button.

    ![Edit rule screen with the cursor on the AI Assistant button in the top bar, next to the View usage, Cancel and Save buttons.](assets/rule-ai-generate.png){width=85%}

In the AI Assistant pane, describe the rule you want to build in plain language. The AI Assistant generates a rule suggestion, that you can apply to the builder, or discard.

![Rule assistant pane with a prompt and a suggested rule showing its name, description and expression, the Apply to builder and Discard buttons, and a text box to describe the rule to create.](assets/rule-ai-generate-prompt.png)

>[!CAUTION]
>
>When you click **[!UICONTROL Apply to builder]**, the AI-generated rule replaces any existing rule logic currently built in the builder canvas.

## Simulate your rule {#simulate-rules}

Before using a rule in your decisioning strategy or campaign, you can test it with sample or generated data to validate the rule logic and ensure it behaves as expected.

### Access the simulation workspace

1. Open an existing rule or [create a new one](#create) then click the **[!UICONTROL Simulate rule]** button.

    ![Create rule screen with the cursor on the Simulate rule button in the top bar, next to Cancel and Create, and a single attribute condition in the builder.](assets/rule-simulate-button.png)

1. The simulation screen opens with several sections:

    ![Simulate screen with no test variants yet: Test Variants section with the Generate, Create sample and Remove all buttons, plus the Rule expression and Simulation result sections with no variant selected.](assets/rule-simulate-new.png)

    * **Test Variants**: Where you generate or create manual test variants
    * **Rule expression**: Displays the rule definition for reference
    * **Simulation result**: Shows whether the Profile will be eligible by this Rule or not

### Add test variants

1. Add test variants with the attributes required by your rule using one of the following methods:
    * To create a manual sample, select the **[!UICONTROL Create sample]** button.
    * To generate test variants using AI, click the **[!UICONTROL Generate]** button.

    >[!NOTE]
    >
    >AI-based test variant generation is available to organizations with access to Adobe AI capabilities.

The Test variants section is automatically populated with the created or generated samples. Each variant includes  attributes used in your rule. You can edit the field values directly to simulate different scenarios.

### Populate variants with Adobe Experience Platform test profiles

Once you have created or generated a variant, you can use attributes from an [Adobe Experience Platform test profile](../audience/creating-test-profiles.md) to populate its attributes.

1. Select **[!UICONTROL Edit]** on a variant then click the **[!UICONTROL Select AEP profile]** button.

    ![Simulate screen with an expanded test variant, the cursor on the Select AEP profile button above its profile attributes, a list of offer items, and the ranked offers with scores on the right.](assets/rule-simulate-aep.png)

1. Select an identity namespace, enter the corresponding identity value.

    The **Recents** area lists profiles that you have successfully applied. Recent profiles are stored in the browser per organization and sandbox, are ordered with the newest first, and are limited to 10 entries.

    ![Select AEP profile screen with the Identity namespace and Identity value fields, a disabled Select profile button, and an empty Recents table showing the message No recent profiles.](assets/ranking-formula-simulate-aep-recents.png)

1. Click the **[!UICONTROL Select profile]** button. The test profile's attributes are added to the selected variant.

### View the simulation results

To view the rule evaluation results, select a test variant from the list. The Simulation result area shows whether the Profile will be eligible by this Rule or not.

In the example below, the first test variant shows a **[!UICONTROL Pass]** simulation result, while the second test variant shows a **[!UICONTROL Failed]** result.

| Pass example | Failed example |
| --- | --- |
| ![Simulate screen with Test Data 1 selected and its Favorite Category attribute listed, and the Simulation result showing Pass with the evaluation output Eligible.](assets/rule-simulate-pass.png) | ![Simulate screen with Test Data 2 (Favorite Category: fitness) selected, and the Simulation result showing False with the evaluation output Not eligible.](assets/rule-simulate-fail.png) |
| The variant data satisfies all rule conditions, so the profile qualifies for the rule. | One or more conditions are not met, so the profile does not qualify for the rule. |

## AI-powered rule optimization {#optimize}

[!DNL Journey Optimizer] can automatically analyze rules and suggest simplifications that preserve the original logic. Only rules whose PQL expression is larger than **2 KB** (UTF-8 encoded) are eligible, smaller expressions are not analyzed. When a simplification is found, a red **[!UICONTROL Optimize]** indicator appears next to the rule in the inventory.

>[!NOTE]
>
>AI-powered rule optimization relies on the same generative AI capabilities as **Generate Content**, and uses the same access controls. Users must be granted the **[!UICONTROL Generate Content]** permission on the **[!UICONTROL AI Assistant]** resource. For details, refer to [Access Generate Content](../content-management/gs-generative.md#generative-access).

![Rules list with the information icon shown in red next to some rule names, and the cursor on the icon of the first rule.](assets/decision-rules-ai.png)

To optimize a rule:

1. In the rules inventory, click the red indicator icon next to the rule name.

1. The **[!UICONTROL Optimize]** window opens, displaying the original PQL expression alongside the AI-suggested version.

    ![Optimize dialog over the Rules list, with a warning to optimize the PQL, an Original box holding a long PQL expression, and the Cancel, Download Optimization Analysis (TSV) and Apply buttons.](assets/decision-rules-ai-details.png)

1. To validate that both expressions behave identically, click **[!UICONTROL Download Optimisation Analysis (TSV)]** to download a file showing how simulated profiles are evaluated against each version.

1. Once satisfied, click **[!UICONTROL Apply]** to replace the original expression with the optimized one.

## How-to video {#video}

Learn how to create, duplicate, and apply reusable **targeting rules** in Adobe Journey Optimizer to efficiently personalize campaigns based on customer attributes like region, language, and behavior—saving time while enhancing audience precision.

>[!VIDEO](https://video.tv.adobe.com/v/3476127/?quality=12)

{{$include /help/_includes/do-not-localize/experience-decisioning/ai-augmented-rules.md}}
