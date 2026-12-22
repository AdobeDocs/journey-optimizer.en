---
solution: Journey Optimizer
product: journey optimizer
title: About Adobe Experience Platform audiences
description: Learn how to work with Adobe Experience Platform audiences
feature: Audiences, Profiles
topic: Content Management
role: User
level: Beginner
exl-id: 10d2de34-23c1-4a5e-b868-700b462312eb
TQID: 'https://experienceleague.adobe.com/OL0VFfxegvbTbSLKeqFaUNTeZllmFtjMW6bmh1XDF00'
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
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
topic_v2:
  - id: c7d04a2c-412a-4c9d-9d7a-4456eaa5adeb
    internal-label: Governance
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
  - id: fd2e3797-f2ea-4b36-a9af-52acf5e90513
    internal-label: Customer profiles
---
# Get started with audiences {#about-segments}

>[!BEGINSHADEBOX]

**On this page:** Learn how to browse, build, and manage Adobe Experience Platform audiences and target them in your Adobe Journey Optimizer journeys and campaigns.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_campaigns_content_experiment_segment"
>title="Audience"
>abstract="By leveraging Real-Time Customer Profile data, Adobe Experience Platform enables you to easily build segment definitions to create targeted audiences that capture the unique behaviors and preferences of your customers."

>[!CONTEXTUALHELP]
>id="ajo_campaigns_audience"
>title="Select the campaign audience"
>abstract="This list displays all available Adobe Experience Platform audiences. Select the audience to target with your campaign. The message configured in the campaign will be sent to all the individuals belonging to the selected audience. [Learn more about audiences](../audience/about-audiences.md)"

Audiences are collections of people who share similar behaviors and/or characteristics. They are centrally configured and maintained on Adobe Experience Platform using the Adobe Experience Platform Segmentation Service and readily accessible within Journey Optimizer to be activated in your journeys and campaigns. 

Adobe Journey Optimizer provides robust tools for creating, managing, and enriching audiences to enhance marketing efforts. When combined with Adobe Real-Time Customer Data Platform, Journey Optimizer lets you layer in audiences for more complex segmentation and bidirectionally share audiences with other [!DNL Adobe CX Enterprise] solutions.

As real-time data streams or batch uploads occur, datasets update, and Journey Optimizer dynamically moves individuals in and out of audiences and journeys in real time.

>[!BEGINSHADEBOX]

This documentation provides information on how to work with audiences within [!DNL Adobe Journey Optimizer]. Detailed information on the Audience portal and audiences is available in Adobe Experience Platform Segmentation service documentation. Refer to these sections for more details:

* [Segmentation Service UI guide](https://experienceleague.adobe.com/en/docs/experience-platform/segmentation/ui/overview){target="_blank"}

* [Segmentation Service - Frequently Asked Questions](https://experienceleague.adobe.com/en/docs/experience-platform/segmentation/faq){target="_blank"}

>[!ENDSHADEBOX]

## Browse audiences {#browse}

The Audience Portal is available from the **[!UICONTROL Customer]** > **[!UICONTROL Audiences]** menu.

A dashboard visually shows overlaps between important audiences and supports exploring valuable audience trends. For example, audience size changes across a given time period or sudden spikes in audiences can highlight events or actions that caused an audience to shrink or grow, such as a successful offer.

![Audience Portal Overview tab with the dashboard of an audience](assets/audiences-overview.png)

From the Audience Portal, you can easily manage, find, and explore audiences with standardized labeling, governance controls, searchable folders, and tags.

For more information on how to work with audiences in the Audience Portal, refer to the [Adobe Experience Platform Segmentation Service documentation](https://experienceleague.adobe.com/docs/experience-platform/segmentation/home.html){target="_blank"}.

## Audience types {#types}

Audiences can be generated using different methods:

* **Segment definitions**: Create a new segment definition using Adobe Experience Platform Segmentation Service. Audiences are generated from segment definitions and refreshed at different times depending on their evaluation type:

    * Streaming Segmentation: Audiences are updated in real time as new data flows in, ensuring continuous relevance based on user activity.
    * Batch Segmentation: Audiences are refreshed every 24 hours, capturing a snapshot of profiles at a fixed interval. When used in journeys, newly qualified segment members may not appear until the next snapshot. [Learn more about timing](../building-journeys/audience-qualification-events.md#timing-segment-membership).
    * Edge Segmentation: Audiences are evaluated instantaneously on the edge, allowing for real-time personalization.

    Events from the [!DNL Journey Optimizer] feedback and tracking datasets, such as bounces and opens, are batch-ingested with up to two hours of latency. Choosing streaming or Edge segmentation does not make them available in real time. For an immediate reaction, use an event that your own system streams in, or an updated profile attribute. Otherwise, plan for the batch delay. [Learn more](../data/get-started-datasets.md)

    [Learn how to build segment definitions](creating-a-segment-definition.md) 

* **Custom upload**: Import an audience using a CSV file. [Learn how to create Custom Upload audiences](custom-upload.md)

    Custom upload audiences are not supported for inbound channels (in-app messages, web and code-based experiences). [Learn more](target-audiences.md#guardrails)

* **Audience composition**: Create a composition workflow to combine existing audiences into a visual canvas and apply actions such as rank, split, join to create new audiences. [Learn how to work with audience composition](get-started-audience-orchestration.md)

* **Federated Audience Composition**: Federate datasets directly from your existing data warehouse to build and enrich Adobe Experience Platform audiences and attributes all in one system. [Learn how to work with Federated Audience Composition](federated-audience-composition.md).

## Target audiences in journeys and campaigns {#target-audiences}

Once your audiences are ready, you can select them when building journeys or creating campaigns, enabling you to reach the right people at the right time with relevant messages. [Learn more about Audience activation in Journey Optimizer](target-audiences.md).

>[!NOTE]
>
>Profiles engaged through an audience activation — whether in a journey, campaign, or decisioning activity — count toward your organization's **Engageable Profiles** license metric. Each profile is counted once per sandbox over a rolling 12-month window. [Monitor your Engageable Profiles count](license-usage.md)

## How-to video {#video}

Learn about unified customer profiles and audiences in Journey Optimizer.

>[!VIDEO](https://video.tv.adobe.com/v/3432671?quality=12)

{{$include /help/_includes/do-not-localize/audience/ai-augmented-about-audiences.md}}
