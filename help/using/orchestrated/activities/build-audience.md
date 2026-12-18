---
solution: Journey Optimizer
product: journey optimizer
title: Use the Build audience activity
description: Learn how to use the Build audience activity in an Orchestrated campaign
exl-id: 3959b5fa-0c47-42a5-828f-4d7ca9b7e72d
version: Campaign Orchestration
TQID: https://experienceleague.adobe.com/9hEr5kAHco1iq8arv-FddaG3vm54CS-cPFUA63soeAg
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: b3538224-471e-4c63-a444-9b19d89ae29c
    internal-label: Activities
  - id: b423a773-0a58-4a77-b65d-3dd4ae6ef841
    internal-label: Campaign Orchestration
subfeature_v2:
  - id: b5e335a9-0e5f-4dda-8845-c4ac5dca2be4
    internal-label: Orchestration activities
---
# Build audience {#build-audience}

>[!BEGINSHADEBOX]

**On this page:** Learn how to use the Build audience targeting activity to define the audience that enters an Orchestrated campaign, using an existing audience or the rule builder, and how to add enrichment data or use the activity after another activity (Limited Availability).

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_orchestration_build_audience"
>title="Build audience activity"
>abstract="The **Build audience** activity allows you to define the audience that will enter the Orchestrated campaign. When sending messages in the context of an Orchestrated campaign, the message audience is not defined in the channel activity, but in a **Build audience** activity."

As a marketer, you can create complex audience segments through an intuitive interface, allowing you to target users based on a wide range of criteria and behaviors to tailor your campaigns more effectively.

To do this, use the **[!UICONTROL Build audience]** targeting activity. This activity defines the audience that enters the Orchestrated campaign. When sending messages as part of an Orchestrated campaign, the audience is defined in the **[!UICONTROL Build audience]** activity, not within the Orchestrated campaign.

## Configure the Build audience activity {#build-audience-configuration}

>[!CONTEXTUALHELP]
>id="ajo_orchestration_build_audience_audienceselector"
>title="Audience"
>abstract="Select your audience, the same way you use an audience when designing a new delivery."

Follow these steps to configure the **[!UICONTROL Build audience]** activity:

1. Add a **[!UICONTROL Build audience]** activity.

    ![Build audience activity properties with the Audience section](../assets/build-audience.png)

1. Define a **[!UICONTROL Label]**.

1. Configure your audience by following the steps detailed in the tabs below.

1. Choose the **[!UICONTROL Targeting dimension]**. The targeting dimension lets you define the population targeted by the operation: recipients, contract beneficiaries, operator, subscribers, etc. By default, the target is selected from the recipients.

1. Click **[!UICONTROL Continue]**.

1. Use the rule builder to define your query. [Learn more about the Rule builder in this section](../orchestrated-rule-builder.md) 

1. To add data to the audience, click **[!UICONTROL Add enrichment data]** (Limited Availability). [Learn how to add enrichment data to the audience](#extended-data-enrichment)

1. Specify whether an outbound transition should be generated when the audience is empty.

You can also add a **[!UICONTROL Build audience]** activity after another activity, to filter the population of its inbound transition (Limited Availability). [Learn how to use a Build audience activity after another activity](#extended-data-enrichment)

## Examples{#build-audience-examples}

Here is an example of an Orchestrated campaign with two **[!UICONTROL Build audience]** activities. The first targets profiles that have items in their cart, followed by an email delivery. The second targets profiles with a wishlist, followed by an SMS delivery.

![Orchestrated campaign with two Build audience activities, followed by Email and SMS](../assets/build-audience-2.png)

In the example below, the **[!UICONTROL Build audience]** activity uses the rule builder to filter profiles by their subscription plan. A condition is set on the `plan` attribute to include only profiles where `plan = "basic"`, narrowing the audience to basic-tier subscribers before passing them to the next activity.

![Custom condition panel for the Plan Name attribute with the Basic value to select](../assets/build-audience-plan.png){width="50%"}

## Extended data enrichment {#extended-data-enrichment}

>[!IMPORTANT]
>
>This capability is only available for a set of organizations (Limited Availability). To gain access, contact your Adobe representative.

In the **[!UICONTROL Build audience]** activity, you can add enrichment data to the audience, the same way as in an [Enrichment activity](enrichment.md). You can do this at the start of the campaign flow, or in a **[!UICONTROL Build audience]** activity placed after another targeting activity, except **[!UICONTROL Save audience]**. In this case, the activity filters the inbound population, and its **[!UICONTROL Targeting dimension]** shows the label of the previous activity and can't be changed. Combined with the **[!UICONTROL Group]** option, enrichment data lets you aggregate data at a level other than the targeting dimension, for example one row per email address, per household, or per product category.

1. Once your query is defined, click **[!UICONTROL Add enrichment data]** and select the attribute to add. To aggregate values, for example to get the highest price, build an expression with an aggregate function such as `Max`. [Learn how to edit expressions](../edit-expressions.md)

    ![Enrichment data section of the Build audience activity, with an attribute that has the Group option selected](../assets/build-audience-enrichment-data.png)

1. To group the results by an attribute, select the **[!UICONTROL Group]** option in the attribute properties, under **[!UICONTROL Alias]**. Aggregate functions are then calculated for each value of this attribute. When you use an aggregate function, select **[!UICONTROL Group]** for each other attribute, or remove it.

    >[!NOTE]
    >
    >When you group data with an aggregate function, click **[!UICONTROL Advanced parameters]** and make sure **[!UICONTROL Disable automatic adding of the primary keys of the targeting dimension]** is selected. Otherwise, the query returns an error.

Grouped results no longer match the targeting dimension: the outbound transition contains one row per group, stored in a temporary schema. To use these results in activities that need a targeting dimension, first add a [Reconciliation](reconciliation.md) activity.

+++Extended data enrichment example

In this example, you target the products whose highest purchase price exceeds 100:

1. A first **[!UICONTROL Build audience]** activity targets the **Purchases** table. Its enrichment data contains the **Price** attribute with the `Max` aggregate function, and the **Product** attribute with the **[!UICONTROL Group]** option selected. In **[!UICONTROL Advanced parameters]**, **[!UICONTROL Disable automatic adding of the primary keys of the targeting dimension]** is selected. The outbound transition contains one row per product, with its highest price.

    ![First Build audience on Purchases with maximum price and grouped Product enrichment data](../assets/build-audience-enrichment-example.png)

1. A **[!UICONTROL Reconciliation]** activity links the **Product** value of each row to the products table, so that the population has a targeting dimension again.

    ![Reconciliation activity with Products as the new targeting dimension and a rule that joins Product to Code](../assets/build-audience-reconciliation-example.png)

1. A second **[!UICONTROL Build audience]** activity, added after the **[!UICONTROL Reconciliation]** activity, keeps the rows where the price is greater than 100.

    ![Second Build audience after Reconciliation, with maximum price greater than 100](../assets/build-audience-inbound-example.png)

+++

{{$include /help/_includes/do-not-localize/orchestrated/ai-augmented-activities-build-audience.md}}
