---
solution: Journey Optimizer
product: journey optimizer
title: Create an SMS/RCS/MMS message
description: Learn how to create an SMS/RCS/MMS message in Journey Optimizer
feature: SMS
topic: Content Management
role: User
level: Beginner
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: d0a62d3c-b79e-47e4-929e-40ef3cffa037
    internal-label: Communication channels
  - id: 6eb7d9ad-3477-58b3-957a-080ef7738a30
    internal-label: SMS
subfeature_v2:
  - id: b3b09fe1-10f1-4793-9f6b-1ca0269eebe7
    internal-label: SMS and MMS channel
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
---
# Design a Mobile message {#design-mobile}

>[!BEGINSHADEBOX]

**On this page:** Learn how to design and personalize SMS, RCS, and MMS message content in Adobe Journey Optimizer, including RCS rich media, fallback text, suggested actions, tracked URLs, and added media.

>[!ENDSHADEBOX]

You can design and send text (SMS), rich communication (RCS), and multimedia (MMS) messages with Adobe Journey Optimizer. You first need to add a Mobile message action in a journey or a campaign, and then define the content of the Mobile message, as detailed below. Adobe Journey Optimizer also offers capabilities to test your Mobile messages before sending, so that you can check the rendering, personalization attributes, and all other settings.

In accordance with the industry standards and regulations, all SMS/RCS/MMS marketing messages must contain a way for the profiles to easily unsubscribe. To do this, SMS profiles can reply with opt-in and opt-out keywords. [Learn how to manage opt-out](../privacy/opt-out.md#opt-out-decision-management)

## Define your RCS content{#rcs-content}

RCS lets you send visually rich messages with images, videos, carousels, and interactive buttons, delivered through the native messaging app on supported devices. Messages are sent from a branded, verified sender. When a profile's device or carrier does not support RCS, Journey Optimizer automatically falls back to a standard SMS. 

Every RCS message requires a **[!UICONTROL Default fallback text]**: a plain-text SMS version delivered to profiles whose device or carrier does not support RCS. A campaign cannot be activated without it.

Keep the following in mind when writing fallback text:

* **Keep it concise.** Mobile messages are limited to 160 characters per segment; longer messages are split into multiple parts and may incur additional charges.
* **Include key URLs.** If your RCS message links to a URL via action buttons, add a shortened URL to the fallback text so Mobile profiles can still reach the destination.
* **Avoid RCS-only references.** Do not mention visuals, carousels, or interactive features that are not available in plain SMS.
* **Personalization is supported.** You can use personalization tokens in fallback text to keep the message feel consistent across both versions.

To define your RCS message content, follow the steps below.

1. In the authoring panel, choose your **[!UICONTROL Content type]**:

    +++ Text

    A plain text body with optional interactive buttons. Best for notifications, alerts, reminders, and conversational flows where visuals are not needed.

    ![RCS message content with the Text content type selected](assets/rcs_text.png)

    +++

    +++ Media

    A standalone image or video with optional text and interactive buttons. Use it when a single visual (a product image, banner, or video clip) is the focal point of your message.

    1. From the Header menu, enter a **[!UICONTROL Media URL]** pointing to the image or video to display.
        
        ![RCS message content with the Media content type selected](assets/rcs_media.png)

    1. If the media is a video file, optionally enter a **[!UICONTROL Thumbnail URL]**.


    +++

    +++ Card

    A structured card combining an image or video, title, body text, and action buttons. Use it to present a product, offer, or content item in a branded format.

    1. Enter a **[!UICONTROL Title]** and **[!UICONTROL Description]**.


    1. Enter a **[!UICONTROL Media URL]** pointing to the image or video to display.

        ![RCS message content with the Card content type selected](assets/rcs_card.png)

    1. If the media is a video file, optionally enter a **[!UICONTROL Thumbnail URL]**.

    +++

    +++ Carousel

    A horizontally scrollable series of rich cards in a single message, each with its own image, title, description, and buttons. Ideal for product catalogues or promotions. A minimum of 2 cards is required.

    1. Select a **[!UICONTROL Card width]** to control the display width of each card.

        ![Card width drop-down in the Carousel settings of an RCS message](assets/rcs_caroussel.png)
   
    1. For each card, enter a **[!UICONTROL Title]** and **[!UICONTROL Description]**.

    1. Enter a **[!UICONTROL Media URL]** pointing to the image or video for that card.

        ![Card 1 section of the Carousel settings in an RCS message](assets/rcs_caroussel_2.png)

    1. Optionally, select a **[!UICONTROL Media height]** and add suggested action buttons.

    1. Click **[!UICONTROL Add card]**  to add a card to your carousel.

    +++

    +++ Location

    Sends a map pin to a set of coordinates, displayed as an inline map preview in the profile's messaging thread. Use it to share a store address, event venue, or service area.

    1. Enter the decimal **[!UICONTROL Latitude]** and **[!UICONTROL Longitude]** of the location.

        ![RCS message content with the Location content type selected](assets/rcs_location.png)

    1. Optionally, enter a **[!UICONTROL Location name]** to display as a label on the map pin. 

    +++

1. In the **[!UICONTROL Message text]** or **[!UICONTROL Description]** fields, enter your message content. You can use personalization to tailor the text to each profile. Note that character limits vary by message type: 3,072 characters for Rich Media (Single) and 160 for Basic RCS. 

1. Use the **[!UICONTROL Personalization editor]** to define content, add personalization and dynamic content. You can use any attribute, such as the profile name or city for example. You can also define conditional rules.

    ![Open personalization dialog button next to the Description field](assets/rcs_perso.png)

1. Optionally, add **[!UICONTROL Suggested actions]**, interactive buttons that let profiles act with a single tap. 

1. Enter a **[!UICONTROL Label]** to your **[!UICONTROL Action]**.

1. Choose your **[!UICONTROL Action type]**:

    * **[!UICONTROL Reply]**: sends a predefined text reply back to the RCS agent on behalf of the profile. Use this to capture intent, drive conversational flows, or trigger downstream journey events. No additional fields are required, the reply text matches the button label.

    * **[!UICONTROL Open URL]**: redirects the profile to a web page, deep link, or In-App destination. Supports personalization tokens and UTM tracking parameters, e.g. `https://www.example.com/offers?id={{profile.userId}}`.

    * **[!UICONTROL Dial phone number]**: opens the device dialer with a specified phone number pre-filled, ready for the profile to call.

    * **[!UICONTROL View location]**: opens the device's default maps application at a specified location. Provide the decimal **[!UICONTROL Latitude]** and **[!UICONTROL Longitude]** of the location to display.

        ![Action type drop-down in the Suggested actions of an RCS message](assets/rcs_actions.png)

1. In the **[!UICONTROL Default fallback text]** field, enter the plain-text SMS version of your message. This is required and is delivered to profiles whose device or carrier does not support RCS.

1. From the **[!UICONTROL Webview]** drop-down, choose the size of your **[!UICONTROL Webview]** when sending an **[!UICONTROL Open URL]** action.

    ![Webview mode drop-down in the RCS message content](assets/rcs_webview.png)

1. Click **[!UICONTROL Save]** and check your message in the preview. You can now test and check your message content as detailed in [this section](send-mobile-message.md).

## Define your SMS content{#sms-content}

>[!CONTEXTUALHELP]
>id="ajo_message_sms_content"
>title="Define your SMS content"
>abstract="Customize and personalize your Mobile message by using the personalization editor to define the content and incorporate dynamic elements."

To configure your message content, follow the steps below. Settings for MMS are detailed in [this section](#mms-content).

1. From the journey or campaign configuration screen, click the **[!UICONTROL Edit content]** button to configure the Mobile message content.

1. Click the **[!UICONTROL Message]** field to open the personalization editor.

    ![Message field in the Compose message panel of a Mobile message](assets/sms-content.png)

1. Generate engaging Mobile messages tailored to your audience using [Generate text with AI](../content-management/generative-text.md).

1. Use the personalization editor to define content, add personalization and dynamic content. You can use any attribute, such as the profile name or city for example. You can also define conditional rules. Browse to the following pages to learn more about [personalization](../personalization/personalize.md) and [dynamic content](../personalization/get-started-dynamic-content.md) in the personalization editor.

1. After defining your content, you can add tracked URLs to your message. To do this, access the **[!UICONTROL Helper functions]** menu and select **[!UICONTROL Helpers]**.

    ![Helper functions menu with the Helpers folder in the personalization editor](assets/sms_tracking_1.png)

1. Select **[!UICONTROL Url]** and click **[!UICONTROL Add URL]**. Learn more about the `Url` helper function in [this section](../personalization/functions/helpers.md#url).

    ![Add Url button next to the Url helper in the Helpers list](assets/sms_tracking_2.png)

1. To shorten the URL, paste it in the `originalUrl` field and click **[!UICONTROL Save]**.

    >[!CAUTION]
    >
    >To use the URL shortening function, you must first configure a subdomain that will then be linked to your configuration. [Learn more](mobile-subdomains.md)
    >
    > The lifespan of short URLs is set to 30 days. After this period, these short URLs will no longer be accessible and will display the message: `404 short-code not found`.

1. To add a deep link that opens a specific screen in your mobile app, use the `Url` helper function with the `DEEPLINK` type, such as in the example below. [Learn more about deep links](../email/deeplinks.md)

      ```
      {{url originalUrl='<<deeplink_url>>' type='DEEPLINK' action='CLICK'}}
      ```

      >[!CAUTION]
      >
      >Before using deep linking, make sure you have completed the corresponding [configuration steps](../email/deeplinks.md#configuration) in Journey Optimizer and implemented [deep link handling](../email/deeplinks.md#mobile-implementation) in your mobile app. If you have not done so, the deep link will not direct users to the intended in-app content.
      >
      >Also, make sure link tracking is enabled in the **[!UICONTROL Actions]** section of your journey or campaign so that the URL is rewritten through Adobe systems.

1. From the **[!UICONTROL Decisioning]** menu, you can personalize and optimize the content of your Mobile messages with **Decisioning**. This capability allows you to use Priority Scores, Formulas, or AI Models to dynamically select and display the best content to your customers.
  
    For more information on how to create and use decision policies in Mobile messages, refer to [this section](../experience-decisioning/create-decision.md).

1. Click **[!UICONTROL Save]** and check your message in the preview. You can now test and check your message content as detailed in [this section](send-mobile-message.md).

## Define your MMS content{#mms-content}

You can enhance your communication by sending Multimedia Message Service (MMS) messages, enabling the sharing of media such as videos, pictures, audio clips and GIFs, and more. Additionally, MMS allows for up to 1600 characters of text in your message.

>[!NOTE]
>
> MMS channel comes with a few limitations listed on [this page](../start/guardrails.md#sms-guardrails).

To create MMS content, follow these steps:

1. Create a Mobile message as described in [this section](#create-sms-journey-campaign).

1. Edit your SMS content as detailed in [this section](#sms-content).

1. Enable the MMS option to add media to your SMS content.

    ![MMS toggle in the Compose message panel of a Mobile message](assets/sms_create_6.png)

1. Add a **[!UICONTROL Title]** to your media.

1. Enter the URL of your media in the **[!UICONTROL Media]** field.

    ![Media field of the MMS option in the Compose message panel](assets/sms_create_7.png)

1. Click **[!UICONTROL Save]** and check your message in the preview. You can now test and check your message content as detailed below.

Once you have performed your tests and validated the content, you can send your Mobile message to your audience. These steps are detailed on [this page](send-mobile-message.md)

If your SMS, MMS or RCS content returns an error code, see [Content authoring errors](../content-management/content-authoring-errors.md).

{{$include /help/_includes/do-not-localize/mobile/ai-augmented-design-mobile.md}}
