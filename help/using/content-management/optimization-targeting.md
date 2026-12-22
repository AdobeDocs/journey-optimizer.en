---
solution: Journey Optimizer
product: journey optimizer
title: Use targeting in message optimization
description: Learn how to leverage targeting rules to deliver personalized content to specific audience segments.
role: User
level: Intermediate
keywords: targeting, optimization, audience, personalization, rules
exl-id: ced2248a-e0fb-4fc5-b00b-13972618eeb9
TQID: https://experienceleague.adobe.com/TbxDXnkVruD3-kutQx5eA5IbF1XawoB40WgqLVZnEMs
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
  - id: bcc5edb5-84c3-4940-9f84-ed88b6c16274
    internal-label: Experimentation
  - id: cdd65e7e-8839-44a2-bc21-0e03623b5dd1
    internal-label: Optimization
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
subfeature_v2:
  - id: f29a52db-c90c-4345-902e-b586d1406d8d
    internal-label: Content experiment
---
# Use targeting {#targeting}

>[!BEGINSHADEBOX]

**On this page:** Learn how to use targeting rules to deliver personalized content to specific audience segments based on profile attributes, contextual data, or audience membership.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_content_targeting_fallback"
>title="What is fallback content?"
>abstract="Fallback content allows your audience to receive a default content when no targeting rule is qualified.</br>If you do not select this option, any audience that doesn't qualify for a targeting rule defined above will not receive content."

Targeting delivers personalized content to specific audience segments based on user profile attributes or contextual attributes.

Unlike experimentation, which is a random assignment of a message's content, targeting is deterministic in terms of delivering the content to the right audience.

With targeting, specific rules can be defined based on:

* **User profile attributes** such as location (e.g. geo-targeting), age, or preferences. For example, users in the US see a "Golden Gate" promotion, while users in France see an "Eiffel Tower" promotion.

* **Contextual data** such as device type (e.g. device-targeting), time of day, or session details. For example, desktop users receive desktop-optimized content, while mobile users receive mobile-optimized content.

* **Audiences** which can be used to include or exclude profiles that have a particular audience membership.

To set up targeting, follow the steps below.

1. Create a [journey](../building-journeys/journey-gs.md#jo-build) or a [campaign](../campaigns/create-campaign.md).

    >[!NOTE]
    >
    >If you are in a journey, add an **[!UICONTROL Action]** activity, choose a channel activity and select **[!UICONTROL Configure action]**. [Learn more](../building-journeys/journey-action.md#add-action)

1. From the **[!UICONTROL Actions]** tab, select at least one action.

1. In the **[!UICONTROL Optimization]** section, select **[!UICONTROL Create targeting rule]**.

    ![Create targeting rule button in the Optimization section of the Actions tab](../campaigns/assets/msg-optimization-select-targeting.png){width=85%}

1. Click **[!UICONTROL Create rule]** > **[!UICONTROL Create new]** and use the rule builder to define your criteria on the go.

    ![Create rule menu with Create new option for a targeting rule](../campaigns/assets/msg-optimization-create-rule.png){width=100%}

    For example, define a rule for US residents, a rule for France residents, and a rule for India residents.

    ![Targeting rule settings screen with rules for US, France and India residents](../campaigns/assets/msg-optimization-create-targeting.png){width=85%}

1. You can also click **[!UICONTROL Create rule]** > **[!UICONTROL Select rule]** to select an existing targeting rule created from the **[!UICONTROL Rules]** menu. [Learn more](../experience-decisioning/rules.md)

    ![Create rule menu with Select rule option for a new targeting rule](../campaigns/assets/msg-optimization-select-rule.png){width=70%}

    In this case, the formula that makes up the rule is simply copied into the journey or campaign. Any subsequent changes to that rule from the **[!UICONTROL Rules]** menu will not affect the journey or campaign's copy.

    >[!AVAILABILITY]
    >
    >[Creating targeting rules](../experience-decisioning/rules.md#create) from the dedicated [!DNL Journey Optimizer] menu is currently available to organizations that have purchased the Decisioning add-on offering, and they are available on demand for the other organizations (Limited Availability).
    >
    >This capacity will be progressively rolled out to all customers. In the meantime, contact your Adobe representative to gain access.

1. After you have added a rule, you can still modify it. Choose **[!UICONTROL Edit inline]** to update it on the go using the rule builder, or **[!UICONTROL Select rule]** to pick up another existing rule.

    ![Modify rule menu in the Targeting rule settings screen](../campaigns/assets/msg-optimization-modify-rule.png){width=100%}

    >[!NOTE]
    >
    >Editing a rule inline does not affect the existing rule it originates from.

1. Select the **[!UICONTROL Enable fallback content]** option as needed. Fallback content allows your audience to receive default content when no targeting rules are qualified.

    >[!NOTE]
    >
    >If you do not select this option, any audience that doesn't qualify for a targeting rule defined above will not receive content.

1. Save your targeting rule settings.

1. Back in the **[!UICONTROL Actions]** tab, select **[!UICONTROL Edit content]**.

1. Design appropriate content for each group defined by your targeting rule settings.

    ![Content tab with one content group for each targeting rule](../campaigns/assets/msg-optimization-targeting-design.png){width=85%}

    In this example, design a specific content for US residents, a different content for French residents and another content for India residents.

1. [Activate](../campaigns/review-activate-campaign.md) your journey or campaign.

Once the journey/campaign is live, content tailored for each target is sent so that US residents get a specific message, France residents a different message, and so on.

<!--
Default content:

* If no targeting rules match, default content can be delivered.

* If default content is not enabled, passthrough behavior ensures lower-priority campaigns are evaluated.
-->

{{$include /help/_includes/do-not-localize/content-management/ai-augmented-optimization-targeting.md}}
