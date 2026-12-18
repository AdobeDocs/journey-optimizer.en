---
solution: Journey Optimizer
product: journey optimizer
title: Configure AEM Repository Settings
description: Learn how admins configure AEM repositories, custom domains, authenticated publish, and author-only Content Fragment access in Journey Optimizer.
feature: Integrations
topic: Administration
role: Admin
level: Experienced
keywords: AEM, Content Fragments, administration, repository, authentication, author, publish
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
  - id: c66ffd68-0f65-42bb-aa23-b4020f12e0bd
    internal-label: Admin
level_v2:
  - id: d378ca77-2da1-4f39-ad92-1917fe974a38
    internal-label: Experienced
---
# Configure Adobe Experience Manager repository access {#aem-admin-settings}


>[!BEGINSHADEBOX]

**On this page:** Learn how administrators connect a sandbox to an Adobe Experience Manager repository, setting author-only or publish access, custom domains, and authentication, so marketers can use AEM Content Fragments in their journeys and campaigns.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_admin_aem_content_fragment_configuration"
>title="Adobe Experience Manager Configuration"
>abstract="Connect a sandbox to an Adobe Experience Manager repository by setting author-only or publish access, custom domains, and authentication, so marketers can use Adobe Experience Manager Content Fragments in their journeys and campaigns."

>[!CONTEXTUALHELP]
>id="ajo_admin_aem_configure_instance"
>title="Instance Configuration"
>abstract="Select the appropriate instance configuration type for your setup. </br>Author only setup: Use content fragments from the AEM author instance. Publish instance configuration and live updates are not supported.</br>Publish instance setup: Configure publish instance settings. Optionally enable **Send token to publish instance** to provide Service Credentials for authentication."

>[!CONTEXTUALHELP]
>id="ajo_admin_aem_send_token"
>title="Send token to publish instance"
>abstract="When enabled, service credentials are sent to authenticate requests to the publish instance. Enter a valid service credential JSON below."

>[!CONTEXTUALHELP]
>id="ajo_admin_aem_service_credential"
>title="Paste Service Credential JSON"
>abstract="Paste your Adobe Experience Manager service credential JSON. It will be automatically formatted and validated."
>additional-url="https://experienceleague.adobe.com/en/docs/experience-manager-learn/getting-started-with-aem-headless/authentication/service-credentials#create-a-technical-account"

>[!CONTEXTUALHELP]
>id="ajo_admin_aem_custom_domain"
>title="Custom domain"
>abstract="Optional. Provide a custom domain if `your-publish-instance.adobeaemcloud.com` is blocked from fetching content for your organization."

Adobe Journey Optimizer integrates with **[!DNL Adobe Experience Manager as a Cloud Service]** and **[!DNL Adobe Experience Manager Managed Service]** so you can use **Content Fragments** in Journeys and Campaigns. **Content Fragments** are read from the Adobe Experience Manager publish repository by default. Administrators can switch to author-only or adjust publish access in the **[!UICONTROL AEM Integration]** menu.

➡️ When the repository is configured, continue with [Work with Experience Manager Content Fragments](../integrations/aem-fragments.md) for authoring and selection tasks in Journey Optimizer.

## Configure repositories {#configure-ui}

>[!NOTE]
>
> **[!UICONTROL AEM Integration]** saves repository settings **per sandbox**. Each sandbox keeps its own integrations and they do not apply across sandboxes.
  
Journey Optimizer stores one integration per organization, sandbox, and Adobe Experience Manager repository. If you save a new integration for that same combination, it replaces the previous settings. Only the latest configuration is kept.

➡️ [Discover this feature for Adobe Experience Manager Managed Service in video](#video)

To configure your repository:

1. Access **[!UICONTROL Administration]** > **[!UICONTROL Channels]** > **[!UICONTROL AEM Integration]**.

1. Click **[!UICONTROL Create configuration]**.

   ![Create configuration button on the AEM Integration page](assets/aem-admin-settings-1.png)

1. Choose a configuration method:

    * For **[!DNL Adobe Experience Manager Managed Services]** repository, enter a repository hostname ending with `adobecqms.net` in the **[!UICONTROL AMS repository hostname]** field.

        ![AMS repository hostname field with AEM Managed Service repository selected](assets/aem-admin-settings-6.png)

    * If you use **[!DNL Adobe Experience Manager as a Cloud Service]**, choose which repository to configure and click **[!UICONTROL Next]**.

        Additionally, you can click **[!UICONTROL View]** to access this repository.

        >[!IMPORTANT]
        >
        >Saving a new configuration for the same organization, sandbox, and repository **replaces** the default configuration, i.e. **publish** repository. 

        ![Create Configuration screen with AEM Cloud Service repository selected](assets/aem-admin-settings-2.png)

1. Enter a **[!UICONTROL Name]** and **[!UICONTROL Description]**.

1. Choose your setup in the drop-down below:

    +++ Author only setup

    Select **[!UICONTROL Author only setup]** when Journey Optimizer should read Content Fragments from the Adobe Experience Manager **author** environment only. Replication from author to publish and live publish updates are not supported.

    ![Configure instance section with Author only setup selected](assets/aem-admin-settings-3.png)

    +++

    </br>

    +++ Publish instance setup

    By default, every **[!DNL Adobe Experience Manager as a Cloud Service]** repository is configured to use the **publish** instance. You can continue to the Content Fragment test step without changing these settings.

    If your publish instance is **authenticated**, or you must use a custom publish domain, follow the steps below.

    1. Select **[!UICONTROL Publish instance setup]** to turn on publish instance settings.

        ![Configure instance section with Publish instance setup selected](assets/aem-admin-settings-4.png)

    1. Enable **[!UICONTROL Send token to publish instance]** so service credentials are included with requests to the publish instance.

    1. Paste a valid **[!UICONTROL Service Credential JSON]** for authentication.

    1. Optionally provide a custom domain if your organization cannot reach the default AEM publish host (`publish-XX-XX.adobeaemcloud.com`) to fetch content.

        ![Custom domain field in the Publish instance setup section](assets/aem-admin-settings-5.png)

    +++

1. After you finish the instance setup, pick a Content Fragment to confirm that the integration works.

    ![Select fragment to validate configuration field with its button](assets/aem-admin-settings-7.png)

1. In the **Content Advisor** window, select the fragment you want to test, then click **[!UICONTROL Select]**.

1. Click **[!UICONTROL Save]**.

1. When you save with a test Content Fragment selected, validation runs automatically. If validation fails, an error list is displayed so you can fix the configuration.

    ![AEM Config Invalid dialog with validation errors after saving](assets/aem-admin-settings-8.png)

1. To edit or disable this repository integration, access your previously created configuration from the **[!UICONTROL AEM Integration]** menu.

When you save this configuration, Journey Optimizer stores it for that repository in the current sandbox. You can then use that repository and its settings when browsing and selecting content in the **Content Advisor** selector.

## How-to video {#video}

Learn how administrators configure Adobe Experience Manager Managed Services repository settings in Journey Optimizer so marketers can use Content Fragments in journeys and campaigns.

>[!VIDEO](https://video.tv.adobe.com/v/3492529?quality=12)

{{$include /help/_includes/do-not-localize/integrations/ai-augmented-aem-admin-settings.md}}
