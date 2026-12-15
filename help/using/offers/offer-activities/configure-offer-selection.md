---
solution: Journey Optimizer, Experience Platform
product: Journey Optimizer
title: Configure offers selection in decisions
description: Learn how to manage offers selection into decisions
badge: label="Legacy" type="Informative"
feature: Decision Management
topic: Integrations
role: User
level: Intermediate
exl-id: 8c7135d7-bf5a-4671-afdf-afec60907a56
version: Journey Orchestration
TQID: 'https://experienceleague.adobe.com/cuderynmp3lamdVZiG5A5Lo9ZSBym46mw0hhiVp88uU'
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
# Configure offers selection in decisions {#offers-selection-in-decisions}

>[!IMPORTANT]
>
>This page covers offer selection in decisions for the legacy **Decision Management** capability. If you are using the new **Decisioning** capability, refer to [Create selection strategies](../../experience-decisioning/selection-strategies.md).
>
>Not sure which capability you are using? [Learn about Decisioning](../../experience-decisioning/gs-experience-decisioning.md).

If several offers are eligible for a given placement, you can choose the method that will select the best offer for each profile when configuring a decision. You can rank offers by:

* Offer priority
* Ranking formula
* [AI ranking](#use-ranking-strategy)

![Edit offer decision screen with the Ranking method drop-down open and highlighted, listing Offer priority (checked), Ranking formula and AI ranking.](../assets/offer-rank-by.png)

## Offer priority {#offer-priority}

By default, when several offers are eligible for a given placement in a decision, the offers with the highest **priority** will be delivered to the customers first.

![Create new personalized offer screen at the Add constraints step with the Priority field, set to 0, highlighted below the Offer eligibility options.](../assets/offer-priority.png)

Offers' priority scores are assigned when creating an offer. Learn how to create a personalized offer in [this section](../offer-library/creating-personalized-offers.md).

## Ranking formula {#assign-ranking-formula}

In addition to offer priority, Journey Optimizer allows you to create **ranking formulas**. These are formulas that determine which offer should be presented first for a given placement, rather than taking into account the offers' priority scores.

For example, you can boost the priority of all offers where the end date is less than 24 hours from now, or boost offers from the "running" category if the profile's point of interest is "running".

Learn how to create a ranking formula in [this section](../ranking/create-ranking-formulas.md).

Once a formula has been created, you can assign it to a placement in a decision. To do this, follow the steps below:

1. Create a decision or edit an existing one. See [Create decisions](../offer-activities/create-offer-activities.md).

1. Add the placements that will contain your offers. See [Create placements](../offer-library/creating-placements.md).

1. For each placement, add a collection. See [Create collections](../offer-library/creating-collections.md).

1. Select **[!UICONTROL Formula]** as the ranking method, then click **[!UICONTROL Add ranking]**.

    ![Evaluation criteria of a decision scope with the Ranking method set to Formula and the Add ranking button highlighted, the cursor on the button.](../assets/offer-activity-ranking.png)

1. Select the desired formula, then click **[!UICONTROL Select]**.

    ![Select ranking formula dialog listing three formulas with one selected and a details panel on the right showing its name, ranking ID, description and formula, plus Cancel and Select buttons.](../assets/ranking-selection.png)

The ranking formula is now associated with the placement.

If multiple offers are eligible to be presented in this placement, the decision will use the selected formula to calculate which offer to deliver first.

## AI ranking {#use-ranking-strategy}

<!--If you are an [Adobe Experience Platform](https://experienceleague.adobe.com/docs/experience-platform/landing/home.html){target="_blank"} user leveraging the **Offer Decisioning** application service,-->

You can also use a trained model system that automatically ranks offers to display for a given profile by selecting an AI model. Learn how to create an AI model in [this section](../ranking/create-ranking-strategies.md).

Once an AI model has been created, you can assign it to a placement in a decision. To do this, follow the steps below:

1. Create a decision or edit an existing one. See [Create decisions](../offer-activities/create-offer-activities.md).

1. Add the placements that will contain your offers. See [Create placements](../offer-library/creating-placements.md).

1. For each placement, add a collection. See [Create collections](../offer-library/creating-collections.md).

1. Choose to rank offers by **[!UICONTROL AI ranking]** from the drop-down list, and click **[!UICONTROL Add ranking]**.

    ![Evaluation criteria of a decision scope with the Ranking method set to AI ranking and the Add ranking button highlighted, the cursor on the button.](../assets/ranking-selection-ai-ranking.png)

1. Select the AI model that you created. All the details of the model are displayed.

    ![Select ranking strategy dialog listing two live auto-optimization strategies, one selected with its name, ranking ID, status, model type and goal in the side panel, and a Select button at the top right.](../assets/ranking-selection-ai-ranking-selected.png)

1. Click **[!UICONTROL Select]**. The AI model is now associated with the placement.

If multiple offers are eligible, the trained model system will determine which offer should be presented first for a given placement.

{{$include /help/_includes/do-not-localize/offers/ai-augmented-offer-activities-configure-offer-selection.md}}
