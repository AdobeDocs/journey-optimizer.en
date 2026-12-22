---
title: Design content cards
description: Learn how to design content cards content
topic: Content Management
feature: Content Cards
role: User
level: Beginner
exl-id: b83bdade-7275-4eef-9c49-fc1d157cee0d
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: d0a62d3c-b79e-47e4-929e-40ef3cffa037
    internal-label: Communication channels
  - id: a984631b-2bae-4860-9b15-69c41a799dcb
    internal-label: APIs and SDKs
  - id: dc22c819-3f29-4e91-8b7d-5c6719831141
    internal-label: Content management
subfeature_v2:
  - id: cc5c44e2-54a1-4927-b794-442cd87d8f74
    internal-label: In App channel
  - id: c96d2aa5-76a2-443d-8d23-5de95577c909
    internal-label: Mobile SDK
  - id: bc543dba-f0db-4234-b5da-877a5c1664e2
    internal-label: Content cards
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
---
# Design content cards content {#design-content-card}

>[!BEGINSHADEBOX]

**On this page:** Design and personalize your content card's layout, text, media, buttons, and dismiss behavior so you can deliver an engaging, on-brand message to your audience.

>[!ENDSHADEBOX]

The authoring construct for Cards provides a form-based authoring experience that provides marketers with basic inputs that can be rendered by developers.

Once your content is defined and personalized, you can review and activate it. Your campaign will be sent according to the set schedule. [Learn more on this page](../campaigns/review-activate-campaign.md).

## Content card layout 

![Content card layout section with the three layout options](assets/content-card-image.png)

From the **[!UICONTROL Content card layout]** section, choose one of the three image layout options based on your messaging requirements.

* **[!UICONTROL Small image]**: Displays a compact image alongside text, ideal for messages where content takes priority over visuals. 
    
    See the Adobe Developer Documentation [for iOS](https://developer.adobe.com/client-sdks/edge/adobe-journey-optimizer/content-card-ui/iOS/templates/smallimage-template) and [for Android](https://developer.adobe.com/client-sdks/edge/adobe-journey-optimizer/content-card-ui/Android/public-classes/state/smallimagecarduistate) to learn more.

* **[!UICONTROL Large image]**: Features a prominent image above or beside the text, making visuals the main focus of your message. 

    See the Adobe Developer Documentation [for iOS](https://developer.adobe.com/client-sdks/edge/adobe-journey-optimizer/content-card-ui/iOS/templates/largeimage-template) and [for Android](https://developer.adobe.com/client-sdks/edge/adobe-journey-optimizer/content-card-ui/Android/public-classes/state/largeimagecarduistate) to learn more.

* **[!UICONTROL Image only]**: Shows the image without accompanying text, perfect for visual-driven messages or standalone imagery. 
    
    See the Adobe Developer Documentation [for iOS](https://developer.adobe.com/client-sdks/edge/adobe-journey-optimizer/content-card-ui/iOS/templates/imageonly-template) and [for Android](https://developer.adobe.com/client-sdks/edge/adobe-journey-optimizer/content-card-ui/Android/public-classes/state/imageonlycarduistate) to learn more.

## Content tab {#content-tab}

From the **[!UICONTROL Content]** tab, you can customize your content cards by defining content and adding media and action buttons directly from this tab.

### Text content {#title-body}

![Text Content section of the Content tab for a content card](assets/content-card-design-2.png)

To compose your message, enter your text in the **[!UICONTROL Title]** and **[!UICONTROL Body]** fields.

If you want to tailor your message further, use the **[!UICONTROL Personalization]** icon to add personalized elements. For detailed instructions on how to use the personalization features, refer to [this section](../personalization/personalize.md).

### Personalize loyalty challenge content {#personalize-challenge-content}

When designing a content card for a [loyalty challenge](../loyalty-challenges/create-challenges.md#configure-content-cards), you can use challenge metadata to personalize the card content.

1. Open the personalization editor using the **[!UICONTROL Personalization]** icon.
1. Select **[!UICONTROL Challenge Data]**, then click **[!UICONTROL Add loyalty challenge data]** to make the challenge fields available.

   ![Add loyalty challenge data button in the Challenge Data panel](assets/loyalty-personalization.png)

1. Add the desired challenge fields to personalize your content.

    ![Challenge Data field list in the personalization editor](assets/loyalty-fields.png)

### Media {#add-media}

![Media section of the Content tab for a content card](assets/content-card-design-3.png)

The **[!UICONTROL Media]** field lets you enhance your content cards by adding media, which can make your presentation more engaging for end users.

To include media, either type in the URL of the media you want to use or click the **[!UICONTROL Open Assets picker]** icon to choose from assets stored in your Assets library. [Learn more about asset management](../integrations/assets.md).

+++More options with advanced formatting

If the **[!UICONTROL Advanced formatting mode]** is switched on, you can add an **[!UICONTROL Alternative text]** for screen reading applications and another asset in the **[!UICONTROL Dark Mode Media URL]** field.

+++

### Buttons {#add-buttons}

![Buttons section of the Content tab with one button configured](assets/content-card-design-4.png)

Add buttons for users to interact with your content cards.

1. Click **[!UICONTROL Add button]** to create a new action button.

1. Edit the button **[!UICONTROL Title]** field to specify the label that will be displayed on the button.

1. Select an **[!UICONTROL Interact event]** to define what action will be triggered when users click or interact with the button.

1. In the **[!UICONTROL Target]** field, enter the web URL or deep link where users will be directed after interacting with the button.

<!--
+++More options with advanced formatting

If the **[!UICONTROL Advanced formatting mode]** is switched on, you can choose for your **[!UICONTROL Buttons]**:

* the **[!UICONTROL Font]**
* the **[!UICONTROL Pt size]**
* the **[!UICONTROL Font Color]**
* the **[!UICONTROL Alignment]**

+++
-->

### Dismiss button {#close-button}

![Style field in the Dismiss button section of the Content tab](assets/content-card-design-1.png)

Choose the **[!UICONTROL Style]** for your **[!UICONTROL Dismiss button]** to customize its appearance.

You can select from the following styles:

* **[!UICONTROL None]**
* **[!UICONTROL Simple]**
* **[!UICONTROL Circle]**



<!--
+++More options with advanced formatting

If the **[!UICONTROL Advanced formatting mode]** is switched on, you can choose for your **[!UICONTROL Header]** and **[!UICONTROL Body]**:

* the **[!UICONTROL Font]**
* the **[!UICONTROL Pt size]**
* the **[!UICONTROL Font Color]**
* the **[!UICONTROL Alignment]**
+++
-->



### On Click behavior

![Target URL field in the Card click section of the Content tab](assets/content-card-design-5.png)

In the **[!UICONTROL Target URL]** field, enter the web URL or deep link that will direct users to the desired destination after they interact with your content card. This could be an external website, a specific page within your app, or any other location you want users to be taken to based on their interaction.

## Data tab

## Custom data {#custom-data}

![Add key/value pair button in the Custom data section of the Data tab](assets/content-card-design-6.png)

In the **[!UICONTROL Custom data]** section, click **[!UICONTROL Add Key/Value pair]** to include custom variables in the payload. These key/value pairs allow you to pass additional data, depending on your specific configuration. This allows you to add personalized or dynamic content, tracking information, or any other data relevant to your setup.

{{$include /help/_includes/do-not-localize/content-card/ai-augmented-design-content-card.md}}
