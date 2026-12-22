---
solution: Journey Optimizer
product: journey optimizer
title: Create multilingual content with automated translation
description: Learn more about Multilingual content in Journey Optimizer
feature: Multilingual Content
topic: Content Management
role: User
level: Beginner
keywords: get started, start, content, experiment
exl-id: 38e82eb2-67d9-4a7d-8c1f-77dab20bcec4
TQID: https://experienceleague.adobe.com/q96rm5B-8RTB7CkEfTt47tCau7P7Moe8c4bNRoroobw
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: dc22c819-3f29-4e91-8b7d-5c6719831141
    internal-label: Content management
  - id: fe338112-e2ce-4876-8989-fc4d497613f1
    internal-label: Email
subfeature_v2:
  - id: bc543dba-f0db-4234-b5da-877a5c1664e2
    internal-label: Content cards
  - id: ea4139d9-3405-4b34-ad6e-c3ca120cc269
    internal-label: Multilingual content
  - id: f8d2e9f0-69c9-40cd-890f-71336c8dfff7
    internal-label: Preview
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
topic_v2:
  - id: cdd65e7e-8839-44a2-bc21-0e03623b5dd1
    internal-label: Optimization
  - id: d3cdead0-685a-4489-9250-4bb709942f66
    internal-label: Data collection
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
  - id: eddd9b14-83bd-4ff4-9072-54a4a484abb7
    internal-label: Administration
---
# Create multilingual content with automated translation {#multilingual-automated}

>[!BEGINSHADEBOX]

**On this page:** Learn how to create multilingual content with automated translation by setting up a translation project and language settings, then sending your campaign or journey content to a translation provider for review and publishing.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_multi_add_provider"
>title="Add provider"
>abstract="Add translation providers and locales as needed. This allows you to manage which providers and locales are active for your project, giving you the flexibility to adjust resources and target audiences based on your current requirements and project scope."

>[!CONTEXTUALHELP]
>id="ajo_multi_edit_provider"
>title="Edit provider"
>abstract="Modify existing translation providers and add locales as required. This functionality enables you to control which providers and locales are active for your project, offering you the flexibility to adjust resources and target specific audiences according to your current needs and project goals." 

>[!IMPORTANT]
>
>For automated flow, users need permissions related to the **[!UICONTROL Translation Service]** capability. [Learn more about permissions](../administration/permissions.md)

Using the automated flow, you can simply select your target language and language provider. Your content is then directly sent to translation, ready for a final review upon completion. 

Follow these steps to create multilingual content using automated translation: 

1. [Add your provider](multilingual-provider.md)

1. [Add locales (optional)](multilingual-locale.md)

1. [Create a language project](#create-translation-project)

1. [Create language settings](#create-language-settings)

1. [Create multilingual content](#create-a-multilingual-campaign)

1. [Review your translation task (optional)](#review-translation-project)

## Create translation project {#translation-project}

>[!CONTEXTUALHELP]
>id="ajo_multi_create_project"
>title="Create Project"
>abstract="To begin creating multilingual content, start your translation project by identifying the target locale, selecting the appropriate language or regional dialect for your audience. After that, choose a translation provider that aligns with your project's needs."

>[!CONTEXTUALHELP]
>id="ajo_multi_edit_project"
>title="Edit Project"
>abstract="Update your translation project to incorporate additional locales, allowing you to expand your content to reach a broader audience." 

Start your translation project by specifying the Target Locale, indicating the specific language or region for your content. You can then choose your Translation Provider.

1. From the **[!UICONTROL Translation]** menu under **[!UICONTROL Content management]**, click **[!UICONTROL Create project]** in the **[!UICONTROL Projects]** tab.

    ![Create Project button in the Projects tab of the Translations page](assets/translation_project_1.png)

1. Type in a **[!UICONTROL Name]** and **[!UICONTROL Description]**.

1. Select the **[!UICONTROL Source locale]**.

    ![Source Locale field on the New Translation Project page](assets/translation_project_2.png)

1. Choose if you want to enable the following options:

    * **[!UICONTROL Automatically publish approved translations]**: Once translations are approved, they are automatically integrated into the campaign without the need for manual intervention.
    * **[!UICONTROL Enable Review workflow]**: Only applicable to human-translated locales. This allows an internal reviewer to efficiently evaluate and either approve or reject translated content. [Learn more](#review-translation-project)

1. Click **[!UICONTROL Add locale]** to access the menu and define the languages for your translation project.

    If a **[!UICONTROL Locale]** is missing, you can manually create it beforehand from the **[!UICONTROL Translation]** menu or by API. Refer to [Create a new Locale](#create-locale).

    ![Add a locale button in the Target Locales section of a new translation project](assets/translation_project_3.png)

1. Select from the list your **[!UICONTROL Target locale(s)]** and choose which **[!UICONTROL Translation provider]** you want to use for each locale.

    **[!UICONTROL Translation provider]** settings can be accessed from the **[!UICONTROL Translation]** menu in the **[!UICONTROL Administration]** menu section.

    >[!NOTE]
    >
    >Contract management with the Translation Provider falls outside the scope of this feature. Please ensure that you have a valid and active contract in place with the designated Translation Partner.
    >
    ></br>The Translation Provider holds ownership of the translated content's quality.

1. Click **[!UICONTROL Add a locale]** when you have finished linking your Target locale with the correct Translation provider. Then, click **[!UICONTROL Save]**. 

    Note that if a provider is greyed out for a target locale, it indicates that the provider does not support that particular locale. 

    ![Add a locale dialog with a target locale and a translation provider selected](assets/translation_project_4.png)

1. Click **[!UICONTROL Save]** when your translation project is configured.

Your Translation project is now created and can be used in a multilingual campaign.

## Create language settings {#language-settings}

>[!CONTEXTUALHELP]
>id="ajo_multi_custom_conditional"
>title="Custom conditional settings"
>abstract="Custom conditional settings are rule sets that determine which locale your content will be displayed in, based on specific criteria. These settings give you control over content display based on factors sych as user location, language preferences, or other contextual elements."

>[!CONTEXTUALHELP]
>id="ajo_multi_fallback"
>title="Fallback preferences"
>abstract="Choosing a fallback preference is crucial for improving user experience. If no fallback is selected and a profile fails to meet the necessary requirements, content will not be delivered. By selecting an appropriate fallback, you ensure consistent content delivery, even when profiles do not match the initial criteria."

In this section, you can set your different locales for managing your multilingual content. You can also choose the attribute that you want to use to look up information related to profile language.

1. From the **[!UICONTROL Administration]** menu, access **[!UICONTROL Channel]** > **[!UICONTROL General settings]**.

1. In the **[!UICONTROL Language settings]** menu, click **[!UICONTROL Create language settings]**.

    ![Create language setting button on the Language settings page](assets/language_settings_1.png)

1. Type in the name of your **[!UICONTROL Language settings]** and choose **[!UICONTROL Translation project]**.

1. From the **[!UICONTROL Translation project]** field, click **[!UICONTROL Edit]** and choose your previously created **[!UICONTROL Translation project]**. 
    
    Your previously configured **[!UICONTROL Locales]** are automatically imported.

1. Select a **[!UICONTROL Fallback preferences]** to define a backup option for when a profile does not meet the necessary criteria for content delivery.

    Note that if no fallback option is selected, the campaign or journey will not be sent.

    ![Fallback preferences section with the locale drop-down open](assets/language_settings_2.png)

1. Choose your sending preference from the following options:

    * **[!UICONTROL Select profile language preference attributes]**
    * **[!UICONTROL Create custom conditional rules]**

1. If you select **[!UICONTROL Select profile language preference attributes]**, choose the relevant attribute from the **[!UICONTROL Profile language preference attributes]** menu to look up profile language information.

    ![Profile language preference attribute dialog with Preferred language selected](assets/multilingual-settings-3.png)

1. If you select **[!UICONTROL Create custom conditional rules]**, select the locale for which you want to create conditions. Then, build rules based on factors like user location, language preferences, or other contextual elements.

    ![Add conditions button for a locale in the Custom conditional settings](assets/language_settings_3.png)

1. Start creating conditions by adding an attribute, event, or audience to define your target group.

    >[!IMPORTANT]
    >
    >Contextual data is available exclusively for Web, In-App, Code-based Experience and Content cards channels. If used for Email, Mobile message, Push notification or Direct mail channels, without additional attributes, the campaign or journey will be sent in the language of the first option on the list.

    ![Add conditions dialog with a Preferred language condition](assets/multilingual-settings-6.png)

    +++Prerequisites to use contextual events in your conditions

    When users display your content, a personalization request is sent along with the experience event. To leverage contextual data in your conditions, you must attach additional data to the personalization request payload. To do this, you need to create a rule in Adobe Experience Platform Data Collection to specify: IF a personalization request is sent, THEN attach extra data to the request, defining the attribute to match with the language field in your schema. 

    >[!NOTE]
    >
    >These prerequisites are required for the In-app and Content cards channels only.

    1. In Adobe Experience Platform Data Collection, access your Tag Properties. 
    
    1. Access the **[!UICONTROL Rules]** menu and create a new rule. Detailed information on how to create rules is available in [!DNL Adobe Experience Platform] [Data Collection documentation](https://experienceleague.adobe.com/en/docs/experience-platform/tags/ui/rules){target="_blank"}

    1. In the rule's **[!UICONTROL IF]** section, add an event configured as below:

        ![Event Configuration for the AEP Request Event in the IF section of a rule](assets/multilingual-experience-events-rule-if.png)

        * Choose the **[!UICONTROL Extension]** you are working with.
        * In the **[!UICONTROL Event type]** field, select "AEP Request Event".
        * In the right pane, select "XDM Event Type equals personalization.request"
        * Click the **[!UICONTROL Keep changes]** button to confirm.

    1. In the rule's **[!UICONTROL THEN]** section, add an action configured as below:

        ![Action Configuration with the Attach Data action in the THEN section of a rule](assets/multilingual-experience-events-rule-then.png)

        * Choose the **[!UICONTROL Extension]** you are working with.
        * In the **[!UICONTROL Action Type]** field, select "Attach Data".
        * In the JSON payload section, make sure that the attribute used to retrieve the language to use (in the example below "language") matches the name of the attribute specified in the schema where your data collection datastream is flowing into.

            ```JSON

            {
                "xdm":{
                    "application":{
                        "_dc":{
                            "language":"{%%Language%%}"
                        }
                    }
                }
            }

            ```
            
        * Click the **[!UICONTROL Keep changes]** button to confirm and save your rule.

    +++

1. Drag and drop the locales to reorder them and manage their priority in the list.

1. Click **[!UICONTROL Submit]** to create your **[!UICONTROL Language settings]**.

Note that after setting up your language preferences, you will no longer have the option to edit them.

<!--
1. Access the **[!UICONTROL channel configurations]** menu and create a new channel configuration or select an existing one.

1. In the **[!UICONTROL Header parameters]** section, select the **[!UICONTROL Enable multilingual]** option.


1. Select your **[!UICONTROL Locales dictionary]** and add as many as needed.
-->

## Create multilingual content {#create-multilingual-campaign}

>[!AVAILABILITY]
>
> Preview for Code-based experiences and Content cards content is currently unavailable with the automated flow.

Once you have set up your Translation project and Language settings, you are ready to create your campaign or journey and customize your content for your different locales.

1. Begin by creating and configuring your Email, Mobile message or Push notification [campaign](../campaigns/create-campaign.md) or [journey](../building-journeys/journey-action.md) according to your requirements.

1. Once your primary content is created, click **[!UICONTROL Save]** and head back to the campaign configuration screen.

1. Click **[!UICONTROL Add languages]**.  [Learn more](#create-language-settings)

    ![Add languages button in the campaign email configuration screen](assets/multilingual-campaign-automated-1.png)

1. Select your previously created **[!UICONTROL Language settings]**.

    ![Language settings dialog with a Translation project setting selected](assets/multilingual-campaign-automated-2.png)

1. Now that your Locales are imported, click **[!UICONTROL Send to translate]** to forward your content to the previously selected Translation provider.

    ![Send to translation button in the Languages panel of the campaign](assets/multilingual-campaign-automated-3.png)

1. After your content is sent for translation, it is no longer editable. To make changes to the original content, click the lock icon.

    Note that if you wish to make any alterations to this content, you will need to create a new translation project and resend it for translation.

    ![Lock icon next to the Translation in progress status in the Languages panel](assets/multilingual-campaign-automated-4.png)

1. Click **[!UICONTROL Open translation]** to access your Translation project and review it.

    ![Open translation button next to the Translation in progress status](assets/multilingual-campaign-automated-5.png)
    
1. In this page, follow the status of your translation project:

    * **[!UICONTROL Translation in progress]**: Your service provider is actively working on the translation.

        If you selected **Insourcing** when configuring your **Language settings**, you can translate your content directly in your Translation project. [Learn more](#manage-ht-project)

    * **[!UICONTROL Ready for review]**: The review process is ready to begin, giving you the ability to access the translation and either reject or approve it.

        If you selected the **[!UICONTROL Enable review worflow]** in your **[!UICONTROL Translation project]**, you can review the translation directly in Journey Optimizer after completion by your selected Translation provider. [Learn more](#review-translation-project)

    * **[!UICONTROL Reviewed]**: Translation has been approved and ready to be published and sent to the campaign.

    * **[!UICONTROL Ready to publish]**: Machine translation has been completed and can now be sent to your campaign.

    * **[!UICONTROL Completed]**: Translation is now available in your campaign.

    ![Translation project task list with the status of each translation task](assets/multilingual-campaign-automated-6.png)

1. Once your translation is completed, your multilingual content is ready to be sent.

    ![Translation complete status in the Languages panel of the campaign](assets/translation_review_9.png)

1. Click **[!UICONTROL Review to activate]** to display a summary of the campaign.

    The summary allows you to modify your campaign if necessary, and to check if any parameter is incorrect or missing.

1. Browse through your multilingual content to see the rendering in each language.

    ![Review to activate page with arrows to browse the content of each language](assets/multilingual-campaign-automated-7.png)

1. Check that your campaign is correctly configured, then click **[!UICONTROL Activate]**.

    >[!IMPORTANT]
    >
    > If your campaign is subject to an approval policy, you will need to request approval in order to be able to send your multilingual campaign. [Learn more](../test-approve/gs-approval.md)

You can now activate your campaign or journey. Once sent, you can measure the impact of your multilingual journey or campaign within reports.

## Manage Insourcing translation project {#manage-ht-project}

>[!CONTEXTUALHELP]
>id="ajo_multi_insourcing_project"
>title="Insourcing translation project"
>abstract="Insourcing translation project allows you to manage and execute translations directly within your Translation project, streamlining the process and maintaining greater control over the translation quality and consistency."

If you selected Insourcing when configuring your Language settings, you can translate your content directly in your Translation project.

1. From your **[!UICONTROL Translation project]**, access the **[!UICONTROL More actions]** menu and select **[!UICONTROL Insourcing]**.

    ![More actions menu with the Insourcing option for a translation task](assets/inhouse-translation-1.png)

1. You can export your CSV file for translation using external translation software. Alternatively, you can import the CSV file back into your translation project by clicking the **[!UICONTROL Import CSV]** button.

    ![Export csv and Import CSV buttons in the top bar of a translation task](assets/inhouse-translation-3.png)

1. Click **[!UICONTROL Edit]** to add your translation content.

    ![Edit button for a translation string in the translation task](assets/inhouse-translation-2.png)

1. If you are ready to publish the translated text, click **[!UICONTROL Finalize]**. 

## Review your translation project {#review-translation-project}

>[!CONTEXTUALHELP]
>id="ajo_multi_review_project"
>title="Review your translation project"
>abstract="Once your chosen translation provider has completed the translation, you can review the results directly within Journey Optimizer. This allows you to assess the accuracy and quality of the translation, ensuring that it aligns with your expectations and project requirements before finalizing it."

>[!CONTEXTUALHELP]
>id="ajo_multi_preview_project"
>title="Preview your translation project"
>abstract="The Preview window allows you to view how your translated content appears in each language. This feature helps you examine the rendering and ensure that the content is displayed correctly and effectively across all selected languages."

If you selected the **[!UICONTROL Enable review worflow]** in your **[!UICONTROL Translation project]**, you can review the translation directly in Journey Optimizer after completion by your selected Translation provider.

Note that if this option is disabled, once the translation is finished by your provider, the translation task status is automatically set to **[!UICONTROL Reviewed]**, allowing you to quickly proceed by clicking **[!UICONTROL Publish]**.

1. Once your translation has been completed from your service provider, you can access the translation for review from your **[!UICONTROL Translation project]** or directly from your **[!UICONTROL Campaign]**.

    From the **[!UICONTROL More actions]** menu, click **[!UICONTROL Review]**.

    ![More actions menu with the Review option for a translation task](assets/translation_review_1.png)

1. From the Review window, browse through your translated content and accept or reject each translation string. 

    ![Review window listing each translation string with accept and reject buttons](assets/translation_review_3.png)

1. Click **[!UICONTROL Edit]** to change content of your translation string.

    ![Edit button for a translation string in the Review window](assets/translation_review_2.png)

1. Enter your updated translation and click **[!UICONTROL Confirm]** when finished.

    ![Modify translation dialog for entering an updated translation](assets/translation_review_4.png)

1. You can also choose to **[!UICONTROL Reject all]** or **[!UICONTROL Approve all]** directly. 

    When selecting **[!UICONTROL Reject all]**, add a comment and click **[!UICONTROL Reject]**.

1. Click **[!UICONTROL Preview]** to check the rendering of your translated content in each language.

1. If you are ready to publish the translated text, click **[!UICONTROL Finalize]**. 

    ![Finalize button in the Review window of a translation task](assets/translation_review_5.png)

1. From your **[!UICONTROL Translation project]**, select one of your projects to access more details. If you rejected the translation, you can choose to send it back to translation.

    ![Task summary panel with the Re-translation section for rejected locales](assets/translation_review_6.png)

1. Once your **[!UICONTROL Translation project]** status is set to Reviewed, you can send it to your Campaign. 

    From the **[!UICONTROL More actions]** menu, click **[!UICONTROL Publish]**.

    ![More actions menu with the Publish option for a reviewed translation task](assets/translation_review_7.png)

1. In your Campaign, check that your translation status has changed to **[!UICONTROL Translation complete]**. You can now send your multilingual content, refer to step 10 in [this section](#create-multilingual-campaign).

    ![Translation complete status in the Languages panel of the campaign](assets/translation_review_9.png)

If multilingual content returns an error code, see [Multilingual content errors](multilingual-errors.md).

<!--
# Create a multilingual journey {#create-multilingual-journey}

1. Create your journey with a Delivery and personalize your content as needed.
1. From your delivery action, click Edit content.
1. Click Add languages.
-->

{{$include /help/_includes/do-not-localize/content-management/ai-augmented-multilingual-automated.md}}
