---
solution: Journey Optimizer
product: journey optimizer
title: Create your Targeting dimension
description: Learn how to map a relational schema to the customer profile
exl-id: 2479c109-cd6f-407e-8a53-77e4477dc36f
version: Campaign Orchestration
TQID: https://experienceleague.adobe.com/6IPCwJE4-ktVWFENfoVe25VqPV-OZ7J-oVq4gmOsAz4
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: b423a773-0a58-4a77-b65d-3dd4ae6ef841
    internal-label: Campaign Orchestration
  - id: b3538224-471e-4c63-a444-9b19d89ae29c
    internal-label: Activities
topic_v2:
  - id: eddd9b14-83bd-4ff4-9072-54a4a484abb7
    internal-label: Administration
subfeature_v2:
  - id: b5e335a9-0e5f-4dda-8845-c4ac5dca2be4
    internal-label: Orchestration activities
---
# Configure a Targeting dimension {#configuration}

>[!BEGINSHADEBOX]

**On this page:** Learn how to configure a targeting dimension for Orchestrated campaigns by mapping a relational schema to the customer profile so you can deliver messages at the entity level.

>[!ENDSHADEBOX]

With **[!UICONTROL Orchestrated campaigns]**, you can design and deliver targeted communications at the entity level, leveraging Adobe Experience Platform's relational schema capabilities. Experience Platform uses schemas to describe the structure of data in a consistent and reusable way. When data is ingested into Experience Platform, it is structured according to an XDM schema.

**[!UICONTROL Orchestrated campaigns]** support two types of targeting dimensions:

* **Profile targeting dimension**: The built-in default, which targets recipients directly using the **Profile** schema.
* **Custom targeting dimension**: Targets recipients through a relational schema (for example, `Recipients`, `Visitors`, `Customers`). Use this when you need to deliver messages at the entity level — such as per subscription or per contract — rather than at the profile level.

When configuring a custom targeting dimension, you define two key aspects:

* **Targetable Schemas**
     
     You specify which relational schemas are eligible for targeting. By default, the schema named `Recipient` is used, but you can configure alternatives such as `Visitors`, `Customers`, etc.

     >[!IMPORTANT]
     >
     > Orchestrated campaigns allow targeting on any schema that has a direct or related relationship to the **Profile** schema. While its usage is primarily intended on 1:1 relationships, it also supports 1:N relationships, such as Account `>` Recipients, as long as the relationship path is properly modeled in the data model. This enables targeting based on account-level data while still resolving the correct profile identity for message delivery.

* **Profile Linkage**
     
     The system must understand how the target schema maps to the `Profile` schema. This is achieved through a shared identity field — one that exists both in the target schema and the `Profile` schema and is configured as an identity namespace.

➡️ [Learn more about relational schemas in Adobe Experience Platform documentation](https://experienceleague.adobe.com/en/docs/experience-platform/xdm/schema/relational#how-relational-schemas-differ-from-standard-xdm-schemas)

## Create your Targeting dimension {#targeting-dimension}

Start by setting up campaign orchestration by mapping a relational schema to the customer profile.

1. From **[!UICONTROL Administration]**, access the **[!UICONTROL Configurations]** menu and select **[!UICONTROL Campaign Target Dimension]**.
     
     ![Campaign Target Dimension card with its Manage button on the Admin Controls dashboard](assets/target-dimension-1.png)

1. Click **[!UICONTROL Create]** to start creating your **[!UICONTROL Targeting dimension]**.

1. Choose your [previously configured Schema](gs-schemas.md) ​from the drop-down.
     
     While all relational schemas are displayed, only those with a direct identity relationship to **Profile** are eligible for selection. Avoid choosing non-people schemas, e.g purchases, and select a schema that is directly associated with a profile.

1. Select the **[!UICONTROL Identity value]** that represents the entity you want to target.
     
     In this example, the customer profile is linked to multiple subscriptions, each represented by a unique `crmID` in the `Recipient` schema. By setting the **[!UICONTROL Target Dimension]** to use the `Recipient` schema and its `crmID` identity, you can send messages at the subscription level, rather than to the main customer profile, ensuring each contract or line receives its own personalized message.

     [Learn more in Adobe Experience Platform documentation](https://experienceleague.adobe.com/en/docs/experience-platform/xdm/schema/composition#identity)

     ![Create Target Dimension pane for choosing the schema and identity value](assets/target-dimension-2.png)

1. Click **[!UICONTROL Save]** to complete the setup. Note that once created, a **[!UICONTROL Target dimension]** cannot be edited. 

1. Access ![advanced menu](assets/do-not-localize/rule-builder-icon-more.svg) to delete your **[!UICONTROL Target dimension]**. You cannot delete a **[!UICONTROL Target dimension]** that is referenced by an active channel configuration.

     ![More actions menu with Delete in the Profile target dimension list](assets/target-dimension-5.png)

After configuring the **[!UICONTROL Target Dimension]**, proceed to create and set up your **[!UICONTROL Channel Configuration]** and define the corresponding **[!UICONTROL Execution Details]**.

{{$include /help/_includes/do-not-localize/orchestrated/ai-augmented-target-dimension.md}}
