---
solution: Journey Optimizer, Experience Platform
product: Journey Optimizer
title: Use personalized offers in an email
description: Discover an end-to-end example showing all the steps needed to configure offers and use them in a email.
badge: label="Legacy" type="Informative"
feature: Decision Management, Email
topic: Integrations
role: User
level: Intermediate
exl-id: 851d988a-2582-4c30-80f3-b881d90771be
version: Journey Orchestration
TQID: 'https://experienceleague.adobe.com/m5tujeeveBXer8JDWUhe3-QmJhQMV9czOWC-8StyaT0'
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
  - id: fe338112-e2ce-4876-8989-fc4d497613f1
    internal-label: Email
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
# Use case: Configure personalized offers to use them in an email {#configure-add-personalized-offers-email}

>[!IMPORTANT]
>
>This page covers an end-to-end use case for the legacy **Decision Management** capability. If you are using the new **Decisioning** capability, refer to [Decisioning use case](../experience-decisioning/experience-decisioning-uc.md).
>
>Not sure which capability you are using? [Learn about Decisioning](../experience-decisioning/gs-experience-decisioning.md).

This section presents an end-to-end example to show how to configure offers and use them in an email, based on a decision you previously created.

## Main steps {#main-steps}

The key steps to configure offers, include them in a decision and leverage this decision in an email are listed below:

1. Before creating offers, [define your components](#define-components)
    
    * Create placements
    * Create decision rules
    * Create collection qualifiers (previously known as "tags")
    * Create rankings (optional)

1. [Configure the offers](#configure-offers)

    * Create offers
    * For each offer:
        
        * Create representations, and select a placement and an asset for each representation
        * Add a rule for each offer
        * Define a priority for each offer

1. [Create a fallback offer](#create-fallback)

1. [Create a collection](#create-collection) to include the personalized offers you created

1. [Configure the decision](#configure-decision)

    * Create a decision
    * Select the placements you created
    * For each placement, select the collection
    * For each placement, select a ranking (optional)
    * Select the fallback

1. [Insert the decision in an email](#insert-decision-in-email)

    * Select a placement matching the offers you want to display
    * Select the decision from the items compatible with the selected placement 
    * Preview your offers

The overall Decision Management process to use offers in an email can be described as follows:

![Diagram of the six-step Decision management process: define components, create offers, create a fallback offer, create a collection, configure the decision, then insert offers in an email and deliver them.](assets/offers-e2e-process.png)

## Define the components {#define-components}

Before starting to create offers, you must define several components that you will use in your offers.

You will find them under the **[!UICONTROL Decision Management]** > **[!UICONTROL Components menu]**.

1. Start by creating **placements** for your offers.

    You will use these placements to define where the resulting offer will appear when defining your offer decision.

    In this example, create three placements with the following channel and content types:

    * *Web - Image*
    * *Email - Image*
    * *Non-digital - Text*

    ![Components screen on the Placements tab, with the Non digital - Text, Web - Image and Email - Image placements highlighted in a red box.](assets/offers-e2e-placements.png)

    The detailed steps to create placements are described in [this section](../../using/offers/offer-library/creating-placements.md).

1. Create **decision rules**.

    Decision rules will provide the best offer to a profile in Adobe Experience Platform.
    
    Configure two simple rules by using the **[!UICONTROL XDM Individual Profile > Person > Gender]** attribute:

    * *Female Customers*
    * *Male Customers*

    ![Components screen on the Rules tab, with the All - Female Customers and All - Male Customers rules highlighted in a red box.](assets/offers-e2e-rules.png)

    The detailed steps to create rules are described in [this section](../../using/offers/offer-library/creating-decision-rules.md).

1. You can also create a **collection qualifier**.

    You will then be able to associate it to your offers and use this collection qualifier to group your offers together into a collection.

    In this example, create the *Yoga* collection qualifier.

    ![Components screen on the Collection qualifier tab, with the Yoga collection qualifier highlighted in a red box.](assets/offers-e2e-tag.png)

    The detailed steps to create collection qualifiers are described in [this section](../../using/offers/offer-library/creating-tags.md).

1. If you want to define rules that will determine which offer should be presented first for a given placement (rather than taking into account the offers' priority scores), you can create a **ranking formula**.

    The detailed steps to create ranking formulas are described in [this section](../../using/offers/ranking/create-ranking-formulas.md#create-ranking-formula).

    >[!NOTE]
    >
    >In this example, we will only use the priority scores. Learn more about [eligibility rules and constraints](../../using/offers/offer-library/add-constraints.md#eligibility).

## Configure offers {#configure-offers}

You can now create and configure your offers. In this example, you will create four offers that you want to display according to each specific profile.

1. Create an offer. Learn more in [this section](../../using/offers/offer-library/creating-personalized-offers.md#create-offer).

1. In this offer, create three representations. Each representation must be a combination of a placement that you created earlier and an asset:

    * One corresponding to the *Web - Image* placement
    * One corresponding to the *Email - Image* placement
    * One corresponding to the *Non-digital - Text* placement

    >[!NOTE]
    >
    >An offer can be displayed at different places in a message to create more opportunities to use the offer in different placement contexts.

    Learn more about representations in [this section](../../using/offers/offer-library/add-representations.md#representations).

1. Select an appropriate image for the first two placements. Enter custom text for the *Non-digital - Text* placement.

    ![Add representations step of the offer creation, showing a Web - Image representation with an image asset and a Non digital - Text representation with custom text.](assets/offers-e2e-representations.png)

1. In the **[!UICONTROL Offer eligibility]** section, select **[!UICONTROL By defined decision rule]** and drag and drop the rule of your choice.

    ![Add constraints step of the offer creation, with Offer eligibility set to By defined decision rule, the All - Female Customers rule added, and the Priority and Capping fields below.](assets/offers-e2e-eligibility.png)

1. Fill out the **[!UICONTROL Priority]**. In this example, add *25*.

1. Review your offer, then click **[!UICONTROL Save and approve]**.

    ![Review step of the offer creation, showing the offer type, dates, Yoga tag and first representation, with the Finish button at the top right.](assets/offers-e2e-review.png)

1. In this example, create three more offers with the same representations, but different assets. Assign them with different rules and priorities, such as:

    * First offer - Decision rule: *Female Customers*, Priority: *25*
    * Second offer - Decision rule: *Female Customers*, Priority: *15*
    * Third offer - Decision rule: *Male Customers*, Priority: *25*
    * Fourth offer - Decision rule: *Male Customers*, Priority: *15*

    ![Offers list with the four personalized offers highlighted in a red box, showing priorities 25 and 15, and the details panel of the selected offer on the right.](assets/offers-e2e-offers-created.png)

The detailed steps to create and configure offers are described in [this section](../../using/offers/offer-library/creating-personalized-offers.md).

## Create a fallback offer {#create-fallback}

1. Create a fallback offer.

1. Define the same representations as for the offers, with appropriate assets (they should be different from the ones used in your offers).

    Each representation must be a combination of a placement that you created earlier and an asset:

    * One corresponding to the *Web - Image* placement
    * One corresponding to the *Email - Image* placement
    * One corresponding to the *Non-digital - Text* placement

    ![Add representations step of the fallback offer creation, showing Representation 1 on the Web - Image placement and Representation 2 on the Email - Image placement, each with an image asset.](assets/offers-e2e-fallback-representations.png)

1. Review your fallback offer, then click **[!UICONTROL Save and approve]**.

![Offers list with the Luma Fallback Offer selected and Approved, and its details panel showing the Fallback type, the Web, Email and Non-digital channel types and three placements.](assets/offers-e2e-fallback.png)

Your fallback offer is now ready to be used in a decision.

The detailed steps to create and configure a fallback offer are described in [this section](../../using/offers/offer-library/creating-fallback-offers.md).

## Create a collection {#create-collection}

When configuring the decision, you will need to add your personalized offers as part of a collection.

1. To speed up the decision process, create a dynamic collection.

1. Use the *Yoga* collection qualifier to select the four personalized offers you created earlier.

    ![Dynamic collection preview filtered by the Yoga collection qualifier, listing the four approved offers that match, with the Save button at the top right.](assets/offers-e2e-collection-using-tag.png)

The detailed steps to create a collection are described in [this section](../../using/offers/offer-library/creating-collections.md).

## Configure the decision {#configure-decision}

Now you must create a decision that will combine placements with the personalized offers and the fallback offer you just created.

This combination will be used by the decisioning engine to find the best offer for a specific profile: in this example, it will be based on the priority and decision rule you assigned to each offer. 

To create and configure an offer decision, follow the main steps below:

1. Create a decision. Learn more in [this section](../../using/offers/offer-activities/create-offer-activities.md#create-activity).

1. Select the *Web - Image*, *Email - Image* and *Non-digital - Text* placements.

    ![Add decision scopes step of the decision creation, with scopes for the Web - Image, Email - Image and Non digital - Text placements, each with an Add collection button.](assets/offers-e2e-decision-placements.png)

1. For each placement, add the collection you created.

    ![Add collection dialog listing five offer collections, with a dynamic collection selected, a preview of its four matching offers, and the Add button at the top right.](assets/offers-e2e-decision-collection.png)

1. If you defined a ranking when [building your components](#define-components), you can assign it to a placement in the decision. If multiple offers are eligible to be presented in this placement, the decision will use this formula to calculate which offer to deliver first.

    The detailed steps to assign a ranking formula to a placement are described in [this section](../../using/offers/offer-activities/configure-offer-selection.md#assign-ranking-formula).

1. Select the fallback offer that you created. It will be displayed as an available fallback offer for the three selected placements.

    ![Add fallback offer step of the decision creation, with one fallback offer selected for the Web - Image, Email - Image and Non digital - Text placements and a preview on the right.](assets/offers-e2e-decision-fallback.png)

1. Review your decision, then click **[!UICONTROL Save and approve]**.

    ![Summary step of the decision, showing its dates and decision scopes by placement with the selected collection, ranking by Offer priority, and the Finish button at the top right.](assets/offers-e2e-review-decision.png)

Your decision is now ready to be used to deliver optimized and personalized offers.

The detailed steps to create and configure a decision are described in [this section](../../using/offers/offer-activities/create-offer-activities.md).

## Insert the decision in an email {#insert-decision-in-email}

Now that your decision is live, you can insert it into an email message. To do so, follow the steps detailed on [this page](../../using/email/add-offers-email.md).

![Email Designer with an offer decision component selected in the email and the Offer decision tab on the right showing the placement, collection and a list of offer previews.](assets/offers-e2e-offers-displayed.png)

{{$include /help/_includes/do-not-localize/offers/ai-augmented-offers-e2e.md}}
