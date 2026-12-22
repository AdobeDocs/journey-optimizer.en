---
solution: Journey Optimizer
product: journey optimizer
title: Create content templates
description: Learn how to create templates to reuse content in Journey Optimizer campaigns and journeys
feature: Templates
topic: Content Management
role: User
level: Beginner
exl-id: a205539b-b7ea-4832-92b0-49637c4dac47
TQID: https://experienceleague.adobe.com/E9gFX9CtjkzhDBeVqcaOE-7kNWygH2CVIikDLZ3ZqR8
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: dc22c819-3f29-4e91-8b7d-5c6719831141
    internal-label: Content management
  - id: fe338112-e2ce-4876-8989-fc4d497613f1
    internal-label: Email
subfeature_v2:
  - id: d595a60b-bcf5-4a63-a189-66a0be755cc7
    internal-label: Templates
  - id: ee5bb250-0884-4d71-86eb-d8489e8bcadd
    internal-label: Email design
  - id: fb9a80eb-bebc-492f-a0e9-584595621ebb
    internal-label: Publish
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
---
# Create content templates {#create-content-templates}

>[!BEGINSHADEBOX]

**On this page:** Learn how to create content templates from scratch or by saving existing campaign or journey content as a reusable template in Adobe Journey Optimizer.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_create_template"
>title="Define your own content template"
>abstract="Create a standalone custom template from scratch to make your content reusable across multiple journeys and campaigns."

There are two ways to create content templates:

* Create a content template from scratch, using the left rail **[!UICONTROL Content templates]** menu. [Learn how](#create-template-from-scratch)

* When designing your content within a campaign or a journey, save it as a template. [Learn how](#save-as-template)

Once saved, your content template is available for use in a campaign or a journey. Whether created from scratch or from previous content, you can use this template when building any content within [!DNL Journey Optimizer]. [Learn how](use-content-templates.md)

>[!NOTE]
>
>* Changes made to content templates are not propagated to campaigns or journeys, whether they are live or draft.
>
>* Similarly, when templates are used in a campaign or a journey, any edits made to your campaign and journey content do not impact the previously used content template.

## Create template from scratch {#create-template-from-scratch}

>[!NOTE]
>
>Starting from March 2025, HTML-type content templates are deprecated. Existing HTML content templates previously created in [!DNL Journey Optimizer] can still be used.

To create a content template from scratch, follow the steps below.

1. Access the content template list through the **[!UICONTROL Content Management]** > **[!UICONTROL Content Templates]** left menu.

1. Select **[!UICONTROL Create template]**.

1. Fill in the template details and select the desired channel.

    ![Create template screen with the Channel drop-down list open](assets/content-template-channels.png)

    >[!NOTE]
    >
    >Currently all channels are available except Web.

1. Select or create Adobe Experience Platform tags from the **[!UICONTROL Tags]** field to categorize your template for improved search. [Learn more](../start/search-filter-categorize.md#tags)

1. To assign custom or core data usage labels to the template, select **[!UICONTROL Manage access]**. [Learn more about Object Level Access Control (OLAC)](../administration/object-based-access.md).

1. Click **[!UICONTROL Create]** and design your content as needed, the same way you would for any content inside a journey or a campaign, according to the channel you selected.

    ![SMS content template editor with the Compose message section](assets/content-template-edition.png)

    Learn how to create content for the different channels in the following sections:
    * [Define email content](../email/get-started-email-design.md)
    * [Define push content](../push/design-push.md)
    * [Define mobile content](../mobile/design-mobile.md#sms-content)
    * [Define direct mail content](../direct-mail/create-direct-mail.md)
    * [Define In-app content](../in-app/design-in-app.md)
    * [Define web content](../web/create-web.md#edit-web-content)   
    * [Define code-based experience content](../code-based/create-code-based.md)

        >[!NOTE]
        >
        >You can add decision policies to code-based experience content templates. [Learn more](../experience-decisioning/create-decision.md#create-decision)

1. You can test your content. [Learn how](test-content-templates.md)

1. Once your template is ready, click **[!UICONTROL Save]**.

1. Click the arrow next to the template name to return to the **[!UICONTROL Details]** screen.

    ![Back arrow next to the template name in the SMS content template editor](assets/content-template-back.png)

This template is now ready to be used when building any content within [!DNL Journey Optimizer]. [Learn how](use-content-templates.md)

>[!NOTE]
>
>When creating an email content template, you can quickly apply a specific styling that fits your brand and design by applying a theme to your content. [Learn more](../email/apply-email-themes.md)

## Save content as content template {#save-as-template}

When designing any content in a campaign or a journey, you can save it for future reuse. To do this, follow the steps below.

1. From the message **[!UICONTROL Edit content]** screen, click the **[!UICONTROL Content template]** button.

1. Select **[!UICONTROL Save as content template]** from the drop-down menu.

    ![Save as content template option in the Content template drop-down menu](assets/content-template-button-save.png)

    If you are in the [Email Designer](../email/get-started-email-design.md), you can also select this option from the **[!UICONTROL More]** drop-down list in the top-right corner of the screen.

    ![Save as content template option in the More drop-down list of the Email Designer](assets/content-template-more-button-save.png)

1. Add a name and description for this template.

    ![Save as content template screen to name and describe the new template](assets/content-template-name.png)

    >[!NOTE]
    >
    >The current channel is automatically filled in and cannot be edited.

1. Select or create an Adobe Experience Platform tag from the **Tags** field to categorize your template. [Learn more](../start/search-filter-categorize.md#tags)

1. To assign custom or core data usage labels to the template, select **[!UICONTROL Manage access]**. [Learn more](../administration/object-based-access.md).

1. Click **[!UICONTROL Save]**.

1. The template is saved into the **[!UICONTROL Content Templates]** list, accessible from the [!DNL Journey Optimizer] dedicated menu. It becomes a standalone content template that can be accessed, edited and deleted as any other item on that list. [Learn more](access-content-templates.md)

You can now use this template when building any content within [!DNL Journey Optimizer]. [Learn how](use-content-templates.md)

>[!NOTE]
>
>Any change to the new template is not propagated to the content it originates from. Similarly, when the original content is edited, the new template is not modified.

>[!BEGINSHADEBOX]

![Coworker icon](../start/assets/coworker-icon.png){width="20"} **Ask Coworker** - If you have access to Coworker, you can also create content templates with the **Content Management** skill.

Try this prompt: *Create an email template named Summer Sale with this HTML content.*

[Explore Coworker skills for content management](content-management-coworker-skills.md#content-management)

>[!ENDSHADEBOX]

{{$include /help/_includes/do-not-localize/content-management/ai-augmented-create-content-templates.md}}
