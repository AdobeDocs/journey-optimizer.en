---
title: Code-based configuration
description: Create code-based configuration
feature: Code-based Experiences, Channel Configuration
topic: Content Management
role: Admin
level: Experienced
exl-id: 1aff2f6f-914c-4088-afd8-58bd9edfe07d
TQID: 'https://experienceleague.adobe.com/4thcFqK433YndbrbAgrzNWdP-LY00k5FSyWCqEvbg54'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: d0a62d3c-b79e-47e4-929e-40ef3cffa037
    internal-label: Communication channels
  - id: a984631b-2bae-4860-9b15-69c41a799dcb
    internal-label: APIs and SDKs
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
  - id: 1210f62b-45d9-5d36-8d8d-0f9049ffa368
    internal-label: Code-based Experiences
subfeature_v2:
  - id: f88eedcc-cf3e-46b8-9e94-0293589325f3
    internal-label: Code based channel
  - id: cf64c7f6-7428-4ae5-b158-8df9771f38f4
    internal-label: Channel configurations
  - id: 3c5473a1-8c61-58ed-83fe-e928ccbe0743
    internal-label: Channel Configuration
role_v2:
  - id: c66ffd68-0f65-42bb-aa23-b4020f12e0bd
    internal-label: Admin
level_v2:
  - id: d378ca77-2da1-4f39-ad92-1917fe974a38
    internal-label: Experienced
topic_v2:
  - id: b5ce8718-c3af-4fdb-a1a9-fca32f83a87c
    internal-label: Implementation
  - id: c1579802-ddd4-4214-8a91-97b2066abe11
    internal-label: Troubleshooting
  - id: f4e6943a-c91a-4134-a2c7-f4f20cfff2f0
    internal-label: Privacy
---
# Configure your code-based experience {#code-based-configuration}

>[!BEGINSHADEBOX]

**On this page:** Learn how to create a code-based experience channel configuration that defines the surface, platform, and location where your content is delivered and consumed inside your application or web page.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_code_based_surface"
>title="Define a code-based experience configuration"
>abstract="A code-based configuration defines the path and location inside your application, uniquely identified by an URI in the application implementation, where the content will be delivered and consumed."

Before [building your experience](create-code-based.md), you need to create a code-based experience configuration in which you define where the content will be delivered and consumed inside your application.

A code-based experience configuration must reference the surface, which is basically the location where you want to render your changes. According to the selected platform, you need to enter a location/path, or the full surface URI. [Learn more](code-based-surface.md)

>[!NOTE]
>
>When you have multiple code-based experience actions using the same channel configuration (and thus running on the same surface), the campaign or journey's **[!UICONTROL Priority score]** determines what is delivered to the end-user if they qualify for more than one action. [Learn more on priority scores](../conflict-prioritization/priority-scores.md)

## Create a code-based experience configuration {#create-code-based-configuration}

>[!CONTEXTUALHELP]
>id="ajo_admin_location"
>title="Indicate the specific location inside your page or app"
>abstract="This field specifies the exact destination inside a page or within the app you want users to access. It can be a particular section inside a web page, or a page deep within the app's navigation structure."

>[!CONTEXTUALHELP]
>id="ajo_admin_default_mobile_url"
>title="Define a URL for content creation and preview"
>abstract="This field ensures that the pages generated or matched by the rule have a designated URL, essential for both creating and previewing content effectively."

To create a code-based experience channel configuration, follow these steps:

1. Access the **[!UICONTROL Channels]** > **[!UICONTROL General settings]** > **[!UICONTROL Channel configurations]** menu, then click **[!UICONTROL Create channel configuration]**.

    ![Channel configurations page with the Create channel configuration button](assets/code_config_1.png)

1. Enter a name and a description (optional) for the configuration.

    >[!NOTE]
    >
    > Names must begin with a letter (A-Z). They can only contain alpha-numeric characters. You can also use underscore `_`, dot `.` and hyphen `-` characters.

1. To assign custom or core data usage labels to the configuration, you can select **[!UICONTROL Manage access]**. [Learn more about Object Level Access Control (OLAC)](../administration/object-based-access.md)

1. Select **[!UICONTROL Marketing action]**(s) to associate consent policies to the messages using this configuration. All consent policies associated with the marketing action are leveraged in order to respect the preferences of your customers. [Learn more](../action/consent.md#surface-marketing-actions)

1. Select the **Code-based experience** channel.

    ![Create channel configuration page with Code-based experience selected](assets/code_config_2.png)

1. Select the platform for which the code-based experience will be applied:

   * [Web](#web)
   * [iOS and/or Android](#mobile)
   * [Other](#other)

   >[!NOTE]
   >
   >You can select several platforms. When choosing multiple platforms, the content is delivered to all the selected pages or apps.

1. Choose the format expected by the application for this particular location. This will be used when authoring the code-based experience in campaigns and journeys.

    ![Content format selection in the Code-based experience settings](assets/code_config_4.png)

1. Click **[!UICONTROL Submit]** to save your changes.

You can now select this configuration when [creating a code-based experience](create-code-based.md) in your campaigns and journeys.

>[!NOTE]
>
>Your app implementation team is responsible for making explicit API or SDK calls to fetch content for the surfaces defined in the selected code-based experience configuration. Learn more about the different customer implementations in [this section](code-based-implementation-samples.md).

### Web platforms {#web}

>[!CONTEXTUALHELP]
>id="ajo_admin_default_web_url"
>title="Define a URL for content authoring and preview"
>abstract="This field ensures that the pages generated or matched by the rule have a designated URL, essential for both creating and previewing content effectively."

To define the code-based experience configuration settings for web platforms, follow the steps below.

1. Select one of the following options:

   * **[!UICONTROL Single page]** - If you want to apply the changes to a single page exclusively, enter a **[!UICONTROL Page URL]**.

      ![Web section of the Code-based experience settings with Single page selected](assets/code_config_single_page.png)

   * **[!UICONTROL Pages matching rule]** - To target multiple URLs matching the same rule, build one or more rules. [Learn more](../web/web-configuration.md#web-page-matching-rule)

       <!--This could be used to apply changes universally across a website, such as updating a hero banner across all pages or adding a top image to display on every product page.-->

       For example, if you want to edit elements that are displayed on all the women product pages of your Luma website, select **[!UICONTROL Domain]** > **[!UICONTROL Starts with]** > `luma` and **[!UICONTROL Page]** > **[!UICONTROL Contains]** > `women`.

       ![Pages matching rule option with a domain and path rule in the Web settings](assets/code_config_matching_rules.png)

1. The following applies for the preview URL:

    * If a single page URL is entered, that URL will be used for the preview - no need to enter another URL.
    * If a [pages matching rule](../web/web-configuration.md#web-page-matching-rule) is selected, you must enter a **[!UICONTROL Default authoring and preview URL]** that will be used to preview the experience in a browser. [Learn more](test-code-based.md#preview-on-device)

        ![Default authoring and preview URL field below the pages matching rule](assets/code_config_matching_rules_preview.png)

1. The **[!UICONTROL Location on page]** field specifies the exact destination inside the page you want users to access. It can be a particular section on a page within the site's navigation structure, such as 'hero-banner' or 'product-rail'.

    >[!CAUTION]
    >
    >The string or path entered in this field must match the one declared in your app or page implementation. This ensures that the content is delivered to the desired location inside the specified app or page. [Learn more](code-based-surface.md#uri-composition)

    ![Location on page field in the Web section of the settings](assets/code_config_location_on_page.png)

### Mobile platforms (iOS and Android) {#mobile}

>[!CONTEXTUALHELP]
>id="ajo_admin_app_id"
>title="Provide your app ID"
>abstract="Enter the app ID for accurate identification and configuration within the application's operational environment, ensuring seamless integration and functionality."

>[!CONTEXTUALHELP]
>id="ajo_admin_mobile_url_preview"
>title="Enter the URL for previewing content"
>abstract="This field is essential for enabling the simulation and preview of your content directly on your device within your application."

To define the code-based experience configuration settings for mobile platforms, follow the steps below.

1. Enter your **[!UICONTROL App id]**. This allows for accurate identification and configuration within the app's operational environment, and ensures seamless integration and functionality.
    
1. Provide the **[!UICONTROL Location or path inside the app]**. This field specifies the exact destination within the app you want users to access. It can be a particular section or page deep within the app's navigation structure, such as 'hero-banner' or 'product-rail'.

    ![iOS and Android sections of the Code-based experience settings](assets/code_config_3.png)

1. Fill in the **[!UICONTROL Preview URL]** field to enable on-device previews. This URL informs the preview service of the specific URL to use when triggering preview on device. [Learn more](test-code-based.md#preview-on-device)

   The preview URL is a deep link configured by the app developer within your app. This ensures that any URLs matching the deep link scheme will open within the app instead of in a mobile web browser. Contact your app developer to obtain the deep link scheme configured for your app.

    +++  The following resources can assist you in configuring deep links for your app implementation

    * For Android:

        * [Create Deep Links to App Context](https://developer.android.com/training/app-links/deep-linking)

    * For iOS: 

        * [Defining a Custom URL Scheme for Your App](https://developer.apple.com/documentation/xcode/defining-a-custom-url-scheme-for-your-app)

        * [Supporting Universal Links in Your App](https://developer.apple.com/documentation/xcode/supporting-universal-links-in-your-app)

    +++

    >[!NOTE]
    >
    >If you encounter issues while previewing the experience, please refer to [this documentation](https://experienceleague.adobe.com/en/docs/experience-platform/assurance/troubleshooting#app-does-not-open-link).

### Other platforms {#other}

To define the code-based experience configuration settings for other platforms (such as video consoles, TV connected devices, smart TVs, kiosks, ATMs, voice assistants, IoT devices, etc.), follow the steps below.

1. Select **[!UICONTROL Other]** as the platform if your implementation is not for Web, iOS or Android, or if you need to target specific URIs.

1. Enter the **[!UICONTROL Surface URI]**. A surface URI is a unique identifier corresponding to the entity where you want to deliver your experience. [Learn more](code-based-surface.md#surface-uri)

    ![Other platform settings with the Surface URI field](assets/code_config_5.png)

    >[!CAUTION]
    >
    >Make sure you enter a surface URI that matches the one used in your own implementation. Otherwise, the changes cannot be delivered. [Learn more](code-based-surface.md#uri-composition)

1. **[!UICONTROL Add another surface URI]** if needed. You can add up to 10 URIs.

   >[!NOTE]
   >
   >When adding multiple URIs, the content is delivered to all the listed components.

{{$include /help/_includes/do-not-localize/code-based/ai-augmented-code-based-configuration.md}}
