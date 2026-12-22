---
solution: Journey Optimizer
product: journey optimizer
title: Work with AEM templates
description: Learn how to create templates in AEM and export them into Journey Optimizer
hide: true
feature: Overview
topic: Content Management
role: User
level: Beginner
badge: label="Beta" type="Informative"
exl-id: e4935129-c1cb-41b1-b84d-cd419053c303
TQID: 'https://experienceleague.adobe.com/VniMggDTid9M3NPQakAMWLIeAXT8hlHolGknjeb91Dg'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: ad78185d-8f79-40ad-9bad-cbde74af74ee
    internal-label: Guardrails and limitations
  - id: fe96aceb-8194-4a8a-a6b0-75302d02804d
    internal-label: Integrations
  - id: bb359667-ec7d-4d4b-8663-5850fc219d32
    internal-label: Administration
subfeature_v2:
  - id: c7dc31c0-c4f7-42a7-8cf5-a8c5aeb0de74
    internal-label: Experience Manager Assets integration
  - id: fdac7813-bd56-47ae-9f6d-fa94ad1c5dee
    internal-label: Overview
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
topic_v2:
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
---
# Work with Adobe Experience Manager templates {#aem-templates}

>[!BEGINSHADEBOX]

**On this page:** Learn how to design templates in Adobe Experience Manager, export them to Journey Optimizer, and personalize them as content templates in the Email Designer.

>[!ENDSHADEBOX]

## Get started with Adobe Experience Manager templates {#gs-aem-templates}

With Adobe Journey Optimizer, you can create custom-tailored messages through Adobe Experience Manager sites. Start by designing your templates using Adobe Experience Manager's content sources, then send them to Adobe Journey Optimizer. Once shared, these templates can be accessed in Adobe Journey Optimizer's Email Designer, simplifying the process of crafting and sending messages to your desired audience.

>[!AVAILABILITY]
>
>Integration with Adobe Experience Manager is currently available as a beta to select users only.
>As a beta user, use [this form](https://forms.office.com/pages/responsepage.aspx?id=Wht7-jR7h0OUrtLBeN7O4Wf0cbVTQ3tCpW_unE-w8-JUN1FaNlAzNkhPSUdaSkJXVFRCNTRJNVRFSy4u){target="_blank"} to share feedback.


### Prerequisites {#prerequisites}

Before you start using this capability, make sure you are aligned with the following requirements:

* **Experience Manager settings**

    This capability is available with [Adobe Experience Manager as a Cloud Service](https://experienceleague.adobe.com/docs/experience-manager-cloud-service/content/overview/introduction.html){target="_blank"}.

    As a part of the beta program, the Cloud Service configuration is performed by Adobe in Adobe Experience Manager to connect to Adobe Journey Optimizer. 

* **Permissions**

    To create, edit and delete content templates in Adobe Journey Optimizer, you must have the **[!DNL Manage Library Items]** permission included in the **[!DNL Content Library Manager]** product profile. [Learn more](../administration/ootb-product-profiles.md#content-library-manager)

### Guardrails and limitations{#aem-templates-limitations}

To further optimize your use of Adobe Experience Manager with Adobe Journey Optimizer, it is important to be aware of the following additional guardrails and limitations:

* Proper Journey Optimizer syntax is required for personalization in the Experience Manager template to be effective. [Learn more](../personalization/personalization-syntax.md)

* Bulk template export is not currently supported; templates must be exported individually.

* Syncing between Experience Manager and Journey Optimizer is currently not available. If changes are made to an Experience Manager template after it has been sent to Journey Optimizer, the user will need to re-export the template and re-send it to Journey Optimizer.

## Send a template to Journey Optimizer{#aem-templates-send}

To export an Adobe Experience Manager template to Adobe Journey Optimizer, follow the steps below:

1. From your Adobe Experience Manager homepage, select **[!UICONTROL Outbound Marketing]**.

    ![Outbound Marketing tile on the Adobe Experience Manager Navigation page](assets/aem-outbound-menu.png)

1. From your content library, you can use previously configured templates or create one from scratch. [Learn more](https://experienceleague.adobe.com/docs/experience-manager-65/authoring/authoring/managing-pages.html#creating-a-new-page)

1. By incorporating Journey Optimizer personalization syntax into your template, you can enhance its customization capabilities. [Learn more](../personalization/personalization-syntax.md)

    ![Journey Optimizer personalization syntax in an Experience Manager email template](assets/aem_ajo_4.png)

1. Select the template you want to export to Journey Optimizer and click **[!UICONTROL Send to]** from the advanced menu. 

    ![Send to button in the action bar of the All Outbound Marketing Objects list](assets/aem-advanced-menu.png)

1. Enter the **[!UICONTROL Name]** of the Content template and select the target **[!UICONTROL Sandbox]**.

    ![Send template dialog with the template name and target sandbox](assets/aem-send-template-settings.png)
    
1. After you have clicked the **[!UICONTROL Send]** button, the export process will begin. Once the export is complete, you will see the following message in the user interface: "Template "XX" sent successfully to AJO".

The template is added to Adobe Journey Optimizer content templates of the selected sandbox.

## Use and personalize an Adobe Experience Manager template{#aem-templates-perso}

Once the Experience Manager template is available in Journey Optimizer as a content template, you can identify and incorporate the necessary content for the email, including personalization.

1. In Journey Optimizer, from the **[!UICONTROL Content template]** menu, access your imported template.

    ![Content templates list with the imported AEM template](assets/aem_ajo_1.png)

1. By clicking the **[!UICONTROL Alert]** button, you can quickly check if any important settings are missing. This will help ensure that your messages are properly configured and prevent any potential errors or issues.

    ![Alert button on the Template properties page with an opt-out link warning](assets/aem_ajo_2.png)

1. In the **[!UICONTROL Template properties]** window, click the **[!UICONTROL Manage access]** button to assign custom or core data usage labels to your template. [Learn more about Object Level Access Control (OLAC)](../administration/object-based-access.md)

1. To further personalize your Experience Manager template and add custom personalization to your content, click **[!UICONTROL Edit content]**. This will allow you to easily make changes and tailor the template to your specific needs. [Learn more](../email/get-started-email-design.md)

    >[!WARNING]
    >
    > If you want to edit and personalize your template, you will only be able to use the compatibility mode. 

1. When your content template is ready, [test and validate it](../content-management/content-templates.md#content-templates).

1. Once your content has been defined, you can use it when creating a new email by browsing the **[!UICONTROL Saved templates]** collection. Then, select **[!UICONTROL Use this template]**.

    ![Saved templates collection on the Create your email screen](assets/aem_ajo_3.png)

1. You can now edit and personalize your content. For more information on how to build your email content, refer to this [page](../email/content-from-scratch.md).

    ![Email Designer in compatibility mode with the imported AEM template](assets/aem_ajo_5.png)

1. If you added personalized content to your Experience Manager template, use either simulation method to preview how it will appear in the message: click **[!UICONTROL Simulate content]** to test content variations with sample input data or AI auto-generation, or click **[!UICONTROL Simulate content]**, then select **[!UICONTROL Simulate content (AEP profiles)]** from the dropdown to preview with test profiles.

    [Learn more about preview and test profiles](../content-management/preview-test.md)

    ![Simulate Content button in the top bar of the Email Designer](assets/aem_ajo_6.png)

1. When viewing the message preview, any personalized elements are automatically replaced with the corresponding data from the selected test profile. 

    If needed, additional test profiles can be added through the **[!UICONTROL Manage test profiles]** button.

    ![Simulate screen with a test profile and the personalized email preview](assets/aem_ajo_7.png)

When your email is ready, complete the configuration of your [journey](../building-journeys/journey-gs.md) or [campaign](../campaigns/create-campaign.md), and activate it to send the message.

{{$include /help/_includes/do-not-localize/integrations/ai-augmented-aem-templates.md}}
