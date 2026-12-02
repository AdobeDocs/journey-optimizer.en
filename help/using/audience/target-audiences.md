---
solution: Journey Optimizer
product: journey optimizer
title: About Adobe Experience Platform audiences
description: Learn how to work with Adobe Experience Platform audiences
feature: Audiences, Profiles
topic: Content Management
role: User
level: Beginner
exl-id: 78b95ccd-bc28-46cd-937a-f68e3f34cc1e
TQID: 'https://experienceleague.adobe.com/tcx8KXGtorgevwLUj6rnvoE1mFYESJ4VaLL2vn3aZfA'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: baecb07f-ce89-4ebb-9cd9-0f7c053f944f
    internal-label: Journey management
  - id: ad78185d-8f79-40ad-9bad-cbde74af74ee
    internal-label: Guardrails and limitations
  - id: d2971708-e780-44bb-9e2a-72f139796afd
    internal-label: Customer
subfeature_v2:
  - id: b32bb433-f8c6-4931-8e52-e657230a3bf2
    internal-label: Audiences
  - id: e95b6013-acbe-46e9-a3b5-b80e14088d7d
    internal-label: Audience guardrails
  - id: ef9a83ca-eefa-47cf-aa34-f1a34715583a
    internal-label: Profiles
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
topic_v2:
  - id: d095671a-1355-40aa-8b5f-06c33c68080b
    internal-label: Security
  - id: f4e6943a-c91a-4134-a2c7-f4f20cfff2f0
    internal-label: Privacy
---
# Audience activation in [!DNL Journey Optimizer] {#segments-in-journey-optimizer}

>[!BEGINSHADEBOX]

**On this page:** Learn how to target Adobe Experience Platform audiences in Adobe Journey Optimizer campaigns and journeys, including activation delays and the guardrails that apply to different audience types.

>[!ENDSHADEBOX]

You can select in campaigns and journeys any audience generated using segment definitions, custom upload, composition workflows or Federated Audience Composition. Custom upload (CSV) audiences cannot be used with inbound channels (in-app messages, web and code-based experiences). [Learn more](#guardrails)

## Audience types and where you can use them {#audience-types}

Where you can use an audience depends on how it was created.

| Audience type | Where you can use it |
|---|---|
| **Batch audience** (segment definition) | Journeys and campaigns |
| **Streaming audience** (segment definition) | Journeys and campaigns<br>Primary use: journeys |
| **Edge audience** (segment definition) | Journeys, campaigns, and inbound channels and surfaces (such as web, in-app, and Experience Decisioning)<br>Primary use: inbound channels and surfaces |
| **Custom upload** (CSV file) | Campaigns on outbound channels, and journeys with [limitations](#guardrails). Not supported on inbound channels. |
| **Composition workflow** | Journeys and campaigns |
| **Federated Audience Composition** | Journeys and campaigns |
| **Customer Journey Analytics audience** | Not directly supported. Wrap it in a segment definition first. |
| **Data Distiller audience** | Not supported. |

## Guardrails & limitations {#guardrails}

* **Healthcare Shield or Privacy and Security Shield** - The use of audiences and attributes from audience composition is currently unavailable with Healthcare Shield or Privacy and Security Shield. [Learn how to use audiences enrichment attributes in [!DNL Journey Optimizer]](../audience/about-audiences.md#enrichment)

* **Custom upload & Federated Audience Composition** - For Custom upload and Federated Audience Composition audiences, note the following guardrails:

    * **Preview and proof support:** Currently, preview and proof are not supported for audiences created using CSV upload or Federated Audience Composition. Keep this in mind when planning your campaigns.

    * **Targeting new profiles:** When a match is not found between a record and a profile in Real-time Customer Profile, a new empty profile is created. This profile is linked to the enrichment attributes which are stored in the data lake. Because this new profile is empty, targeting fields typically used in [!DNL Journey Optimizer] (e.g., personalEmail.address, mobilePhone.number) are empty. Therefore, these fields cannot be used for targeting.

        To solve this, you can specify the "execution field" (or "execution address" depending on the channel) in the channel configuration as 'identityMap'. This ensures that the attribute chosen as the identity at audience creation will be the one used for targeting in [!DNL Journey Optimizer].

    * **Activated records & identity stitching:** Every record in the audience is activated, including any duplicates. During the next Real-time Customer Profile export, these records go through identity stitching. As a result, the number of activated records may differ from the number of profiles after identity stitching.

* **Custom upload (CSV) audiences unsupported in inbound channels** - [Custom upload (CSV) audiences](custom-upload.md) are not supported as targeting audiences for [inbound channel](../channels/gs-channels.md#inbound-channels) actions. Campaigns that use a custom upload audience with an inbound channel fail with an upstream error. To target these channels, select an audience [created using a segment definition](creating-a-segment-definition.md).

## Audiences activation delay {#activation}

Audiences are ready for use in [!DNL Journey Optimizer] after ingestion completes. This is typically within one hour, but timing can vary. This estimate describes audience availability only; it does not specify when enrichment attributes from custom-upload audiences become available in journey conditions or personalization, and it is not a guaranteed availability time. Verify that the audience and its enrichment attributes are available before using them in a journey. Audiences resulting from compositions should be available 24 hours after publishing.

For audiences resulting from batch segmentation jobs, activation may be delayed due to batch ingestion variability. For Read-audience journeys scheduled daily, you can define a time window in the journey properties to ensure fresh audience data is available before journey execution.

If the segmentation job does not complete within the defined time window, the journey will be skipped until its next occurrence. [Learn how to schedule a Read-audience journey](../building-journeys/read-audience.md)

## Target audiences in [!DNL Journey Optimizer]

You can leverage audiences in **[!DNL Journey Optimizer]** in different ways:

* Choose an audience for a **campaign**, where the message is sent to all the individuals belonging to the selected audience. [Learn how to define the audience of a campaign](../campaigns/create-campaign.md#define-the-audience-audience).

* Use a **Read audience** orchestration activity in a journey to make all individuals in the audience enter the journey and receive the messages included in your journey. Let us say you have a "silver customer" audience. With this activity, you can make all silver customers enter a journey. You can then send them a series of personalized messages. [Learn how to configure a Read audience activity](../building-journeys/read-audience.md#configuring-segment-trigger-activity). To segment, exclude, or merge branches after they enter, see [Audience targeting in journeys](../building-journeys/read-audience.md#audience-targeting-in-journeys).

    After entry, use **Optimize** activities (Condition method) to [segment by attributes or behavior, exclude part of the population, or merge branches](../building-journeys/read-audience.md#audience-targeting-in-journeys).

    For journeys using audiences from audience composition or custom upload, profile attributes are as fresh as the last batch evaluation at journey entry. However, after a **Wait** activity, the journey refreshes profile attributes from Real-time Customer Profile, fetching the latest available data, which means profile attributes may change during journey execution. [Learn more about profile refresh after a Wait activity](../building-journeys/wait-activity.md#profile-refresh)

* Use the **Optimize** activity in a journey to build conditions based on audience membership. [Learn how to use audiences in conditions](../building-journeys/conditions.md#using-a-segment).

* Use the **Audience Qualification** event activity in a journey to make individuals enter or move forward in the journey based on Adobe Experience Platform audience entrances and exits. For example, you can make all new silver customers enter a journey and send them messages. [Learn how to configure an Audience qualification activity](../building-journeys/audience-qualification-events.md).

    >[!NOTE]
    >
    >Due to the batch nature of audiences created using composition workflows, custom upload or Federated Audience Composition, you cannot target these audiences in an **Audience Qualification** activity. Only audiences created using segment definitions can be leveraged in this activity.

## Activation of non-supported audience types in [!DNL Journey Optimizer]

Only audiences generated using **segment definition**, **composition workflows**, **custom upload (CSV file)**, and **Federated Audience Composition** can be targeted directly in Journey Optimizer journeys and campaigns. [Learn more on available audience types](../audience/about-audiences.md#types)

If you need to target profiles from a non-supported audience, such as a Customer Journey Analytics audience, you need to wrap it in a new segment definition in the Audience portal. Detailed information on how to add audiences in a segment definition is available in the [Segment Builder documentation](https://experienceleague.adobe.com/en/docs/experience-platform/segmentation/ui/segment-builder#adding-audiences){target="_blank"}

Once done, wait for the segmentation evaluation to complete to use it in your journeys and campaigns.

{{$include /help/_includes/do-not-localize/audience/ai-augmented-target-audiences.md}}
