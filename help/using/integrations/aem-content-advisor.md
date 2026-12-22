---
solution: Journey Optimizer
product: journey optimizer
title: Access Adobe Experience Manager Content Advisor
description: Learn how to access and use Adobe Experience Manager Content Advisor to discover assets and content fragments using AI-powered semantic search in Adobe Journey Optimizer.
role: User
level: Beginner, Intermediate
exl-id: 842d69e3-be7f-4a81-8161-6c6ecd571f95
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: fe96aceb-8194-4a8a-a6b0-75302d02804d
    internal-label: Integrations
subfeature_v2:
  - id: c7dc31c0-c4f7-42a7-8cf5-a8c5aeb0de74
    internal-label: Experience Manager Assets integration
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
---
# Work with Adobe Experience Manager Content Advisor {#aem-content-advisor}

>[!BEGINSHADEBOX]

**On this page:** Learn how to access and use Adobe Experience Manager Content Advisor to discover assets, dynamic media, and Content Fragments through AI-powered semantic search directly in Journey Optimizer authoring workflows.

>[!ENDSHADEBOX]

Adobe Experience Manager Content Advisor replaces deterministic discovery with standardized intent-driven discovery from a unified surface. It enables unified, AI-powered discovery of Assets, Dynamic media and Content Fragments directly within Journey Optimizer authoring workflows, improving marketer productivity and campaign efficiency.

➡️ [Learn more about Adobe Experience Manager Content Advisor in Adobe Experience Manager documentation](https://experienceleague.adobe.com/docs/experience-manager-cloud-service/content/assets/content-advisor/integrate-adobe-non-adobe-applications)

## Available capabilities

### For Assets {#asset-features}

Adobe Experience Manager Content Advisor provides the following asset capabilities:

+++ AI semantic search

Search for assets using natural language instead of exact keywords or file names. Describe what you need in plain language, for example, "coffee in the mountains", and the AI surfaces contextually relevant assets based on meaning and content, not just text matches. Multi-lingual search is also supported, so you can query in your preferred language and still find the right assets regardless of the language in which they were tagged or named.

![AI semantic search results for a natural language query in Content Advisor](assets/content-advisor-2.png){zoomable="yes"}

+++

+++ Recent search history

Access your recent searches to quickly reuse keywords and contexts. This saves time when working on similar campaigns or when you need to refine previous searches.

![Recent searches list under the Content Advisor search field](assets/content-advisor-4.png){zoomable="yes"}

+++ 

+++ Upload brief

Upload a marketing brief document to automatically surface assets that align with your campaign context. The AI analyzes your brief and suggests relevant assets based on the content and requirements described in the document.

![Upload brief button in the Content Advisor search field](assets/content-advisor-5.png){zoomable="yes"}

+++

+++ Asset information panel

View detailed metadata and properties for any asset using the **Info** icon. This includes asset dimensions, file size, creation date, tags, and other relevant information to help you make informed decisions.

![Info icon and Quick details panel of an asset in Content Advisor](assets/content-advisor-6.png){zoomable="yes"}

+++

+++ Cross-organization repository access

Discover and select assets from repositories across organizations to which you have access. This capability allows you to browse and use assets stored in repositories belonging to different organizations, providing broader access to your available asset library without leaving the Journey Optimizer authoring workflow.

+++

+++ Dynamic Media panel

Access dynamic renditions, smart crops, and on-the-fly modifications based on repository configuration.

![Dynamic Media tab in the Quick details panel of Content Advisor](assets/content-advisor-1.png){zoomable="yes"}

The Dynamic Media panel provides access to dynamic renditions, smart crops, and on-the-fly modifications. You can enter modifiers directly in the panel to create custom renditions.

**Availability**

Dynamic Media availability depends on your repository configuration:

* **Scene7**: Available for published assets (except Video and PDF). [Learn more on Dynamic Media Scene7 modifiers](https://experienceleague.adobe.com/docs/dynamic-media-developer-resources/image-serving-api/image-serving-api/http-protocol-reference/command-reference/r-is-http-modifiers.html){target="_blank"}

* **OpenAPI**: Available for approved assets (except Video). [Learn more on Dynamic Media with OpenAPI modifiers](https://experienceleague.adobe.com/docs/experience-manager-cloud-service/content/assets/dynamicmedia/image-profiles.html){target="_blank"}

* **Both Scene7 and OpenAPI**: Available when both configurations exist and the asset meets the criteria.

**Stack selection**

The buttons you see depend on your repository configuration:

* **Scene7 button only**: Repository has Scene7 configuration and asset is published to Dynamic Media.
* **OpenAPI button only**: Repository has OpenAPI configuration and asset is approved.
* **Both buttons**: Repository has both configurations and asset is both published and approved.
+++

### For Content Fragment {#content-fragment-features}

Adobe Experience Manager Content Advisor provides the following Content Fragment features:

+++ Template view listing 

Switch between thumbnail and table views to browse Content Fragments in the format that works best for your workflow. Thumbnail view provides visual context, while table view shows detailed information in a structured format.

![Thumbnail and table view buttons for Content Fragments in Content Advisor](assets/content-advisor-7.png){zoomable="yes"}

+++

+++ Info panel 

Click the **[!UICONTROL Info]** icon to open a right panel displaying fragment variations, properties, and **[!UICONTROL Referenced By]** details. The **[!UICONTROL Referenced By]** section shows all Adobe Experience Manager entities where the fragment is used, with links to view these references directly in Adobe Experience Manager.

![Info icon and Quick Details panel of a Content Fragment in Content Advisor](assets/content-advisor-8.png){zoomable="yes"}

+++

+++ Open in Adobe Experience Manager

Quickly open any Content Fragment directly in Adobe Experience Manager for editing using the icon next to the title. This seamless integration lets you switch between Journey Optimizer and Adobe Experience Manager without losing context.

![Open in Adobe Experience Manager icon next to the fragment title](assets/content-advisor-9.png){zoomable="yes"}

+++

+++ JSON preview

Preview the JSON structure of Content Fragments in a clean, organized tabular format. This helps you understand the fragment's data structure and verify content before using it in your campaigns.

![JSON preview of a Content Fragment in tabular format in Content Advisor](assets/content-advisor-10.png){zoomable="yes"}

+++

## Access Adobe Experience Manager content advisor {#access}

To access Adobe Experience Manager Content Advisor in Journey Optimizer, follow these steps:

1. Create a campaign in Adobe Journey Optimizer and add a channel action, for example Email.

1. Click **[!UICONTROL Edit Content]**, then click **[!UICONTROL Edit Email Body]** to open the content editor.

1. Drag and drop an HTML or Text component into your email content.

1. Hover over the component and click **[!UICONTROL Show the source code]** (for HTML components) or **[!UICONTROL Add Personalization]** (for Text components).

1. In the Personalization Editor, choose your content entry point:

    * To add an asset, click **[!UICONTROL Assets]** then **[!UICONTROL Open AEM Content Advisor]**.

        ![Assets panel with Open AEM Content Advisor button in the Edit HTML dialog](assets/content-advisor-11.png){zoomable="yes"}

    * To add an Adobe Experience Manager Content Fragment, click **[!UICONTROL AEM Content Fragment]** then **[!UICONTROL Open AEM Content Advisor]**.

        ![AEM content fragment panel with Open AEM Content Advisor button](assets/content-advisor-12.png){zoomable="yes"}

1. Select your Adobe Experience Manager repository.

    ![Repository dropdown in Content Advisor listing AEM repositories](assets/content-advisor-13.png){zoomable="yes"}

1. Browse and select the asset or content fragment you want to use, then insert it into your content.

{{$include /help/_includes/do-not-localize/integrations/ai-augmented-aem-content-advisor.md}}
