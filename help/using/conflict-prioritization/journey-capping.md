---
title: Journey capping & arbitration
description: Learn how to create capping rules for your journeys and how to arbitrate journey entry
role: User
level: Beginner
exl-id: 4c0ee178-81fb-41ae-b7f5-22da995e6fc6
TQID: https://experienceleague.adobe.com/8QpErWykIh4UPZIZpe43QS2RDkjgWdvrOMK52At3tWM
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: fd59660e-de8a-4bfb-85dc-7fa546030c49
    internal-label: Conflict & prioritization
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
topic_v2:
  - id: aa2f3246-cb95-4b30-8899-fdf7d73550cc
    internal-label: Reporting
  - id: e1e0219c-f879-479f-8427-888ed2a6e9c2
    internal-label: Insights
subfeature_v2:
  - id: f3fe4813-f254-4f8f-99cc-24bd67f119e1
    internal-label: Rules set configuration
---
# Journey capping & arbitration {#journey-capping}

>[!BEGINSHADEBOX]

**On this page:** Limit how many journeys a profile can enter or be enrolled in at once so you can prevent communication overload and prioritize the most important journeys.

>[!ENDSHADEBOX]

Journey capping helps you limit the number of journeys a profile can be enrolled in, preventing communication overload. In Journey Optimizer, you can set two types of capping rules:

* **Entry capping** limits the number of journey entries over a given period for a profile.
* **Concurrency capping** limits how many journeys a profile can be enrolled in simultaneously.

Both types of journey capping leverage priority scores to arbitrate entries.

➡️ [Discover this feature in video](#video)

## Create a journey capping rule {#create-rule}

>[!CONTEXTUALHELP]
>id="ajo_rule_set_concurrency_prioritization"
>title="Prioritization look ahead"
>abstract=" If a higher priority journey is scheduled within the time period specified here, then the customer will be suppressed from entering this journey. For situations where you want journeys to be entered into on a first come, first serve basis we suggest choosing the Daily look ahead period and ensuring that the priority score of any other journeys on that day is less than the priority score for the journey. Providing a priority score of 100 to a journey also would ensure that it is entered into."

>[!CONTEXTUALHELP]
>id="ajo_rule_set_rule_type"
>title="Rule type"
>abstract="Specify the type of capping for the rule. **[!UICONTROL Journey Entry Cap]** limits the number of entries into the journey over a given period for a profile, while **[!UICONTROL Journey Concurrency Cap]** limits how many journeys a profile can be enrolled in simultaneously."

To create a journey capping rule, follow these steps:

1. Navigate to the **[!UICONTROL Business rules]** menu to access the rule sets inventory.

1. Select the rule set where you want to add the capping rule, or create a new rule set:

    * To use an existing rule set, select it from the list. Journey capping rules can only be added to rule sets with the "journey" domain. You can check this information in the rule sets lists, in the **[!UICONTROL Domain]** column.

        ![Rule Sets list with the Domain column](assets/journey-capping-list.png)

    * To create the capping rule inside a new rule set, click **[!UICONTROL Create rule set]**, specify a unique name for the rule set and select "Journey" from the **[!UICONTROL Rule Set Domain]** drop-down, then click **[!UICONTROL Save]**.

        ![Create rule set dialog with Journey as the Rule Set Domain](assets/journey-capping-rule-set.png)

1. In the rule set screen, click the **[!UICONTROL Add Rule]** button then provide a unique name for the rule.

1. In the **[!UICONTROL Rule Type]** drop-down list, specify the type of capping for the rule.

    * **[!UICONTROL Journey Entry Cap]**: Limits the number of entries into the journey over a given period for a profile.
    * **[!UICONTROL Journey Concurrency Cap]**: Limits how many journeys a profile can be enrolled in simultaneously.

    ![Add Rule dialog with the Rule Type set to Journey Concurrency Cap](assets/journey-capping-concurrency.png)

1. Expand the sections below to learn how to configure each type of capping:

    +++Configure a journey entry capping rule

    1. In the **[!UICONTROL Capping]** field, set the maximum number of journeys a profile can enter.
    1. In the **[!UICONTROL Duration]** field, define the time period to consider. Please note, that the duration is based on the UTC time zone. For example, the Daily cap will reset at midnight UTC.
        
    In this example, we want to restrict profiles from entering more than "5" journeys in a month.

    ![Add Rule dialog for a Journey Entry Cap of 5 journeys per month](assets/journey-capping-entry-example.png)

    >[!NOTE]
    >
    >The system will take into consideration the priority of upcoming scheduled journeys that have this same rule applied to it.
    >
    >In this example, if the marketer has already entered 4 journeys and there is another upcoming scheduled journey this month with a higher priority, then the customers will be suppressed from entering into the lower priority journey.

    +++

    +++Configure a journey concurrency capping rule 

    1. In the **[!UICONTROL Capping]** field, set the maximum number of journeys a profile can be enrolled in simultaneously.

    1. Use the **[!UICONTROL Prioritization look ahead]** field to arbitrate journey entries based on priority scores over a chosen period (e.g., 1 day, 7 days, 30 days).

        This option scans the upcoming scheduled Read-Audience journeys for the remainder of the week to determine if the profile should be suppressed from entering the journey due to a higher-priority journey coming up. It helps prioritize entry into higher-value journeys if a profile is eligible to multiple journeys.

    In this example, we want to restrict profiles from entering the journey if they are already enrolled into another journey containing the same rule set. If another journey within the next 7 days has a higher priority score, the profile will not enter this journey.

    ![Add Rule dialog for a Journey Concurrency Cap with a 7 Days look ahead](assets/journey-capping-concurrency-example.png){width="50%" zommable="yes"}

    +++

1. Repeat the steps above to add as many rules as needed to the rule set.

1. When the capping rule is ready to be applied to journeys, activate the rule and the rule set where it has been added. [Learn how to activate rule sets](../conflict-prioritization/rule-sets.md#Create)

## Apply capping rules to journeys {#apply-capping}

>[!CONTEXTUALHELP]
>id="ajo_journey_capping_rule"
>title="Apply rule set to journeys"
>abstract="Apply a Rule Set to exclude this journey to part of your audience based on frequency capping rules."

To apply a capping rule to a journey, access the journey and open its properties. In the **[!UICONTROL Capping rules]** drop-down, select the relevant rule set. Once the journey is activated, the capping rules defined in the rule set will take effect. 

![Capping rules drop-down in the Conflict management section of journey properties](assets/journey-capping-apply.png)

>[!NOTE]
>
>* A rule set can be applied to a maximum of 10 live journeys. This limit is enforced when you publish a journey.
>* If a journey is activated immediately, it can take up to 10 minutes for the system to begin suppressing customers. As a result, a message displays if you try to publish a journey with a start time that is less than 10 minutes.

## Monitor rule set exclusions {#monitor}

Once a journey is live, you can check in the journey report if the rule set has led to any exclusion from the journey, in the **[!UICONTROL Journey Exclusions]** table. The Journey Exclusions table includes detailed breakdowns of exclusions by rule set and rule name, providing insights into why profiles were discarded. [Learn how to work with journey reports](../reports/journey-global-report-cja.md)

![Journey Exclusions table in the Journey Overview report](assets/journey-report.png)

In addition, you can use the [Adobe Experience Platform Query Service](https://experienceleague.adobe.com/docs/experience-platform/query/api/getting-started.html){target="_blank"} to build queries to identify which rule caused a profile to not enter into a given journey. Query examples, including the discard sub-reason (`CAP_REACHED` or `LOWER_PRIORITY`), are available in [this section](../reports/query-examples.md#business-rules-queries).

## How-to video {#video}

>[!VIDEO](https://video.tv.adobe.com/v/3435530?quality=12)

{{$include /help/_includes/do-not-localize/conflict-prioritization/ai-augmented-journey-capping.md}}
