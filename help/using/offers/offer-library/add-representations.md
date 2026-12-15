---
solution: Journey Optimizer, Experience Platform
product: Journey Optimizer
title: Add representations to an offer
description: Learn how to add representations to your offers
badge: label="Legacy" type="Informative"
feature: Decision Management
topic: Integrations
role: User
level: Intermediate
exl-id: 718af505-7b7c-495e-8974-bd9c35d796bb
version: Journey Orchestration
TQID: 'https://experienceleague.adobe.com/lu90DQdZQ6ECl4WCWqJ8aIbVmR63xScb3K0dLNh-hNc'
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
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
---
# Add representations to an offer {#add-representations}

>[!IMPORTANT]
>
>This page covers offer representations for the legacy **Decision Management** capability. If you are using the new **Decisioning** capability, refer to [Decision items](../../experience-decisioning/items.md).
>
>Not sure which capability you are using? [Learn about Decisioning](../../experience-decisioning/gs-experience-decisioning.md).

>[!CONTEXTUALHELP]
>id="ajo_decisioning_representation"
>title="Representations"
>abstract="Add representations to define where your offer will display in the message. The more representations an offer has, the more opportunities exist to use the offer in different placement contexts."

An offer can be displayed at different places in a message: in a top banner with an image, as text in a paragraph, as an HTML block, etc. The more representations an offer has, the more opportunities exist to use the offer in different placement contexts.

## Configure the offer's representations {#representations}

To add one or multiple representations to your offer and configure them, follow the steps below.

1. For the first representation, start by selecting the **[!UICONTROL Channel]** that will be used.

    ![Add representations step of offer creation with the Channel drop-down open, listing Email (selected), Mobile, Web, Social, Non-digital and Instant messaging.](../assets/channel-placement.png)

    >[!NOTE]
    >
    >Only the available placements for the selected channel display in the **[!UICONTROL Placement]** drop-down list.

1. Select a placement from the list.

    You can also use the button next to the **[!UICONTROL Placement]** drop-down list to browse all the placements.

    ![Representation 1 with the Channel set to Email and the browse button next to the Placement field highlighted in red.](../assets/browse-button-placements.png)

    There you can still filter the placements according to their channel and/or content type. Choose a placement and click **[!UICONTROL Select]**.

    ![Select a placement dialog listing email placements, with Channel type and Content type filters on the left, a details panel on the right and the Select button at the top right.](../assets/browse-placements.png)

1. Add content to your representation. Learn how in [this section](#content).

1. When you add content such as an image or URL, you can specify a **[!UICONTROL Destination link]**: the users who click the offer will be directed to the corresponding page.

    ![Representation 1 for an email with an image from the Asset library, its public location, a Destination link filled in under the preview, and a Language drop-down.](../assets/offer-destination-link.png)

1. Finally, select the language of your choice to help identify and manage what to display to the users.

1. To add another representation, use the **[!UICONTROL Add representation]** button and add as many representations as needed.

    ![Offer representations screen showing a second representation with URL content and an empty Destination link, with the Add representation button highlighted at the bottom.](../assets/offer-add-representation.png)

1. Once you have added all your representations, select **[!UICONTROL Next]**.

## Define content for your representations {#content}

You can add different types of content to a representation.

>[!NOTE]
>
>Only content corresponding to the placement's content type is available for use.
>
>When you use the personalization editor in Decision management, only a subset of functions is supported—see [Supported functions in the personalization editor](personalization-editor-supported-functions.md).

### Add images {#images}

If the selected placement is image-type, you can add content coming from the **Adobe Experience Cloud Asset** library, a centralized repository of assets provided by [!DNL Adobe Experience Manager Assets].

>[!NOTE]
>
> To work with [Adobe Experience Manager Assets Essentials](https://experienceleague.adobe.com/docs/experience-manager-assets-essentials/help/introduction.html){target="_blank"}, you need to deploy [!DNL Assets Essentials] for your organization and make sure that users are a part of the **Assets Essentials Consumer Users** or/and **Assets Essentials Users** Product profiles. Learn more about [this page](https://experienceleague.adobe.com/docs/experience-manager-assets-essentials/help/get-started-admins/deploy-administer.html){target="_blank"}.
    
1. Choose the **[!UICONTROL Asset library]** option.

1. Select **[!UICONTROL Browse]**.

    ![Representation 1 for an email image placement with the Asset library option and the Browse button highlighted.](../assets/offer-browse-asset-library.png)

1. Browse the assets to select the image of your choice.

1. Click **[!UICONTROL Select]**.

    ![Select Assets dialog showing a folder of images with one image checked, and the Cancel and Select buttons at the top right.](../assets/offer-select-asset.png)

### Add HTML or JSON files {#html-json}

If the selected placement is HTML-type, you can also add HTML or JSON content coming from the [Adobe Experience Cloud Asset library](https://experienceleague.adobe.com/docs/experience-manager-assets-essentials/help/introduction.html){target="_blank"}.

For example, you created an HTML email template in [Adobe Experience Manager](https://experienceleague.adobe.com/docs/experience-manager.html){target="_blank"} and you want to use that file for your offer content. Instead of creating a new file, you can simply upload the template into the **Asset Library** to be able to reuse it in your offer's representations.

To reuse your content in a representation, browse the **Asset Library** as described in [this section](#images) and select the HTML or JSON file of your choice.

![Select Assets dialog listing HTML and image files in an offers folder, with one HTML file checked and the Select button at the top right.](../assets/offer-browse-asset-library-json.png)

### Add URLs {#urls}

To add content from an external public location, select **[!UICONTROL URL]**, then enter the URL address of the content to add.

You can personalize URLs using the personalization editor. Learn more about [personalization](../../personalization/personalize.md#use-expression-editor). In Decision management, only certain functions are supported—see [Supported functions in the personalization editor](personalization-editor-supported-functions.md).

![Representation 1 with the URL content option highlighted, followed by empty Public location and Destination link fields and a Language drop-down.](../assets/offer-content-url.png)

For example, you want to personalize the image that is shown as an offer. You want users who favor city vacations to see the NYC skyline and users who favor beach vacations to see the Hawaii northshore.

Use the personalization editor to retrieve Profile attributes stored in Adobe Experience Platform using union schemas. [Learn more](https://experienceleague.adobe.com/docs/experience-platform/profile/union-schemas/union-schemas-overview.html){target="_blank"}. For supported functions in Decision management, see [Supported functions in the personalization editor](personalization-editor-supported-functions.md).

![Add personalization dialog with the Profile attributes list on the left and a URL in the editor that includes profile expressions for country, state and property code.](../assets/offer-content-url-personalization.png)

If you specify a **[!UICONTROL Destination link]**, you can also personalize the URL to which the users who click the offer will be directed.

### Add custom text {#custom-text}

You can also insert text-type content when selecting a compatible placement.

1. Select the **[!UICONTROL Custom]** option and click **[!UICONTROL Add content]**.
    
    ![Representation 1 for an email text placement with the Custom option and the Add content button highlighted.](../assets/offer-add-content.png)
    
    >[!NOTE]
    >
    >This option is not available for image-type placements.

1. Type the text that will display in the offer.

    ![Add personalization editor with a line of plain offer text typed in the code area and the Profile attributes folders listed on the left.](../assets/offer-text-content.png)

    You can personalize your content using the personalization editor. Learn more about [personalization](../../personalization/personalize.md#use-expression-editor). In Decision management, only certain functions are supported—see [Supported functions in the personalization editor](personalization-editor-supported-functions.md).

    ![Add personalization editor with a greeting that inserts the first name profile attribute above the offer text, and the First name search results listed on the left.](../assets/offer-personalization.png)

    >[!NOTE]
    >
    >Only the **[!UICONTROL Profile attributes]**, **[!UICONTROL Audiences]** and **[!UICONTROL Helper functions]** sources are available for Decision Management.

## Personalize representations based on context data {#context-data}

When context data is passed in the [Edge decisioning](../api-reference/offer-delivery-api/edge-decisioning-api.md) call, you can leverage these data to personalize representations dynamically. For instance, you can tailor the representation of an offer based on real-time factors such as current weather conditions at the moment the decision is made. 

To use context data in offer representations, incorporate the context data variable directly within the representation content by using the `profile.timeSeriesEvents.` namespace.

Here is a syntax example used to personalize an offer's representation based on users' operating systems:

```
 {%#if profile.timeSeriesEvents.device.model = "Apple"%}ios{%else%}android{%/if%} 
```

The corresponding Edge decisioning request including the context data is as follows:
 
```
{
    "body": {
        "xdm": {
            "identityMap": {
                "Email": [
                    {
                        "id": "xyz@abc.com"
                    }
                ]
            },
            "device": {
                "model": "Apple"
            }
        },
        "extra": {
            "query": {
                "decisionScopes": [
                    "eyJ4ZG06..."
                ]
            }
        }
    }
}
```

{{$include /help/_includes/do-not-localize/offers/ai-augmented-offer-library-add-representations.md}}
