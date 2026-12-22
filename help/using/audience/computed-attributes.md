---
solution: Journey Optimizer
product: journey optimizer
title: Work with computed attributes
description: Learn how to work with computed attributes.
feature: Audiences, Profiles
role: User
level: Intermediate
exl-id: 5402a179-263f-46a7-bddf-5b7017cf0f82
TQID: 'https://experienceleague.adobe.com/bH8UDdjWsh1Kle1ltVP2ltgXcNJDfVIdTuFdGWSZv6Y'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: baecb07f-ce89-4ebb-9cd9-0f7c053f944f
    internal-label: Journey management
  - id: d2971708-e780-44bb-9e2a-72f139796afd
    internal-label: Customer
subfeature_v2:
  - id: b32bb433-f8c6-4931-8e52-e657230a3bf2
    internal-label: Audiences
  - id: ef9a83ca-eefa-47cf-aa34-f1a34715583a
    internal-label: Profiles
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
topic_v2:
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
  - id: fd2e3797-f2ea-4b36-a9af-52acf5e90513
    internal-label: Customer profiles
---
# Work with computed attributes {#computed-attributes}

>[!BEGINSHADEBOX]

**On this page:** Learn how to create computed attributes that aggregate behavioral events into profile attributes and use them for segmentation, personalization, and journey logic in Adobe Journey Optimizer.

>[!ENDSHADEBOX]

Computed attributes summarize individual behavioral events into computed profile attributes available on Adobe Experience Platform. These attributes are based on Profile-enabled Experience Event datasets ingested into Adobe Experience Platform and serve as aggregated data points stored within customer profiles.

Each computed attribute is a profile attribute that you can leverage for segmentation, personalization, and activation in journeys and campaigns. This simplification enhances the ability to deliver timely and meaningful personalized experiences to your customers.


![Computed attribute added to an SMS message in the personalization editor](../rn/assets/do-not-localize/computed-attributes.gif)


>[!NOTE]
>
>To access computed attributes in Adobe Experience Platform, you need the **View Computed attributes** and **Manage Computed attributes** permissions. [Learn more about access control](https://experienceleague.adobe.com/en/docs/experience-platform/access-control/home){target="_blank"}

## Create computed attributes {#manage}

To create computed attributes, browse to the **[!UICONTROL Computed attributes]** tab in the **[!UICONTROL Profiles]** menu located on the left-hand side.

From this screen, you can construct computed attributes by building rules that combine event attributes, aggregate functions, alongside a specified lookback period, which is the length of time over which events are aggregated. For example, you can calculate the sum of purchases made in the last three months, identify the most recent item viewed by a profile who has not made a purchase in the last week, or tally up the total reward points accumulated by each profile. 

![Computed attributes tab in the Profiles menu with the Create computed attribute button](assets/computed-attributes.png)

Once your rule is ready, publish the computed attribute to make it available in other downstream services, including Journey Optimizer.

Detailed information on creating and managing computed attributes is available in the [Computed attributes documentation](https://experienceleague.adobe.com/docs/experience-platform/profile/computed-attributes/overview.html).

## Add computed attributes to the Adobe Experience Platform data source {#source}

To leverage computed attributes in Journey Optimizer, add them to the Journey Optimizer **Experience Platform** data source.

The Adobe Experience Platform data source defines the connection to Adobe Real-time Customer Profile. This data source retrieves Profile data and Experience Events data from the Real-time Customer Profile Service.

To add computed attributes to the data source, follow these steps:

1. Browse to the **[!UICONTROL Configurations]** left menu, then select the **[!UICONTROL Data sources]** card.

1. Select the built-in **[!UICONTROL Adobe Experience Platform]** data source.

    ![Adobe Experience Platform data source with its field groups and the Fields edit button](assets/computed-attributes-add.png)
    
1. Add the **[!UICONTROL SystemComputedAttributes]** field group containing all the created computed attributes.

    ![Fields dialog with the SystemComputedAttributes field group selected](assets/computed-attributes-fieldgroup.png)

Computed attributes are now available for use in Journey Optimizer. [Learn how to use computed attributes in Journey Optimizer](#use).

Detailed information on adding field groups to the Adobe Experience Platform data source is available in [this section](../datasource/adobe-experience-platform-data-source.md).

## Use computed attributes in Journey Optimizer {#use}

>[!NOTE]
>
>Before starting, ensure you have added your computed attributes to the Adobe Experience Platform data source. [Learn how in this section](#source).

Computed attributes provide versatile capabilities within Journey Optimizer. Use them for various purposes, such as personalizing message content, creating new audiences, or splitting journeys based on a specific computed attribute. For example, split a journey's path based on a profile's total purchases in the last three weeks by adding a single computed attribute in an Optimize activity (Condition method). You can also personalize an email by displaying the most recently viewed item for each profile.

>[!NOTE]
>
>Computed attributes cannot be used in audience compositions.

Since computed attributes are profile attributes grouped under the **SystemComputedAttributes** field group of your profile union schema, access them from the personalization editor within that field group. From there, add computed attributes into your expressions, treating them like any other profile attribute to perform the desired operations.

![Message personalization editor with the SystemComputedAttributes field group](assets/computed-attributes-ajo.png)

{{$include /help/_includes/do-not-localize/audience/ai-augmented-computed-attributes.md}}
