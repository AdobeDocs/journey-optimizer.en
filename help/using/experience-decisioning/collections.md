---
title: Collections
description: Learn how to work with collections
feature: Decisioning
topic: Integrations
role: User
level: Intermediate
exl-id: 099d1439-34f7-47fe-9181-0e9ce2032a01
version: Journey Orchestration
TQID: 'https://experienceleague.adobe.com/prHnL1lwDR5YZrYfB94Gp0-VH9pOf4kK2NJiUu1mLIU'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: a4cb03e1-327e-499d-9de8-e0c0db8a63a2
    internal-label: Decision capabilities
  - id: a984631b-2bae-4860-9b15-69c41a799dcb
    internal-label: APIs and SDKs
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
---
# Collections {#collections}

>[!BEGINSHADEBOX]

**On this page:** Create collections that group your decision items with attribute-based rules so you can organize your offers and reuse them later in your selection strategies.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_exd_item_collections"
>title="Create collections"
>abstract="Collections allow you to categorize and group your decision items according to your preferences. These categories are created by crafting rules that leverage the attributes of decision items."

>[!CONTEXTUALHELP]
>id="ajo_exd_item_collection_rules"
>title="Define rules for your collection"
>abstract="Add one or multiple rules to determine the items to be included in the collection. Choose an item attribute to use as criterion. Select the desired operator and input the value to filter on. Add as many rules as necessary."

>[!CONTEXTUALHELP]
>id="ajo_exd_strategy_collection"
>title="Choose a collection"
>abstract="Select the collection that contains the offers to consider. This step is mandatory when creating a selection strategy. Collections allow you to categorize and group your decision items according to your preferences. For instance, you can create a collection that includes all decision items with the **Yoga** value in the **Category** custom attribute."

Collections allow you to categorize and group your decision items according to your preferences. These categories are created by crafting rules that leverage the attributes of decision items.

For instance, let's say you have added a "Category" custom attribute to your decision items' catalog schema. This allows you to create a collection that includes all decision items with the "Yoga" value in the "Category" attribute.

The list of collections is accessible from the **[!UICONTROL Catalogs]** menu.   

To create a collection, follow these steps:

1. Navigate to **[!UICONTROL Catalogs]** > **[!UICONTROL Collections]** and click **[!UICONTROL Create collection]**.
1. Provide a name and a description for the collection.
1. Add one or multiple rules to determine the items to be included in the collection. To do this:

    1. Choose an item attribute to use as criterion. The attributes list includes all standard and custom attributes defined in the catalog schema. [Learn more about the items' catalog](catalogs.md)
    1. Select the desired operator and input the value to filter on.fy each offer name explicitly, or create and assign an "luma-summer" tag to each offer.

        >[!NOTE]
        >
        >The **CONTAINS** operator does not support partial or wildcard matches. It works like an **IN** operator, meaning you must provide an array of exact values for the attribute.  
        >
        >For example, let's say you have multiple summer offers you want to include in a collection: *"luma-summer-yoga"*, *"luma-summer-fitness"*, and *"luma-summer-running"*. To include these items, you need to define a rule such as "Offer name" CONTAINS "luma-summer-yoga", "luma-summer-fitness", "luma-summer-running". This rule returns only those offers that exactly match one of the names in the list.  
        >
        >If you need partial matching (e.g., all offers containing *"luma-summer"*), this is currently not supported. You need to specify each offer name explicitly, or assign a *"luma-summer"* tag to each offer and use that tag in your rule.

    1. Repeat these steps to add as many rules as necessary. When multiple rules are added, you can choose between the **And** and **Or** operators to combine them. To do this, click the operator badge to switch between the two choices.
    1. Click the **[!UICONTROL Preview collection]** button to display the items that meet the rules that you have defined.

    ![Create collection form with Details fields for name, description and catalog, and a Collection rules section with two rules joined by an Or badge and an Add rule button.](assets/collection-create.png)

1. Once the collection rules have been defined, click **[!UICONTROL Create]**. The collection now displays in the list.

>[!NOTE]
>
>Each item collection can contain up to 500 offer items. [Learn more about Decisioning guardrails & limitations](decisioning-guardrails.md#item-collections)

{{$include /help/_includes/do-not-localize/experience-decisioning/ai-augmented-collections.md}}
