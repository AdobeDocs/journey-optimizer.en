---
title: Web channel prerequisites
description: To be able to access and author web pages in the Journey Optimizer user interface, follow the prerequisites on this page
feature: Web Channel, Channel Configuration
topic: Content Management
role: Admin
level: Experienced
exl-id: 9509fd67-6d12-4440-aad8-59690936be97
TQID: 'https://experienceleague.adobe.com/-aO8oYADaoBnly9F95vyCCR525tQkmiRMH-fgh-Up3Q'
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
subfeature_v2:
  - id: c618a0dc-1818-4c6d-9916-0d92e6796f24
    internal-label: Web channel
  - id: d056adbe-402d-4f42-9746-f3d424e598b1
    internal-label: Web SDK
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
  - id: aa2f3246-cb95-4b30-8899-fdf7d73550cc
    internal-label: Reporting
  - id: b5ce8718-c3af-4fdb-a1a9-fca32f83a87c
    internal-label: Implementation
  - id: c1579802-ddd4-4214-8a91-97b2066abe11
    internal-label: Troubleshooting
  - id: d095671a-1355-40aa-8b5f-06c33c68080b
    internal-label: Security
  - id: d3cdead0-685a-4489-9250-4bb709942f66
    internal-label: Data collection
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
  - id: e1e0219c-f879-479f-8427-888ed2a6e9c2
    internal-label: Insights
  - id: e9001ce2-5245-4a8e-8601-dd958009072f
    internal-label: Web experience
---
# Prerequisites and guardrails {#web-prerequisites}

>[!BEGINSHADEBOX]

**On this page:** Review the implementation, visual authoring, delivery, and reporting prerequisites and guardrails you must meet to access, author, deliver, and report on web experiences in Adobe Journey Optimizer.

>[!ENDSHADEBOX]

To be able to access and author web pages in the [!DNL Journey Optimizer] user interface, follow the prerequisites below: 

* To add modifications to your website, you need to have a specific implementation. [Learn more](#implementation-prerequisites)

* To access the [!DNL Journey Optimizer] web designer, you must have a specific Google Chrome browser extension installed. [Learn more](#visual-authoring-prerequisites)

* For the web experience to be delivered correctly, make sure you define the Adobe Experience Platform settings detailed [here](#delivery-prerequisites).

* To enable reporting for the web channel, you need to make sure the dataset used in your web implementation datastream is also included in your reporting configuration. [Learn more](#experiment-prerequisites)

>[!IMPORTANT]
>
>* [!DNL Journey Optimizer] web campaigns target new profiles that have not been engaged before on other channels. This increases your total [Engageable Profiles](../audience/license-usage.md) count, which may have cost implications if the contractual number of Engageable Profiles you purchased is exceeded. License metrics for each package are listed on the [Journey Optimizer Product Description](https://helpx.adobe.com/legal/product-descriptions/adobe-journey-optimizer.html){target="_blank"} page. You can check the number of Engageable Profiles in the [license usage dashboard](../audience/license-usage.md).
>
>* When targeting pseudonymous profiles (unauthenticated visitors) with your web pages, consider setting a Time-To-Live (TTL) for automatic profile deletion to manage your engageable profile count and associated costs. [Learn more](../start/guardrails.md#profile-management-inbound)

## Implementation prerequisites {#implementation-prerequisites}

Two types of implementations are supported to enable authoring and delivery of web channel campaigns on your web properties:

* Client-side only – To add modifications to your website, you need to implement the [Adobe Experience Platform Web SDK](https://experienceleague.adobe.com/docs/platform-learn/implement-web-sdk/overview.html){target="_blank"} on your website.

    >[!NOTE]
    >
    >Make sure your [Adobe Experience Platform Web SDK version](https://experienceleague.adobe.com/en/docs/experience-platform/web-sdk/release-notes){target="_blank"} is 2.16 or above.

* Hybrid mode – You can use the [AEP Edge Network Server API](https://experienceleague.adobe.com/docs/experience-platform/edge-network-server-api/data-collection/interactive-data-collection.html){target="_blank"} to request for personalization server-side; the response is provided to the Adobe Experience Platform Web SDK to render the modifications client-side. Learn more in the Adobe Experience Platform [Edge Network Server API documentation](https://experienceleague.adobe.com/docs/experience-platform/edge-network-server-api/overview.html){target="_blank"}. You can find out more about the hybrid mode and check some implementation samples in [this blog post](https://blog.developer.adobe.com/hybrid-personalization-in-the-adobe-experience-platform-web-sdk-6a1bb674bf41){target="_blank"}.

>[!NOTE]
>
>The server-side only implementation is not currently supported with the Web channel. If you have a server-side only implementation for your web pages, you can use the [Code-based experience channel](../code-based/get-started-code-based.md) instead.

<!--If the Adobe Experience Platform Web SDK is not yet implemented on the website, a message displays in the web designer suggesting that you install the Visual Editing Helper browser extension and implement the [Web SDK](https://experienceleague.adobe.com/docs/platform-learn/implement-web-sdk/overview.html){target="_blank"}.-->

## Visual authoring prerequisites {#visual-authoring-prerequisites}

>[!CONTEXTUALHELP]
>id="ajo_web_browser_extension"
>title="Build a pages matching rule"
>abstract="To access the [!DNL Journey Optimizer] web designer, you must have a specific browser extension installed: the Adobe Experience Cloud Visual Editing Helper - only available on Google Chrome or Microsoft Edge."

<!--In order to rapidly author and preview your web experiences, the Adobe Experience Cloud Visual Editing Helper browser extension for Google Chrome lets you load websites reliably within the Adobe [!DNL Journey Optimizer] web designer.-->

To be able to open, author and preview your web pages reliably into the [!DNL Journey Optimizer] web designer, you must have the [Adobe Experience Cloud Visual Editing Helper](https://chrome.google.com/webstore/detail/adobe-experience-cloud-vi/kgmjjkfjacffaebgpkpcllakjifppnca){target="_blank"} browser extension installed on your web browser.

>[!CAUTION]
>
>Google Chrome and Microsoft Edge are currently the only browsers that support authoring web pages in [!DNL Journey Optimizer].

### Install the visual editing helper extension {#install-visual-editing-helper}

To download and install the Visual Editing Helper browser extension, follow the steps below.

1. Open a new tab in your browser (Google Chrome or Microsoft Edge).

1. Go to the [Google Chrome Web Store](https://chrome.google.com/webstore/category/extensions){target="_blank"}.

1. If you are using Microsoft Edge, select **[!UICONTROL Allow extensions from other stores]** on the top banner. This will allow you to add extensions from the Chrome Web Store to Microsoft Edge.

1. Search and navigate to the [Adobe Experience Cloud Visual Editing Helper](https://chrome.google.com/webstore/detail/adobe-experience-cloud-vi/kgmjjkfjacffaebgpkpcllakjifppnca){target="_blank"} browser extension.

1. Click **[!UICONTROL Add to Chrome]** > **[!UICONTROL Add Extension]**.

    >[!NOTE]
    >
    >If you are using Microsoft Edge, this will add the extension to Edge even though the button is labelled **[!UICONTROL Add to Chrome]**.

1. Make sure the Visual Editing Helper browser extension is correctly enabled in your browser's toolbar.

    ![Visual Editing Helper extension in the Edge browser toolbar](assets/web-visual-editing-extension-edge.png)

The Adobe Experience Cloud Visual Editing Helper is now automatically enabled when a website is opened in the [!DNL Journey Optimizer] [web designer](web-visual-editor.md) to power authoring.

The extension does not have any conditional settings and handles all the settings automatically, including SameSite cookies settings.

>[!NOTE]
>
>Some websites might not open reliably in the [!DNL Journey Optimizer] web designer due to one of the following reasons:
>
> * The website has strict security policies.
> * The website is in an iframe.
> * The customer's QA or stage site is not available to the outside world (the site is internal).

### Troubleshoot website not loading {#troubleshooting}

When using the Adobe [!DNL Journey Optimizer] web designer, if you attempt to load a website that fails to load, a message displays suggesting that you install the [Visual Editing Helper browser extension](#install-visual-editing-helper).

1. Make sure the Visual Editing Helper browser extension is correctly installed.

1. If the website still behaves unexpectedly, make sure third-party cookies are allowed in your browser, otherwise the web page cannot be loaded inside the [!DNL Journey Optimizer] web designer.

For pages under authentication, if the login page fails to load, or if after trying to log in you are still not logged in:

1. Try to log in first in a new browser tab and navigate to the desired page, then copy the URL and try to open it in the [!DNL Journey Optimizer] web designer.

2. If you still cannot load your website in the [!DNL Journey Optimizer] web designer, contact Adobe Customer Care to report the problem, making sure you specify the failing URL.

## Delivery prerequisites {#delivery-prerequisites}

For the web experience to be delivered correctly, the following settings must be defined:

* In the [Adobe Experience Platform Data Collection](https://experienceleague.adobe.com/docs/experience-platform/edge/datastreams/overview.html){target="_blank"}, make sure you have a datastream defined such that under the **[!UICONTROL Adobe Experience Platform]** service you have the **[!UICONTROL Adobe Journey Optimizer]** option enabled.

    This ensures that the Journey Optimizer inbound events are correctly handled by the Adobe Experience Platform Edge. [Learn more](https://experienceleague.adobe.com/docs/experience-platform/edge/datastreams/configure.html){target="_blank"}

    ![Datastream Add Service screen with Adobe Journey Optimizer option enabled](assets/web-aep-datastream-ajo.png)

* In [Adobe Experience Platform](https://experienceleague.adobe.com/docs/experience-platform/profile/home.html){target="_blank"}, make sure you have one merge policy with the **[!UICONTROL Active-On-Edge Merge Policy]** option enabled. To do this, select a policy under the **[!UICONTROL Customer]** > **[!UICONTROL Profiles]** > **[!UICONTROL Merge Policies]** Experience Platform menu. [Learn more](https://experienceleague.adobe.com/docs/experience-platform/profile/merge-policies/ui-guide.html#configure){target="_blank"}

    This merge policy is used by [!DNL Journey Optimizer] inbound channels to correctly activate and publish inbound campaigns on the edge. [Learn more](https://experienceleague.adobe.com/docs/experience-platform/profile/merge-policies/ui-guide.html){target="_blank"}

    ![Edit merge policy screen with Active-On-Edge Merge Policy enabled](assets/web-aep-merge-policy.png)

* To troubleshoot the delivery of Journey Optimizer Web experiences, you can use the **Edge Delivery** view within **Adobe Experience Platform Assurance**. This plugin enables you to inspect request calls in detail, verify whether the expected edge calls occur as anticipated, and examine profile data, including identity maps, segment memberships, and consent settings. Additionally, you can review the activities the request qualified for and identify those it did not.

    Using the **Edge Delivery** plugin helps you gain the insights needed to understand and troubleshoot your inbound implementations effectively.

    [Learn more about Edge Delivery view](https://experienceleague.adobe.com/en/docs/experience-platform/assurance/view/edge-delivery)

## Reporting prerequisites {#experiment-prerequisites}

To enable reporting for the web channel, you need to make sure the [dataset](../data/get-started-datasets.md) used in your web implementation [datastream](https://experienceleague.adobe.com/docs/experience-platform/datastreams/overview.html){target="_blank"} is also included in your reporting configuration.

In other words, when configuring reporting, if you add a dataset that is not present in your web datastream, web data will not display in your reports.

Learn how to add datasets for reporting in [this section](../reports/reporting-configuration.md#add-datasets).

If you are **not** using the following pre-defined [field groups](https://experienceleague.adobe.com/docs/experience-platform/xdm/tutorials/create-schema-ui.html#field-group){target="_blank"} for your dataset schema: `AEP Web SDK ExperienceEvent` and `Consumer Experience Event` (as defined on [this page](https://experienceleague.adobe.com/docs/platform-learn/implement-web-sdk/initial-configuration/configure-schemas.html#add-field-groups){target="_blank"}), make sure to add the following field groups: `Experience Event - Proposition Interactions`, `Application Details`, `Commerce Details`, and `Web Details`. These are needed by [!DNL Journey Optimizer] reporting as they are tracking which campaigns and journeys each profile is participating in.

[Learn more about reporting configuration](../reports/reporting-configuration.md)

>[!NOTE]
>
>* The dataset is used read-only by the [!DNL Journey Optimizer] reporting system and does not affect data collection or data ingestion.
>* Adding the required field groups is additive only — it applies to pages where a campaign or journey is running and leaves all other tracking untouched.

## Branded domains for assets {#branded-domains-for-assets}

When authoring web experiences, if you add content coming from the [Adobe Experience Manager Assets](../integrations/assets.md) library, you must set up the subdomain that will be used to publish this content. [Learn more](web-delegated-subdomains.md)

{{$include /help/_includes/do-not-localize/web/ai-augmented-web-prerequisites.md}}
