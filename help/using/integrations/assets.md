---
solution: Journey Optimizer
product: journey optimizer
title: Use Assets in Journey Optimizer
description: Get Started with Experience Manager Assets
feature: Assets, Integrations
topic: Content Management, Integrations
role: User
level: Beginner
keywords: assets, experience manager, integration
exl-id: d4fde14b-e2da-40bf-a387-ee9f2f7ff204
TQID: 'https://experienceleague.adobe.com/Sy-GvPP4hQgCvYvwJX6mEodMLIuCmHsd4utqI33SjJ4'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: fe96aceb-8194-4a8a-a6b0-75302d02804d
    internal-label: Integrations
  - id: dc22c819-3f29-4e91-8b7d-5c6719831141
    internal-label: Content management
subfeature_v2:
  - id: c7dc31c0-c4f7-42a7-8cf5-a8c5aeb0de74
    internal-label: Experience Manager Assets integration
  - id: 76ce9c27-4cb0-5f07-ad92-959506fdee70
    internal-label: Assets
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
topic_v2:
  - id: bbbea26f-9621-49eb-9ab8-e06fb3bbce8c
    internal-label: Artificial intelligence
  - id: d095671a-1355-40aa-8b5f-06c33c68080b
    internal-label: Security
  - id: da3860b0-d637-47df-bef0-273751180266
    internal-label: Digital asset management
  - id: eb30f47f-d87a-400f-8f78-63ce7979ff56
    internal-label: Machine learning
---
# Create and manage assets with [!DNL Experience Manager Assets]{#experience-manager-assets}

>[!BEGINSHADEBOX]

**On this page:** Learn how to use Experience Manager Assets in Adobe Journey Optimizer to store, manage, and insert digital assets into your email content.

>[!ENDSHADEBOX]

>[!BEGINSHADEBOX]

The existing **Asset Selector** and **Content Fragment selector** experiences in Adobe Journey Optimizer workflows are being replaced by **Content Advisor**. Content Advisor provides an AI-powered, unified interface for discovering and selecting Assets, Content Fragments, and Dynamic Media directly within your AJO authoring workflows. Existing integrations will continue to work during the transition period.

>[!ENDSHADEBOX]

## Get started with [!DNL Experience Manager Assets] {#get-started-assets}

Bring marketing and creative workflows together using **[!DNL Adobe Experience Manager Assets]**. Natively integrated with **[!DNL Adobe Journey Optimizer]**, access **[!DNL Assets Essentials]** or **[!DNL Assets as a Cloud Service]** to store, manage, discover and distribute digital assets. It provides a single, centralized repository of assets that you can use to populate your messages.

**[!DNL Adobe Experience Manager Assets]** offers two collaborative and centralized asset workspaces that extend your creative system and unify digital assets for experience delivery: 

* **[!DNL Assets as a Cloud Service]**: Adobe Experience Manager Assets as a Cloud Service offers an easy-to-use cloud solution for efficient Digital Asset Management and Dynamic Media operations. It seamlessly incorporates advanced features, including Artificial Intelligence and Machine Learning.

    Learn more in [Adobe Experience Manager as a Cloud Service documentation](https://experienceleague.adobe.com/docs/experience-manager-cloud-service/content/assets/overview.html){target="_blank"}.

* **[!DNL Assets Essentials]**: Experience Manager Assets Essentials is Assets as a Cloud Service lightweight solution for unified asset management and collaboration. With a modern, simplified interface, it empowers creative and marketing teams to effortlessly store, discover, and distribute digital assets.

    Learn more in [Adobe Experience Manager Assets Essentials documentation](https://experienceleague.adobe.com/docs/experience-manager-assets-essentials/help/introduction.html){target="_blank"}.

Depending on your contract, **[!DNL Adobe Experience Manager Assets Essentials]** or **[!DNL Adobe Experience Manager Assets as a Cloud Service]** can be accessed directly from **[!DNL Adobe Journey Optimizer]** through the left menu **[!UICONTROL Assets]** section. You can also access assets and folders when [designing an email content](../email/get-started-email-design.md).

## Prerequisites{#assets-prerequisites}

>[!BEGINTABS]

>[!TAB Adobe Experience Manager Assets Essentials]

Before using [!DNL Adobe Experience Manager Assets Essentials], you must add users to the **Assets Essentials Consumer Users** or/and **Assets Essentials Users** Product profiles. Read more in [Assets Essentials documentation](https://experienceleague.adobe.com/docs/experience-manager-assets-essentials/help/get-started-admins/deploy-administer.html#add-user-groups){target="_blank"}.

>[!NOTE]
>For Journey Optimizer products obtained before January 6, 2022, you must deploy **[!DNL Adobe Experience Manager Assets Essentials]** for your organization. Learn more in the [Deploy Assets Essentials](https://experienceleague.adobe.com/docs/experience-manager-assets-essentials/help/deploy-administer.html){target="_blank"} section.

>[!TAB Adobe Experience Manager Assets as a Cloud Service]

Before using **[!DNL Adobe Experience Manager Assets as a Cloud Service]**, you must add users to Assets Cloud Services. Read more in [Adobe Experience Manager Assets as a Cloud Service](https://experienceleague.adobe.com/docs/experience-manager-cloud-service/content/security/ims-support.html).

>[!ENDTABS]

## Upload and insert assets{#add-asset}

To import files to **[!DNL Assets Essentials]** or **[!DNL Assets as a Cloud Service]**, you first need to browse or create the folder they will be stored into. You will then be able to insert them to your email content.

1. From [!DNL Adobe Journey Optimizer] home page, select the **[!UICONTROL Assets]** tab under the **[!UICONTROL Content management]** menu to access **[!DNL Assets Essentials]** or **[!DNL Assets as a Cloud Service]**.

    ![Assets option under Content management in the Journey Optimizer menu](assets/media_library_1.png)

1. Choose the repository for your Assets in Journey Optimizer. You can opt for either an **[!DNL Assets Essentials]** or **[!DNL Assets as a Cloud Service]** repository, provided you own this solution.

    ![Select Repository screen with a Select button for each Assets repository](assets/media_library_4.png)

    +++ Learn how to switch Assets repository.

    To change your Assets repository, select the Account icon in the upper right and click **[!UICONTROL Select Repository]**. 

    ![Select Repository option in the account menu of the Assets page](assets/media_library_3.png)

    +++

  If your selected repository restricts incoming requests by source IP, complete the [network access setup](#assets-network-access) before browsing folders or uploading assets. Otherwise, continue to [browse folders and upload assets](#browse-upload-assets).

## Allow access from Journey Optimizer {#assets-network-access}

>[!AVAILABILITY]
>
>This capability is currently in Limited Availability. To gain access, contact your Adobe representative. 

>[!IMPORTANT]
>
>Use the region that hosts your **Journey Optimizer instance**, not the region that hosts your Adobe Experience Manager repository. If the same Adobe Experience Manager endpoint is accessed by Journey Optimizer instances in multiple regions, allowlist every applicable Journey Optimizer regional value.

You need the regional egress values only when **all of the following are true**:

* You use an Adobe Experience Manager Assets repository from Journey Optimizer.
* The Adobe Experience Manager endpoint restricts inbound traffic by source IP through a firewall, web application firewall (WAF), or IP allowlist.
* Adobe has enabled the Adobe Experience Manager asset egress route for the relevant IMS organization or sandbox.

**No action is required** when the Adobe Experience Manager endpoint is reachable without a source-IP restriction.

| Journey Optimizer region | Source IP address or range to allowlist | Availability |
| --- | --- | --- |
| AUS5 | `20.248.239.95` | Regional egress proxy available |
| CAN2 | `20.175.143.15` | Regional egress proxy available |
| CHE2 | Not currently available | Contact Adobe Customer Care before proceeding. |
| GBR9 | Not currently available | Contact Adobe Customer Care before proceeding. |
| IND2 | `4.213.114.171` | Regional egress proxy available |
| NLD2 | `20.103.167.103` | Regional egress proxy available |
| VA6 | `66.117.18.0/24` | Regional Adobe range; the egress proxy is not used. Confirm with Adobe before changing the allowlist. |
| VA7 | `20.88.123.53` | Regional egress proxy available |

To set up access:

1. Identify the region that hosts your Journey Optimizer instance.

1. Contact Adobe Customer Care through [Experience League Support](https://experienceleague.adobe.com/home#support){target="_blank"} to obtain the applicable regional address or range and confirm or enable regional egress routing for your IMS organization and sandbox. Adding an allowlist entry alone does not enable this routing.

    When contacting Adobe Customer Care, include:

    * IMS Organization ID
    * Sandbox name
    * Journey Optimizer region
    * AEM host name
    * For an access failure, the approximate failure time with time zone and the HTTP status or error shown in Journey Optimizer

1. Ask your network or Adobe Experience Manager administrator to allow the confirmed regional value on the AEM endpoint.

1. In Journey Optimizer, open the Adobe Experience Manager Assets repository and verify that you can browse an asset and add it to content.

**Troubleshoot access to an IP-restricted repository**

If assets fail to load from an IP-restricted Adobe Experience Manager Assets repository, or a request returns an HTTP 403 response:

* Confirm that the allowlisted value matches the **Journey Optimizer region**, not the Adobe Experience Manager Assets repository region.
* Confirm that the allowlist rule applies to the exact Adobe Experience Manager Assets host used by the repository.
* Confirm with Adobe Customer Care that regional egress routing is enabled for the correct IMS organization and sandbox.
* If assets still fail to load, record the error message, Adobe Experience Manager Assets host name, sandbox name, and the time of the failure, including the time zone. Include these details when submitting a support ticket.

>[!CAUTION]
>
>Keep existing allowlist entries until Adobe confirms that all relevant traffic for your organization and sandbox uses the regional egress path.

## Browse folders and upload assets {#browse-upload-assets}

To browse your asset folders and upload files, follow these steps:

1. Double-click a folder from the central section or from the tree view to open it.

    You can also click **[!UICONTROL Create folder]** to create a new folder.

    ![Create Folder button at the top right of the Assets page](assets/media_library_8.png)

1. Once in the selected or created folder, click **[!UICONTROL Add Assets]** to upload a new asset to your folder.

    ![Add Assets button at the top right of an empty Assets folder](assets/media_library_2.png)

1. From the **[!UICONTROL Upload files]**, click **[!UICONTROL Browse]** and choose if you want to **[!UICONTROL Browse files]** or **[!UICONTROL Browse folders]**.

1. Select the file you want to upload. When done, click **[!UICONTROL Upload]**. To learn more about how to manage your assets, refer to this [page](https://experienceleague.adobe.com/docs/experience-manager-assets-essentials/help/manage-organize.html).

1. To further edit your assets with Adobe Photoshop Express, double-click the assets. Then, from the right-hand menu, select the **[!UICONTROL Edit mode]** icon. [Learn more](https://experienceleague.adobe.com/docs/experience-manager-assets-essentials/help/edit-images.html){target="_blank"}.

    ![Edit Image button in the right-hand menu of an open asset](assets/media_library_12.png)

1. From [!DNL Adobe Journey Optimizer], select the **[!UICONTROL Asset picker]** menu from the left pane of the Email Designer.

    ![Asset picker menu in the left pane of the Email Designer](assets/media_library_5.png)

1. Select your previously created **[!UICONTROL Assets]** folder. You can also search for your asset or your folder in the search bar.

1. Drag and drop your asset in your email content.

    ![Asset dragged from the Asset picker into the email content](assets/media_library_6.png)

1. You can further customize your assets such as adding an external link or a text using the **[!UICONTROL Settings]** and **[!UICONTROL Styles]** tabs. [Learn more about components settings](../email/content-components.md)

    ![Image component settings in the right pane of the Email Designer](assets/media_library_13.png)

## Frequently asked questions {#faq-assets}

You will find below Frequently Asked Questions about Adobe Experience Manager Assets.

Need more details? Use the feedback options at the bottom of this page to raise your question, or connect with [Adobe Journey Optimizer community](https://experienceleaguecommunities.adobe.com/t5/adobe-journey-optimizer/ct-p/journey-optimizer?profile.language=en){target="_blank"}.

+++ Can I continue using the Assets Essentials bundled repository within Journey Optimizer?

If you are provisioned on **[!DNL Adobe Experience Manager Assets as a Cloud Service]**, you have access to both **[!DNL Adobe Experience Manager Assets Essentials]** and **[!DNL Adobe Experience Manager Assets as a Cloud Service]** repositories if the user has the right permissions. These repositories are separate and not in sync. A user in Journey Optimizer will be able to see both of those repositories, including other environments that they are entitled to such as Stage, Dev, etc., and should be able to seamlessly switch between them with the repository selector.

+++

+++ How are assets managed? Are changes in Assets as a Cloud Service reflected in Journey Optimizer?

**[!DNL Adobe Experience Manager Assets as a Cloud Service]** integrates with Journey Optimizer similarly to **[!DNL Adobe Experience Manager Assets Essentials]**. When modifications are made to assets, a binary copy is generated. Note that updates in **[!DNL Assets as a Cloud Service]** do not automatically propagate to live email campaigns. Any changes must be manually re-selected in the Email Designer to ensure synchronization between the assets and the ongoing email campaigns.

+++

+++ Can I use Dynamic Media URLs while authoring emails in Journey Optimizer?

Yes, you can use Dynamic Media URLs within Journey Optimizer email authoring. Simply paste the URLs, instead of selecting from the Asset Selector.

+++

+++ Can a Journey Optimizer user make changes to the Adobe Experience Manager Assets as a Cloud Service repository from Journey Optimizer interface?

As long as the Journey Optimizer user is an entitled **[!DNL Adobe Experience Manager Assets as a Cloud Service]** standard user and has the Edit permission on the repository, the user is able to make edits to the **[!DNL Adobe Experience Manager Assets as a Cloud Service]** repository.

+++

+++ Why do images sometimes fail to load in emails sent from Journey Optimizer?

If assets (such as images) are managed via Adobe Experience Manager and used in Journey Optimizer, they are subject to an asset lifecycle policy with a Time-To-Live (TTL). After the TTL period expires, assets may be removed from storage (CDN), which can result in broken images in emails that reference those assets.

>[!NOTE]
>
>The asset TTL is managed by Adobe Journey Optimizer backend services and is not currently configurable by customers. The current TTL period is set to 730 days for all Journey Optimizer organizations.

+++

+++ How can I resolve broken images due to asset expiration?

To restore image availability when assets have expired:

1. **Republish the affected assets**: Navigate to the asset in Adobe Experience Manager and republish it. This will make the asset available again in the CDN.

2. **Update content references**: If you are using content fragments or templates that reference expired assets:
   * Create a draft or clone of the content fragment
   * Re-add or re-select the asset
   * Publish the updated content

3. **Proactive management**: To avoid future disruptions, consider periodically reviewing and republishing assets used in active email campaigns, especially those approaching the TTL expiration period.

>[!CAUTION]
>
>Republishing requirements apply to all environments (production, stage, development). Ensure that assets remain available by managing their lifecycle appropriately.

+++

+++ Will the asset expiration logic be improved in the future?

Yes, Adobe is actively working on enhancements to refine the asset expiration and lifecycle management logic. These improvements aim to provide better visibility into asset lifecycle status and reduce the risk of broken images in live campaigns. 

For the latest updates, consult your Adobe account team or monitor the Adobe Journey Optimizer release notes.

+++

{{$include /help/_includes/do-not-localize/integrations/ai-augmented-assets.md}}
