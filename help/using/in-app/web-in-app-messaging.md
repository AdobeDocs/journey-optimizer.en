---
title: Configure Web In-app Messaging support in Web SDK
description: Learn how to configure the Web SDK tag extension to support Web In-app Messaging.
feature: In App
topic: Content Management
role: Developer
level: Intermediate
keywords: in-app, message, web sdk, configuration
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: d0a62d3c-b79e-47e4-929e-40ef3cffa037
    internal-label: Communication channels
  - id: a984631b-2bae-4860-9b15-69c41a799dcb
    internal-label: APIs and SDKs
subfeature_v2:
  - id: c96d2aa5-76a2-443d-8d23-5de95577c909
    internal-label: Mobile SDK
  - id: cc5c44e2-54a1-4927-b794-442cd87d8f74
    internal-label: In App channel
role_v2:
  - id: ff6a42d2-313e-452e-93a6-792e4fad9ff8
    internal-label: Developer
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
---
# Configure Web In-app Messaging support in Web SDK

In-app messages are notifications which you can send to users within your web application, guiding them to specific points of interest.

You can use these notifications for different purposes, such as promoting new features, presenting special offers, or facilitating user onboarding.

By using in-app messages, you can effectively engage with your audience and steer them towards important aspects of your application.

## Prerequisites {#prerequisites}

### Web SDK tag extension version {#extension-version}

The Web In-app messaging functionality requires the latest version of the Web SDK tag extension.

### Configure a CSP for Web In-app Messaging {#csp}

When you configure Web In-app Messaging, you must include the following directive in your CSP:

```
default-src  blob:;
```

For more information about configuring a CSP, refer to [Data Collection documentation](https://experienceleague.adobe.com/docs/experience-platform/edge/use-cases/configuring-a-csp.html){target="_blank"}.

## Configure Web In-app Messaging using the Web SDK tag extension {#tag-extension}

Refer to the [Web SDK tag extension configuration page](https://experienceleague.adobe.com/docs/experience-platform/tags/extensions/client/web-sdk/web-sdk-extension-configuration.html){target="_blank"} to understand where you can find the settings described below.

After you have [installed](https://experienceleague.adobe.com/docs/experience-platform/tags/extensions/client/web-sdk/web-sdk-extension-configuration.html#install-the-web-sdk-tag-extension){target="_blank"} the Web SDK tag extension, follow the steps below to configure the extension for Web In-app Messaging.

In the **[!UICONTROL Personalization]** section, check the **[!UICONTROL Enable personalization storage]** option. This option allows the Web SDK to keep track of which experiences have been seen by the user across page loads.

![Enable personalization storage option in the Web SDK tag extension configuration](assets/enable-personalization-storage.png)

Web In-app Messaging supports two types of triggers:

* [Sending data to Experience Platform](#send-data-platform)
* [Manually triggering the messages](#manual-trigger)

Refer to the following sections to configure the Web SDK tag extension according to the triggers you want to use.

### Configuration steps for the **[!UICONTROL Sent data to Platform]** trigger {#send-data-platform}

To trigger a web in-app message when the Web SDK sends data to Platform, follow these steps:

1. Select the tag property which contains your Web SDK extension and [create a new rule](https://experienceleague.adobe.com/en/docs/experience-platform/tags/ui/rules){target="_blank"} with the following settings:

    * **[!UICONTROL Extension]**: [!UICONTROL Core]
    * **[!UICONTROL Event Type]**: [!UICONTROL Library Loaded (Page Top)]

    ![Event Configuration screen of the Web In-App Messaging rule](assets/rule-configuration.png)

1. Select **[!UICONTROL Keep Changes]** to save the event configuration.

1. You now need to add an action to the rule that you created. In the [!DNL Actions] section, select **[!UICONTROL Add]**.
    
    Use the following **[!UICONTROL Action]** settings:

    * **[!UICONTROL Extension]**: [!UICONTROL Adobe Experience Platform Web SDK]
    * **[!UICONTROL Action Type]**: [!UICONTROL Send event]

    ![Add button in the Actions section of the Edit Rule screen](assets/add-action.png)

1. On the right side of the screen, in the **[!UICONTROL Personalization]** section, enable the **[!UICONTROL Render visual personalization decisions]** option.

    ![Render visual personalization decisions option in the Personalization section](assets/render-visual-personalization.png)

    >[!NOTE]
    >
    >If a login event is used as the trigger for the In-app message, you must select the **[!UICONTROL Enabled - explicitly request the page scope and default surface]** option, even if you are not using a single-page application (SPA).

1. On the right side of the screen, in the **[!UICONTROL Decision context]** section, define the **[!UICONTROL Key]**/**[!UICONTROL Value]** pairs which you used in your campaign configuration, to qualify for the in-app message.

    ![Decision context section with a Key and Value pair](assets/decision-context.png)

1. Select **[!UICONTROL Keep Changes]** to save your configuration.

1. Next, you must add the newly created rule to the tag property library. To do this, go to **[!UICONTROL Publishing Flow]** and select the rule that you previously created.

    ![Edit Library screen with the Web In-App Messaging rule selected in Resource Changes](assets/add-rule-to-library.png)

1. After you have added the rule to the library, select **[!UICONTROL Save & Build to Development]**.

    ![Save & Build to Development button in the Edit Library screen with the rule added](assets/publish-flow.png)

The configuration process is now completed and your message is ready to be shown to your users.

### Configuration steps for using manual triggers {#manual-trigger}

To trigger a web in-app message manually through a tag rule, follow these steps:

1. Select the tag property which contains your Web SDK extension, and [create a new rule](https://experienceleague.adobe.com/docs/experience-platform/tags/ui/managing-resources/rules.html#create-a-rule){target="_blank"} with the following settings:

    * **[!UICONTROL Extension]**: [!UICONTROL Core]
    * **[!UICONTROL Event Type]**: [!UICONTROL Click]

1. Set the trigger for a specific element on the page, identified by a CSS selector of your choosing.

    ![Event Configuration screen with the Click event type and a CSS selector](assets/event-configuration-manual.png)

1. You need to add an action to the rule that you created. In the [!DNL Actions] section, select **[!UICONTROL Add]** and use the following **[!UICONTROL Action]** settings:

    * **[!UICONTROL Extension]**: [!UICONTROL Adobe Experience Platform Web SDK]
    * **[!UICONTROL Action Type]**: [!UICONTROL Evaluate rulesets]

    ![Add button in the Actions section of the Edit Rule screen](assets/add-action.png)

1. On the right side of the screen, enable the **[!UICONTROL Render visual personalization decisions]** option.

    ![Evaluate rulesets action with Render visual personalization decisions enabled](assets/manual-trigger-render.png)

1. On the right side of the screen, in the **[!UICONTROL Decision context]** section, define the **[!UICONTROL Key]**/**[!UICONTROL Value]** pairs which you used in your campaign configuration, to qualify for the in-app message.

    ![Decision context section with a Key and Value pair](assets/manual-trigger-decision-context.png)

1. Select **[!UICONTROL Keep Changes]** to save your configuration.

1. Add the newly created rule to the tag property library. To do this, go to **[!UICONTROL Publishing Flow]** and select the rule that you previously created.

    ![Edit Library screen with the Web In-App Messaging rule selected in Resource Changes](assets/add-rule-to-library.png)

1. After you have added the rule to the library, select **[!UICONTROL Save & Build to Development]**.

    ![Save & Build to Development button in the Edit Library screen with the rule added](assets/publish-flow.png)

The configuration process is now completed and your message is ready to be shown to your users.

## Configure Web In-app Messaging using the Web SDK JavaScript library {#js-library}

As an alternative to using the Web SDK tag extension, you can also configure Web In-app Messaging directly from the Web SDK JavaScript library.

You can display web in-app messages from Adobe Journey Optimizer in two ways.

### Method 1: Automatically fetch the personalization content {#automatic}

To have Web SDK automatically fetch the personalization content on page load, use the `sendEvent` command, as shown in the example below.

```js
  alloy("sendEvent", {
      renderDecisions: true,
      personalization: {
          surfaces: ['#welcome']
      }
  });
```

### Method 2: Manually fetch the personalization content based on user action {#manual}

To show the personalization content only after the user performs a specific action, use the `evaluateRulesets` command as shown in the example below.

In this example, the personalization content is displayed when a user clicks the **[!UICONTROL Buy Now]** button on your website.

```js
 alloy("evaluateRulesets", {
     renderDecisions: true,
     personalization: {
         decisionContext: {
             "userAction": "buy_now"
         }
     }
 });
```

### Configure personalization storage {#personalization-storage}

You can choose to show in-app messages to users for a set number of times, or every time they visit a page, through the `personalizationStorageEnabled` configuration option.

In the [Web SDK configuration](https://experienceleague.adobe.com/docs/experience-platform/edge/fundamentals/configuring-the-sdk.html){target="_blank"} set the `personalizationStorageEnabled` option according to your needs:

* `personalizationStorageEnabled: true` triggers the in-app message with the frequency you defined in your [campaign](create-in-app-web.md#configure-inapp).
* `personalizationStorageEnabled: false` triggers the in-app message on every page load.

{{$include /help/_includes/do-not-localize/in-app/ai-augmented-web-in-app-messaging.md}}
