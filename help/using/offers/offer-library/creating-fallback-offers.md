---
solution: Journey Optimizer, Experience Platform
product: Journey Optimizer
title: Create fallback offers
description: Learn how to create fallback offers to display for customers who are not eligible for any offer
badge: label="Legacy" type="Informative"
feature: Decision Management
topic: Integrations
role: User
level: Intermediate
exl-id: 9ba16ad9-a5e7-4ce7-8ed6-7707d37178c6
version: Journey Orchestration
TQID: 'https://experienceleague.adobe.com/Du6LWrtaD6lS54qfxT7K8YIRvft8gO8ZlZabCMJ84tk'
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
# Create fallback offers {#create-fallback-offers}

>[!IMPORTANT]
>
>This page covers fallback offers for the legacy **Decision Management** capability. If you are using the new **Decisioning** capability, refer to [Create decision policies](../../experience-decisioning/create-decision-policy.md).
>
>Not sure which capability you are using? [Learn about Decisioning](../../experience-decisioning/gs-experience-decisioning.md).

>[!CONTEXTUALHELP]
>id="ajo_decisioning_new_fallback"
>title="Fallback offer"
>abstract="A fallback offer is the default offer displayed when an end user is not eligible for any of the personalized offers."

>[!CONTEXTUALHELP]
>id="ajo_decisioning_fallback_offer_details"
>title="Fallback offer details"
>abstract="Specify the fallback offer's name. You can also associate one or several existing collection qualifier(s) to it, allowing you to search and organize the Offer Library more easily."

The fallback offer is sent to customers if they are not eligible for other offers. The steps to create a fallback offer consist of creating one or several representations, like when creating an offer. 

➡️ [Discover this feature in video](#video)

The list of fallback offers is accessible in the **[!UICONTROL Offers]** menu.

![Offers list on the Offers tab showing each offer with its type, status, priority, start and end dates, and the Create offer button at the top right.](../assets/offers_list.png)

To create a fallback offer, follow these steps:

>[!NOTE]
>
>Note that, unlike personalized offers, fallback offers have no eligibility rules and constraint parameters, because they are presented to customers as last resorts with no condition.

1. Click **[!UICONTROL Create offer]**, then select **[!UICONTROL Fallback offer]**.

    ![New offer dialog with the Fallback offer option selected and the cursor on the Next button, with an arrow pointing back to the Create offer button at the top right.](../assets/create_fallback.png)

1. Specify the fallback offer's name. You can also associate one or several existing collection qualifier(s) (previously known as "tags") to it, allowing you to search and organize the Offer Library more easily.

    ![Offer details step of the Create new fallback offer screen, with the Name field, a collection qualifier added, the Offer attributes section and the Manage access button at the top right.](../assets/fallback_details.png)

1. To assign custom or core data usage labels to the offer, select **[!UICONTROL Manage access]**. [Learn more about Object Level Access Control (OLAC)](../../administration/object-based-access.md)

1. Create one or several representations for the fallback offer. To do this, drag and drop placements from the left pane, like when creating a personalized offer. See [Create personalized offers](../offer-library/creating-personalized-offers.md).

    ![Add representations step of the fallback offer creation, with the assets pane on the left, Representation 1 on the Email - Image placement and Representation 2 on the Email - HTML placement.](../assets/fallback_content.png)

    >[!CAUTION]
    >
    >Fallback offers should contain all representations used within a [decision](../offer-activities/create-offer-activities.md). For example, if you have 5 offers in a decision and each of them has a different representation, 5 representations should be included in the fallback offer.

1. Once the fallback offer's representations have been added, a summary displays. If everything is configured properly and your fallback offer is ready to be presented to customers, click **[!UICONTROL Finish]**, then select **[!UICONTROL Save and approve]**.

    You can also save the fallback offer as a draft, in order to edit and approve it later on.

    ![Review step of the fallback offer with a Save offer dialog offering Cancel, Save as draft and Save and approve, and an arrow pointing to the Finish button at the top right.](../assets/fallback_review.png)

1. The fallback offer displays in the list with the **[!UICONTROL Live]** or **[!UICONTROL Draft]** status, depending on whether you approved it or not in the previous step.

    It is now ready to be delivered to customers. You can select it to display its properties and edit it. <!-- no suppression? -->

    ![Offers list with the new fallback offer selected and approved, and its details panel highlighted in a green box on the right, with an Edit button, status, channel type and placements.](../assets/fallback_created.png)

## How-to video {#video}

>[!VIDEO](https://video.tv.adobe.com/v/329383?quality=12)

{{$include /help/_includes/do-not-localize/offers/ai-augmented-offer-library-creating-fallback-offers.md}}
