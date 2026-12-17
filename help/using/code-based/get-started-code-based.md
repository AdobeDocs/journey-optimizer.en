---
title: Get started with code-based experiences
description: Learn about code-based experiences in Journey Optimizer
feature: Code-based Experiences
topic: Content Management
role: User, Developer, Admin
level: Experienced
exl-id: 987de2bf-cebe-4753-98b4-01eb3fded492
TQID: 'https://experienceleague.adobe.com/ZOCKgdEGK0G3GOhNbwxSXVOQo0We6-QdjzItFtZ5T3E'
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
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
  - id: bb359667-ec7d-4d4b-8663-5850fc219d32
    internal-label: Administration
subfeature_v2:
  - id: b3a93754-a8b8-46eb-9421-7eccaeeb3dff
    internal-label: Best practices
  - id: f88eedcc-cf3e-46b8-9e94-0293589325f3
    internal-label: Code based channel
  - id: e30b0a1a-b594-47b8-af94-1e3a2be6df11
    internal-label: Get started
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
  - id: c66ffd68-0f65-42bb-aa23-b4020f12e0bd
    internal-label: Admin
  - id: ff6a42d2-313e-452e-93a6-792e4fad9ff8
    internal-label: Developer
level_v2:
  - id: d378ca77-2da1-4f39-ad92-1917fe974a38
    internal-label: Experienced
topic_v2:
  - id: b5ce8718-c3af-4fdb-a1a9-fca32f83a87c
    internal-label: Implementation
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
---
# Get started with code-based channel {#get-started-code-based}

>[!BEGINSHADEBOX]

**On this page:** Discover how the code-based channel lets you deliver personalized content to granular locations across your apps and web pages, and when to use it instead of other channels.

>[!ENDSHADEBOX]

[!DNL Journey Optimizer] allows you to personalize and test the experiences you want to deliver to your customers across all your touchpoints like: web apps, mobile apps, desktop apps, video consoles, TV connected devices, smart TVs, kiosks, ATMs, voice assistants, IoT devices, etc.

With the **code-based experience** capability, you can define inbound experiences using a simple and intuitive non-visual editor. It allows you to insert and edit specific elements at individual and more granular locations of your apps or web pages, no matter the type of applications you have - rather than applying modifications to an entire content.

The code-based channel is available in journeys and in action campaigns (Marketing) only. For the full list of channels by journey and campaign type, refer to [Channels in journeys & campaigns](../channels/gs-channels.md#channels).

<!--[!DNL Journey Optimizer] allows you to compose and deliver content on any inbound device in a developer-focused workflow. You can leverage all the personalization capabilities, and preview what will be published. The content can be static (images, text, JSON, HTML) or dynamic (offers, decisions, recommendations). You can also insert custom content actions in your omni-channel journeys.-->

>[!IMPORTANT]
>
>Specific recommendations for code-based experiences are detailed on [this page](code-based-prerequisites.md).
 

<!--Discover the detailed steps to create a code-based campaign in this video.-->

<!--[Learn how to create a code-based campaign in this video](#video)-->

➡️ An end-to-end use case showing how to use content experiments to compare decisions with the code-based experience channel is presented in [this section](../experience-decisioning/experience-decisioning-uc.md).

## Use cases {#use-cases}

The code-based channel works best when your use case goes beyond what a visual editor can support, and you have development resources available to build and maintain the implementation.

| Benefit | Why | Example use cases |
| --- | --- | --- |
| Deep personalization | Supports complex logic and real-time data beyond what visual editors expose | Personalization driven by real-time inventory or user context |
| Integration with external systems | Content can be composed using data from outside systems | Weather-based promotions, real-time inventory-driven offers |
| Advanced, multi-step conditional workflows | Not limited to the pre-defined actions of visual channels | Multi-step decisioning logic across touchpoints |
| Going beyond platform limits | Lets developers build custom interactive elements | Custom UI components not supported by out-of-the-box channels |
| Improved campaign flexibility | Content and logic are defined by your own implementation | Headless, API-based, or non-browser digital properties |

## When not to use {#when-not-to-use}

The code-based channel requires development effort, so it is not the right choice for every scenario. Consider another channel in the following situations:

* Your campaign is quick or simple and can be built with a no-code channel like web or in-app, without any development effort
* You do not have developer resources or a testing environment available to build and validate a custom implementation
* Your timeline or budget is limited for custom development, since code-based experiences require more upfront planning
* Standard messaging already fits the built-in channel capabilities, making custom development unnecessary
* Long-term maintainability of custom code is a concern, since surfaces and implementations need ongoing developer support

## When to use code-based vs. other channels {#code-based-vs-other-channels}

### Code-based vs. other channels

When to use the code-based channel rather than the other [!DNL Journey Optimizer] channels?

* You can consider using code-based experiences any time when your digital property is not accessed through a web browser or a mobile app – cases in which you can probably better use the [!DNL Journey Optimizer] [web channel](../web/get-started-web.md){target="_blank"} or the [!DNL Journey Optimizer] [in-app messaging](../../rp_landing_pages/in-app-landing-page.md){target="_blank"} channel.

<!--* You can use the code-based channel as an alternative to the [!DNL Journey Optimizer] web channel if your website cannot be loaded into the [web designer](../web/web-visual-editor.md){target="_blank"} visual editor or if you cannot use the [browser extension](../web/web-prerequisites.md#visual-authoring-prerequisites){target="_blank"} that powers visual authoring for web channel.-->

* You can use the code-based channel as an alternative to the [!DNL Journey Optimizer] web or in-app channels in case you have an API-based, headless or server-side implementation.

* You can also leverage the code-based channel on native mobile applications as an alternative to the in-app channel if you want to modify the content inside your native app instead of showing modals, popups or overlays.

### Code-based vs. web channel {#code-based-vs-web}

To execute web use cases, you can use either the web channel or code-based experience, but depending on your context one would be more appropriate than the other. The main differences are listed below so you can make an informed decision on what to use, and when.

**Web**

* Edit your content using the [web designer](../web/web-visual-editor.md){target="_blank"} visual editor or the web [non-visual editor](../web/web-non-visual-editor.md).
* You need the [Adobe Experience Platform Web SDK](https://experienceleague.adobe.com/docs/platform-learn/implement-web-sdk/overview.html){target="_blank"} – a client-side implementation.
<!--* You need the [Adobe Experience Cloud Visual Editing Helper](https://chrome.google.com/webstore/detail/adobe-experience-cloud-vi/kgmjjkfjacffaebgpkpcllakjifppnca){target="_blank"} extension installed on your web browser. [Learn more](../web/web-prerequisites.md){target="_blank"}-->
* The web channel lets you modify everything on your page and has a pre-defined list of actions you can use to make changes. [Learn more](../web/web-visual-editor.md){target="_blank"}
* It is easy to set up and get going fast.
* It is marketer-persona focused.

**Code-based experience**

* Edit your content using the [personalization editor](create-code-based.md#edit-code).
* You need either the [Adobe Experience Platform Web SDK](https://experienceleague.adobe.com/docs/platform-learn/implement-web-sdk/overview.html){target="_blank"} – client-side implementation, or the [AEP Edge Network Server API](https://experienceleague.adobe.com/docs/experience-platform/edge-network-server-api/data-collection/interactive-data-collection.html){target="_blank"} – server-side implementation.
* The code-based experience requires previous development work on your implementation to make sure that your applications can interpret and deliver the content published on the edge by [!DNL Journey Optimizer] for these locations. [Learn more](code-based-surface.md)
* It requires more planning and it can change only the things that developers specify. Therefore, it is essential to identify the components (home banner, hero image, menu bar, etc.) on the applications that need to be modified for personalization or testing, and work with your development team to build the implementation needed for handling these changes.  
* It allows you to use JSON code content.
* It is developer-persona focused.

## How it works {#how-it-works}

>[!CAUTION]
>
>This feature is for developer persona and/or experienced users. It can be used by marketers with some code-writing skills, as long as the channel configurations and initial setup are handled by your development team.

To edit your content using the [!DNL Journey Optimizer] code-based experience feature, your pages or apps need to be instrumented. To do so, you must declare upfront the specific individual locations (called "[surfaces](code-based-surface.md)") where you want to insert or replace content.

>[!NOTE]
>
>Currently the content associated with a configuration can only be HTML or JSON. 

The key steps to create and deliver a code-based experience are as follows.

1. Make sure you follow the channel-specific prerequisites. [Learn more](code-based-prerequisites.md)

1. Define a [surface](code-based-surface.md#surface-definition) in your application implementation, which is basically the location where you want to add your experience.

1. Create a code-based channel configuration that references that location. [Learn how](code-based-configuration.md#create-code-based-configuration)

1. Create a journey or campaign in [!DNL Journey Optimizer] using this configuration. [Learn how](create-code-based.md#create-code-based-experience)

1. Compose an experience by specifying content for the selected configuration using the [!DNL Journey Optimizer] personalization editor. [Learn how](create-code-based.md#edit-code)

1. Test your code-based experience. [Learn how](test-code-based.md)

1. Publish it. [Learn how](publish-code-based.md)

1. Once your code-based experience journey or campaign is live, the app or page implementation that requests content for the surface must be in place for the content to be retrieved and displayed.

    >[!INFO]
    >
    >To ensure this, your app implementation team makes explicit API or SDK calls to fetch content for the surface defined in the code-based configuration, such as "Banner Text" or "Recommendations Tray 1", or non-UI-related decision points in an application, such as "search algorithm parameters". <!--In this case, the implementation team is responsible for rendering or otherwise interpreting and acting on the returned content.--> [Learn more](code-based-implementation-samples.md)

## Additional resources

* **[Create code-based experiences](create-code-based.md)** - Learn how to create and configure code-based campaigns and journeys for custom implementations.
* **[Configure code-based channel](code-based-configuration.md)** - Set up code-based experience configurations with proper surface and implementation settings.
* **[Code-based prerequisites](code-based-prerequisites.md)** - Understand the technical requirements and developer resources needed for implementation.
* **[Test code-based experiences](test-code-based.md)** - Learn how to preview and test your code-based experiences before publishing.
* **[Implementation samples](code-based-implementation-samples.md)** - Explore code examples and implementation patterns for various use cases.
* **[Code-based experiences tutorials](https://experienceleague.adobe.com/en/docs/journey-optimizer-learn/tutorials/channels/code-based-experience-channel/create-a-code-based-experience-campaign){target="_blank"}** - Explore step-by-step video tutorials on code-based features and best practices.


{{$include /help/_includes/do-not-localize/code-based/ai-augmented-get-started-code-based.md}}
