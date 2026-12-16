---
solution: Journey Optimizer, Experience Platform
product: Journey Optimizer
title: Create collections
description: Learn how to organize offers using collections
badge: label="Legacy" type="Informative"
feature: Decision Management, Collections
topic: Integrations
role: User
level: Intermediate
exl-id: 0c8808e3-9148-4a33-9fd5-9218e02c2dfd
version: Journey Orchestration
TQID: 'https://experienceleague.adobe.com/7IXZss-Qpg5D67uPfkFbo3Gmp1n2gdSD24Y4rbL3-Fk'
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
  - id: afaef773-049d-566d-8a3b-49ba521f73e5
    internal-label: Collections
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
# Create collections {#create-collections}

>[!IMPORTANT]
>
>This page covers collections for the legacy **Decision Management** capability. If you are using the new **Decisioning** capability, refer to [Collections](../../experience-decisioning/collections.md).
>
>Not sure which capability you are using? [Learn about Decisioning](../../experience-decisioning/gs-experience-decisioning.md).

>[!CONTEXTUALHELP]
>id="ajo_decisioning_decision_collection"
>title="About offer collections"
>abstract="With offer collections, you can organize your offers by regrouping them into categories of your choice."

>[!CONTEXTUALHELP]
>id="ajo_decisioning_collection_dynamic"
>title="Dynamic collection"
>abstract="Use collection qualifiers to dynamically qualify offers for a collection."

>[!CONTEXTUALHELP]
>id="ajo_decisioning_collection_static"
>title="Static collection"
>abstract="Manually select and group offers together using criteria such as status, collection qualifiers, date and channel."

>[!CONTEXTUALHELP]
>id="ajo_decisioning_collection_static_select"
>title="Static collection preview"
>abstract="Static collections are built by manually selecting individual offers to include in the collection. The collection can only be updated by manually adding more offers to it."

>[!CONTEXTUALHELP]
>id="ajo_decisioning_collection_dynamic_select"
>title="Dynamic collection preview"
>abstract="Dynamic collections collect offers based on collection qualifiers. These collections are updated automatically. For example, if a new offer is created with the **sports** collection qualifier, it will automatically be added to the corresponding collection."

Collections allow you to organize your offers by regrouping them into categories of your choice. You can, for example, create a "sport" collection that will contain sport-related offers only. 

➡️ [Discover this feature in video](#video)

The list of offer collections is accessible in the **[!UICONTROL Offers]** menu.   

![Offers page on the Collections tab, with a left pane listing three collections and the selected collection showing its offers with status, priority, start date, end date and last modified columns, plus Edit and Delete buttons.](../assets/collections_list.png)

You can create two types of collections: 

* **Dynamic collections** are collections of offers based on collection qualifiers (previously known as "tags"). These collections are updated automatically. For example, if a new offer is created with the selected collection qualifier, it will automatically be added to the collection.

* **Static collections** are collections built by manually selecting individual offers to include in the Collection. The collection can only be updated by manually adding more offers to it.

To create a collection, follow these steps:

1. Go to the **[!UICONTROL Collections]** tab, then click **[!UICONTROL Create collection]**.

1. Specify the name and type of collection to create.

    ![New collection dialog with a name entered and the Create dynamic collection option selected, the Create static collection option below it, and an arrow pointing from the Create collection button.](../assets/collection_create.png)

1. To create a dynamic collection, use the left pane to select the collection qualifier of the offers to add to the collection, then click **[!UICONTROL Save]**. All the offers with the selected collection qualifier will be saved in the collection.

    For more on collection qualifiers creation, see [Create collection qualifiers](../offer-library/creating-tags.md).

    ![Dynamic collection preview pane highlighted in orange, with a Collection qualifiers filter with one qualifier selected, and the matching offers listed on the right with Cancel and Save buttons.](../assets/dynamic_collection.png)

1. To create a static collection, use the left pane to filter the list of offers (status, collection qualifier, date, channel, content type), then select the offers to add to the collection.

    ![Static collection editor with the filters pane highlighted in red (Type, Status, Collection qualifiers, Date and Channel), a list of offers with two selected, and the cursor on the Save button.](../assets/static_collection.png)

    >[!NOTE]
    >
    >Static collections are not updated automatically. To add offers to a static collection, you need to edit it and add them manually.

1. To assign custom or core data usage labels to a static collection, select **[!UICONTROL Manage access]**. [Learn more about Object Level Access Control (OLAC)](../../administration/object-based-access.md)

    >[!NOTE]
    >
    >The use of OLAC is not available for dynamic collections. It has to be managed at the offer level. Consequently, it is possible that you do not see any offers in a dynamic collection if you do not have access to any of these offers.
    
1. Once the collection is created, it displays in the list. You can select it to edit or delete it.

    ![Collections tab with the new collection selected and its collection qualifier displayed above the matching offers, and a Collection created successfully message at the bottom.](../assets/collection_created.png)

## How-to video {#video}

>[!VIDEO](https://video.tv.adobe.com/v/329376?quality=12)


{{$include /help/_includes/do-not-localize/offers/ai-augmented-offer-library-creating-collections.md}}
