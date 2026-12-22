---
title: Test code-based experiences
description: Learn how to test code-based experiences in Journey Optimizer
feature: Code-based Experiences
topic: Content Management
role: User
level: Experienced
exl-id: 9a1c148c-a6c3-406b-8f2e-1cf8b8239e75
TQID: 'https://experienceleague.adobe.com/UnVcc0yZOYfzUlY6HB54YTb-CcCQ4GbGtBXGueCnjZ4'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: d0a62d3c-b79e-47e4-929e-40ef3cffa037
    internal-label: Communication channels
  - id: a984631b-2bae-4860-9b15-69c41a799dcb
    internal-label: APIs and SDKs
  - id: 1210f62b-45d9-5d36-8d8d-0f9049ffa368
    internal-label: Code-based Experiences
subfeature_v2:
  - id: f88eedcc-cf3e-46b8-9e94-0293589325f3
    internal-label: Code based channel
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: d378ca77-2da1-4f39-ad92-1917fe974a38
    internal-label: Experienced
topic_v2:
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
---
# Test code-based experiences {#test-code-based}

>[!BEGINSHADEBOX]

**On this page:** Learn how to preview and test your code-based experiences with test profiles and on-device previews before publishing.

>[!ENDSHADEBOX]

## Preview your code-based experience {#preview-code-based}

>[!CONTEXTUALHELP]
>id="ajo_code_based_preview"
>title="Preview your code-based experience"
>abstract="Get a simulation of what your code-based experience will look like."

To display a preview of your modified code-based experience, follow the steps below.

>[!CAUTION]
>
>You must have test profiles available to simulate which offers will be delivered to them. Learn how to [create test profiles](../audience/creating-test-profiles.md).

From the journey or campaign edit content screen or personalization editor, use either simulation method:

* Click **[!UICONTROL Simulate content]** to test content variations with sample input data or AI auto-generation. [Learn how to simulate content variations](../test-approve/simulate-sample-input.md)
* Click **[!UICONTROL Simulate content]**, then select **[!UICONTROL Simulate content (AEP profiles)]** from the dropdown to preview with test profiles.

![Simulate content button in the top bar of a code-based campaign](assets/code-based-campaign-simulate.png)

**To preview with test profiles**, follow these steps:

1. Click **[!UICONTROL Manage test profiles]** to select one or more test profiles.

1. A preview of your modified code-based experience is displayed.

Detailed information on how to select test profiles and preview your content is available in [this section](../content-management/preview.md).

When your code-based experience uses [Experience Decisioning](../experience-decisioning/gs-experience-decisioning.md), you can preview the decision items that will be delivered: select one or more test profiles in **[!UICONTROL Simulate content]** and the preview displays the decision items that qualify for each profile.

>[!NOTE]
>
>This preview is **content preview** only: it shows which decision items qualify for the selected test profile and how authored content renders. **Context data** sent in live Edge requests (for example, data used in decision criteria or referenced in your client implementation) is not simulated in **[!UICONTROL Simulate content]** preview.

## Preview on device {#preview-on-device}

>[!CONTEXTUALHELP]
>id="ajo_code_based_preview_device"
>title="Preview your code-based experience on a real device"
>abstract="Get a preview of your personalized experiences right on your browser or on your mobile devices, to see how they look on real devices."

>[!CONTEXTUALHELP]
>id="ajo_code_based_preview_device_web"
>title="Preview your code-based web experience on device"
>abstract="Scan the QR code or copy the link to preview on device."

>[!CONTEXTUALHELP]
>id="ajo_code_based_preview_device_mobile"
>title="Preview your code-based mobile experience on device"
>abstract="Scan the QR code or copy the link to preview on device. Once connected, enter the pin on the device. You may need to restart your app to see the changes each time you update your preview links."

>[!CONTEXTUALHELP]
>id="ajo_code_based_preview_device_refresh"
>title="Refresh the preview link to reflect the current view"
>abstract="The on-device preview will show the content as of when you created or refreshed the preview link. If you've modified the content or selected a different test profile or treatment, refresh the preview to have it reflect the current view."

When building code-based experiences for web pages or mobile apps, you can preview your personalized experiences right on your browser or on your mobile devices, in order to see how these experiences look on real devices.

>[!WARNING]
>
>Preview on device is not available when using [decision policies](../experience-decisioning/create-decision.md) or [personalization](../personalization/personalization-build-expressions.md) contextual attributes.

1. From the **[!UICONTROL Simulate]** screen, click the **[!UICONTROL Open preview options]** button. The preview options depend on the platform selected in your [code-based configuration](code-based-configuration.md#create-code-based-configuration).

1. If you are using a [Web platform](code-based-configuration.md#web) in your code-based configuration, the **[!UICONTROL Device preview URL]** read-only field is pre-filled with the URL entered for the current channel configuration.

    ![Preview on device dialog for a Web platform with the Device preview URL field](assets/preview-on-device-web.png)

    You can either:

    * Select the **[!UICONTROL Copy link]** button and paste the link into a browser tab. You can also share the link with your team and stakeholders, who can preview the new experience in any browser before the changes go live.

    * Click **[!UICONTROL Open in new tab]** to open the link in your current browser.

    * Scan the QR code with your mobile device to open the preview link on a mobile browser.

1. If you are using [Mobile platforms](code-based-configuration.md#mobile) (iOS / Android) in your code-based configuration, the **[!UICONTROL Deeplink]** read-only field is pre-filled with the **[!UICONTROL Preview URL]** value entered in the channel configuration for the selected platform.

    Toggle between the **[!UICONTROL iOS]** and **[!DNL Android]** tabs to preview your experience for the platform of your choice.

    ![Preview on device dialog for mobile platforms with the Deeplink field](assets/preview-on-device-mobile.png)

    You can either:

    * Select the **[!UICONTROL Copy link]** button and share the link with your team and stakeholders, who can preview the new experience in any mobile browser before the changes go live.

    * Scan the QR code with your mobile device to open the preview link directly in the mobile application. You must enter the PIN on your device to establish the [Assurance](https://experienceleague.adobe.com/en/docs/experience-platform/assurance/tutorials/implement-assurance){target="_blank"} session.
       
        >[!NOTE]
        >
        >**Adobe Experience Platform Assurance** is a product from [!DNL Adobe CX Enterprise] to help you inspect, proof, simulate, and validate how you collect data or serve experiences in your mobile app. [Learn more](https://experienceleague.adobe.com/en/docs/experience-platform/assurance/home){target="_blank"}

1. If you are using any [other platform](code-based-configuration.md#other) in your code-based configuration, choose the [surface URI](code-based-surface.md#surface-uri) that you want to preview from the drop-down list.

    ![Preview on device dialog on the Other tab with the Surface URI drop-down](assets/preview-on-device-other.png)

    * Select the **[!UICONTROL Copy link]** button to paste the link into a browser tab or share the link with your team and stakeholders.

    * If you added several URIs to your configuration (up to 10), you can select any of them for preview.

1. Preview links are generated for the selected test profile and, if you are using [Content Experiment](../content-management/content-experiment.md) in your journey or campaign, for the selected treatment.

   <!--
   If you have modified the content or selected a different treatment or test profile, scroll down to the bottom of the **[!UICONTROL Preview on device]** pop-up and click **[!UICONTROL Refresh preview link]** to reflect the current state.

   ![](assets/preview-on-device-refresh.png)
   -->

   <!--When creating a content experiment, you need to select a given treatment and click the **[!UICONTROL Simulate content]** button to obtain the link corresponding to that treatment, then select another treatment, click the **[!UICONTROL Simulate content]** button to obtain a new preview link, and so on.-->

    When updating the content, or selecting a different test profile or treatment, the preview link is automatically refreshed. You can copy the link into different browser tabs, and compare the experiences.

{{$include /help/_includes/do-not-localize/code-based/ai-augmented-test-code-based.md}}
