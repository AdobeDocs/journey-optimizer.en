---
solution: Journey Optimizer, Experience Platform
product: Journey Optimizer
title: Create decision rules
description: Learn how to create decision rules to define to whom offers can be displayed
badge: label="Legacy" type="Informative"
feature: Decision Management
topic: Integrations
role: User
level: Intermediate
exl-id: 401ce05b-412b-4fa0-a516-bf75727f6387
version: Journey Orchestration
TQID: 'https://experienceleague.adobe.com/TMWU9R07fDaJpqQHKLt2yOFAdu8dlJhtqXIgv7e8oaU'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
  - id: edbd1a0e-46c8-49da-8c10-dba9ec80bba9
    internal-label: Experience Platform
feature_v2:
  - id: ad78185d-8f79-40ad-9bad-cbde74af74ee
    internal-label: Guardrails and limitations
  - id: a4cb03e1-327e-499d-9de8-e0c0db8a63a2
    internal-label: Decision capabilities
  - id: a984631b-2bae-4860-9b15-69c41a799dcb
    internal-label: APIs and SDKs
subfeature_v2:
  - id: a7a194a0-75e2-4913-8a83-14714fbf68e6
    internal-label: Decisioning API
  - id: eb547372-2a95-4d13-b0fd-f720c9895880
    internal-label: Edge Decisioning
  - id: b4e198c6-7f7a-437c-9abd-3255b73e0994
    internal-label: Decision management limitations
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
---
# Create decision rules {#create-decision-rules}

>[!IMPORTANT]
>
>This page covers decision rules for the legacy **Decision Management** capability. If you are using the new **Decisioning** capability, refer to [Build rules](../../experience-decisioning/rules.md).
>
>Not sure which capability you are using? [Learn about Decisioning](../../experience-decisioning/gs-experience-decisioning.md).

## About decision rules {#about}

You can create offer decision rules based on data available in Adobe Experience Platform. Decision rules determine to whom an offer can be shown.

For example, you can specify that you only want a 'Women's Winter Clothing Offer' to be shown when (Gender = 'Female') and (Region = 'Northeast').

➡️ [Discover this feature in video](#video)

Here is a list of limitations to be aware of when working with decision rules:

* Edge decisioning uses the edge profile which does not store events, so any rule used in an edge decision will be invalid.
* Batch decisioning uses profile snapshot data, which does not include experience events. As a result, eligibility conditions that depend on experience events (xEvents) may not be met during batch processing, so offers that depend on those conditions may not qualify. Use profile attributes or audiences for batch decisioning. [Learn more about batch decisioning](../batch-delivery.md)
* When creating a decision rule, looking back into a previous period of time is not supported. For instance, if you specify an experience event that occurred within the last month as a component of the rule. Any attempt to include a lookback period during rule creation will trigger an error when saving it.
<!--* Decision requests that use the hub profile will look at the last 100 experience events on the profile to evaluate rules that reference historical experience events.-->

## Create a decision rule {#create}

The list of created decision rules is accessible in the **[!UICONTROL Components]** menu.

![Components page with the Rules tab selected, listing existing decision rules with their last modified date and description, and a Create rule button at the top right.](../assets/decision_rules_list.png)

To create a decision rule, follow these steps:

1. Go to the **[!UICONTROL Rules]** tab, then click **[!UICONTROL Create rule]**.

    ![Components page on the Rules tab, listing rules by name, last modified date and description, with the Create rule button highlighted in a red box at the top right.](../assets/offers_decision_rule_creation.png)

1. Name your rule and provide a description, then configure the rule according to your needs.
    
    To do this, the Adobe Experience Platform **Segment Builder** is available to help you build the rule's conditions. [Learn how to build segment definitions](../../audience/creating-a-segment-definition.md)
    
    <!--In this example, the rule will target customers that have the "Gold" loyalty level.-->

    ![Create offer rule screen with the Country attribute set to equals and a drop-down of country values open, plus the Audience properties pane and Name field on the right.](../assets/offers_decision_rule_creation_segment.png)

    >[!NOTE]
    >
    >The Segment Builder provided to create decision rules presents some specificities compared to the one used with the **[!UICONTROL Segmentation]** service. However, the global process described in the [Segment Builder](../../audience/creating-a-segment-definition.md) documentation is still valid to build offer decision rules. Learn more in the [Adobe Experience Platform Segmentation Service documentation](https://experienceleague.adobe.com/docs/experience-platform/segmentation/ui/segment-builder.html).

1. As you are adding and configuring new fields in the workspace, the **[!UICONTROL Audience properties]** pane displays information on the estimated profiles belonging to the audience. Click **[!UICONTROL Refresh estimate]** to update data.

    ![Create offer rule screen with the Audience properties pane highlighted, showing estimated qualified profiles out of total profiles, with the Refresh estimate and View profiles options.](../assets/offers_decision_rule_creation_estimate.png)

    >[!NOTE]
    >
    >Profile estimates are unavailable when rule parameters include data not in the profile such as context data. For example, an eligibility rule that requires the current weather to be ≥80 degrees.
    
1. Click **[!UICONTROL Save]** to confirm.

1. Once the rule is created, it displays in the **[!UICONTROL Rules]** list. You can select it to display its properties, and edit or delete it.

    ![Rules list with one rule selected and its details pane highlighted on the right, showing the rule name, ID and attributes, with Edit and Delete options.](../assets/rule_created.png)

>[!CAUTION]
>
>Event-based offers are currently not supported in [!DNL Journey Optimizer]. If you create a decision rule based on an [event](https://experienceleague.adobe.com/docs/experience-platform/segmentation/ui/segment-builder.html#events){target="_blank"}, you will not be able to leverage it in an offer.

## Tutorial video {#video}

>[!VIDEO](https://video.tv.adobe.com/v/329373?quality=12)

{{$include /help/_includes/do-not-localize/offers/ai-augmented-offer-library-creating-decision-rules.md}}
