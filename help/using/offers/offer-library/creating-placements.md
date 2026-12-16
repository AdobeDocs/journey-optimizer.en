---
solution: Journey Optimizer, Experience Platform
product: Journey Optimizer
title: Create placements
description: Learn how to create placements for your offers
badge: label="Legacy" type="Informative"
feature: Decision Management
topic: Integrations
role: User
level: Intermediate
exl-id: dfaf887e-d4b3-45b0-8297-bffdb0abff4d
version: Journey Orchestration
TQID: 'https://experienceleague.adobe.com/VXoRuAT-zgYqxbfQBCZcqE16lCrGhQceLyexyijxsTI'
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
topic_v2:
  - id: a004cc84-67b9-4a33-a3a7-8ec7273ef4dc
    internal-label: Metadata
---
# Create placements {#create-placements}

>[!IMPORTANT]
>
>This page covers placements for the legacy **Decision Management** capability. If you are using the new **Decisioning** capability, refer to [Create email placements](../../experience-decisioning/placements.md).
>
>Not sure which capability you are using? [Learn about Decisioning](../../experience-decisioning/gs-experience-decisioning.md).

>[!CONTEXTUALHELP]
>id="ajo_decisioning_placement"
>title="Placement"
>abstract="A placement is a container that is used to showcase offers. It helps ensure that the right offer content shows up in the right location within your message. Placements are created from the **Components** menu."

>[!CONTEXTUALHELP]
>id="ajo_decisioning_placement_request"
>title="Request settings"
>abstract="Enable the **[!UICONTROL Allow Duplicates across placements]** option to make the system consider the same offer for multiple placements. Use the **[!UICONTROL Request offer]** field to adjust the number of returned offers. For example, if you select 2, the best 2 offers will display for the selected decision scope."

>[!CONTEXTUALHELP]
>id="ajo_decisioning_placement_response"
>title="Response format"
>abstract="The **[!UICONTROL Include content]** and **[!UICONTROL Include metadata]** options allow you to specify if the offer's content and metadata should be returned in the API response. You can include all metadata or specific fields only. By default, Include metadata value is set to true."

A placement helps ensure that the right offer content shows up in the right location within your message. When you add content to an offer, you will be asked to select a placement in which that content can be shown.

➡️ [Learn how to create placements in this video](#video)

In the example below, there are three placements, corresponding to different types of content (image, text, HTML).

![Diagram of a message layout with three placements: a hero image placement on the top banner, a body text placement on a block of text lines and an HTML block placement framing an image and text.](../assets/offers_placement_schema.png)

The list of placements is accessible in the **[!UICONTROL Components]** menu. Filters are available to help you retrieve placements according to a specific channel or content.

![Placements tab of the Components menu with the filter pane open and outlined in orange, offering Channel type and Content type checkboxes, next to the list of placements.](../assets/placements_filter.png)

To create a placement, follow these steps:

1. Click **[!UICONTROL Create placement]**.

    ![Placements list in the Components menu with the Create placement button highlighted by a red box and the cursor on it.](../assets/offers_placement_creation.png)

1. Define the placement's properties:

    * **[!UICONTROL Name]**: The name of the placement. Make sure to define a meaningful name to retrieve it more easily.
    * **[!UICONTROL Channel type]**: The channel for which the placement will be used.
    * **[!UICONTROL Content type]**: The type of content that the placement will be allowed to display: Text, HTML, Image Link, or JSON.
    * **[!UICONTROL Description]**: A description of the placement (optional).

    ![Create placement screen with the Details fields (Name, Channel type, Content type, Description), the Request settings and Response format sections with their options, and the Save button.](../assets/offers_placement_creation_properties.png)

1. The **[!UICONTROL Request settings]** and **[!UICONTROL Response format]** sections provide additional parameters:

    * **[!UICONTROL Allow Duplicates across placements]**: Control whether the same offer can be proposed multiple times across different placements. If enabled, the system will consider the same offer for multiple placements. By default, the parameter is set to false.

        If this option is set to false for any placement in a decisioning request, all placements in the request will inherit the "false" setting.

    * **[!UICONTROL Request offer]**: By default, one offer of the decision scope is returned for each profile. You can adjust the number of returned offers using this option. For example, if you select 2, the best 2 offers will display for the selected decision scope.

    * **[!UICONTROL Include content]** / **[!UICONTROL Include metadata]**: specify if the offer's content and metadata should be returned in the API response. You can include all metadata or specific fields only. By default, Include metadata value is set to true.

    These parameters can also be set directly into your API request if you are working with the [Decisioning API](https://experienceleague.adobe.com/docs/journey-optimizer/using/offer-decisioning/api-reference/offer-delivery-api/decisioning-api.html). However, configuring them in the user interface can help you save time as you will not have to pass them in each API request. Note that if you configure the parameters both in user interface and the API request, values from the API request will prevail over the ones from the interface.
    
    >[!NOTE]
    >
    >If you are working with the [Edge Decisioning API](https://experienceleague.adobe.com/docs/journey-optimizer/using/offer-decisioning/api-reference/offer-delivery-api/edge-decisioning-api.html?), you cannot set these parameters into your request. You need to define them in this screen.
    >
    >If you are working with the [Batch Decisioning API](../api-reference/offer-delivery-api/batch-decisioning-api.md), you can set these parameters either in this screen or in your API request. If there is a mismatch of parameter values between the screen and the API request, the request values will be used.

1. Click **[!UICONTROL Save]** to confirm.

1. Once the placement is created, it displays in the placements list. You can select it to display its properties and edit it.

    ![Components list with a placement selected and, in an orange outline, its properties panel with Edit and Delete buttons and details such as placement ID, channel type and content type.](../assets/placement_created.png)

## How-to video{#video}

Learn how to create placements in decision management.

>[!VIDEO](https://video.tv.adobe.com/v/329372?quality=12)

{{$include /help/_includes/do-not-localize/offers/ai-augmented-offer-library-creating-placements.md}}
