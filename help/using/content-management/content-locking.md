---
solution: Journey Optimizer
product: journey optimizer
title: Lock content in email templates
description: Learn how to lock content in your email templates.
topic: Content Management
role: User
level: Beginner, Intermediate
exl-id: f64fe1c4-3e30-4b74-80f8-b801a5f1d4c4
TQID: https://experienceleague.adobe.com/Prpr3jo8SYkY7dI-eXrN9ZBm4SdjePKJY7i0ze2Xu5M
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
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
topic_v2:
  - id: c7d04a2c-412a-4c9d-9d7a-4456eaa5adeb
    internal-label: Governance
---
# Lock content in email templates {#lock-content-email-templates}

>[!BEGINSHADEBOX]

**On this page:** Learn how to lock content in email templates, at the structure or component level or as read-only, to prevent unintended edits when marketers reuse your templates in Adobe Journey Optimizer.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_locking_governance"
>title="Governance"
>abstract="Toggle on governance to lock content in the template, either by locking the entire template or specific structures and component. This allows you to prevent unintentional edits or deletions, giving you greater control over template customization, and improving the efficiency and reliability of your email campaigns."

>[!CONTEXTUALHELP]
>id="ajo_locking_mode"
>title="Mode"
>abstract="Select the desired locking mode for the template. **Content locking** allows you to lock specific sections of content within the template. **Read only** lets you lock the entire content of the template, preventing any modifications."

>[!CONTEXTUALHELP]
>id="ajo_locking_content_addition"
>title="Enable content addition"
>abstract="Toggle on this option to further define how users can interact with the template. Select **Allow structure & content addition** to allow users to add structures between existing ones and add content components or fragments within editable structures. **Allow content addition only** allows users to add content components or fragments within editable structures withtout being able to add or duplicate structures."

>[!CONTEXTUALHELP]
>id="ajo_email_locking_activated"
>title="Governance enabled"
>abstract="Content locking is activated and prevents modifications."

>[!CONTEXTUALHELP]
>id="ajo_email_locking_read_only"
>title="Read only"
>abstract="This content is in read-only mode and cannot be modified."

Journey Optimizer allows you to lock content in email templates, either by locking the entire template or specific structures and components. This prevents unintentional edits or deletions, giving you greater control over template customization and improving the efficiency and reliability of your email campaigns.

>[!IMPORTANT]
>
>Content locking is an editor-level feature for authors and does not guarantee the content will remain unedited when imported or created through API.

Content locking can be applied either at the **structure** level or at the **component** level. Below are the main principles that apply at the structure and component level when locking content in your template:

* When a structure is locked:

    * All content within that structure is also locked by default.
    * No content can be added to the structure.
    * By default, you cannot delete the structure. You can override this restriction by enabling the "Allow delete" option.
    * Individual content components within the locked structure can be set as editable.

* When a structure is editable (structure not locked):

    * Individual content components can be locked inside that structure.
    * By default, you cannot delete a component if it is locked, or if the "Editable content lock only" is selected. You can override this restriction by enabling the "Allow delete" option.

>[!AVAILABILITY]
>
>Users with permissions to create content templates can enable content locking.

➡️ [Discover this feature in video](#video)

## Lock an email template {#define}

### Enable content locking {#enable}

You can enable content locking for an email template directly in the Email Designer, whether you are creating a new template or editing an existing one. Follow these steps:

1. Open or create an email template and access the content editing screen in the Email Designer.

1. In the **[!UICONTROL Body]** pane on the right, toggle on the **[!UICONTROL Governance]** option.

1. From the **[!UICONTROL Mode]** drop-down list, select the desired locking mode for the template:
    
    * **[!UICONTROL Content locking]**: Lock specific sections of content within the template. By default, all structures and components become editable. You can then selectively lock individual elements.
    * **[!UICONTROL Read only]**: Lock the entire content of the template, preventing any modifications.

    ![Governance option with Content locking mode in the Body pane of the Email Designer](assets/template-lock-enable.png)

1. If you selected the **[!UICONTROL Content locking]** mode, you can further define how users can interact with the template. Toggle on the **[!UICONTROL Enable content addition]** option and choose one of the following:

    * **[!UICONTROL Allow structure & content addition]**: Users can add structures between existing ones and add content components or fragments within editable structures.

    * **[!UICONTROL Allow content addition only]**: Users can add content components or fragments within editable structures but cannot add or duplicate structures.

1. After selecting the locking mode, you can define which structures and/or components to lock if you have selected the **[!UICONTROL Content locking]** mode:

    * [Learn how to lock structures](#lock-structures)
    * [Learn how to lock components](#lock-components)

    If you chose the **[!UICONTROL Read only]** mode, proceed with finalizing and saving your template as usual.

You can adjust the **[!UICONTROL Governance]** settings at any time when designing your template by selecting the template body. To do this, click the **[!UICONTROL Body]** link in the navigation rail located at the top of the right-hand side pane.

![Body link in the navigation rail at the top of the right pane in the Email Designer](assets/template-lock-body.png)

### Lock structures {#lock-structures}

>[!CONTEXTUALHELP]
>id="ajo_locking_structure"
>title="Content locking in structure"
>abstract="To lock the structure in the template, select **Locked** from the **Lock type** drop-down. By default, users cannot delete locked structures. You can override this restriction by enabling the **[!UICONTROL Allow delete]** option."

To lock a structure within your template:

1. Select the structure you want to lock.

1. In the **[!UICONTROL Lock type]** drop-down list, choose **[!UICONTROL Locked]**.

    ![Content locking section for a structure with Lock type set to Locked](assets/template-lock-structure.png)

    >[!NOTE]
    >
    >By default, users cannot delete locked structures. You can override this restriction by enabling the **[!UICONTROL Allow delete]** option.

After locking a structure, no further content components or fragments can be duplicated or added inside it. All components within a locked structure are also locked by default. To make a component editable within a locked structure:

1. Select the component you want to unlock.

1. Toggle on the **[!UICONTROL Use specific locking]** option.

1. In the **[!UICONTROL Lock type]** drop-down list, choose **[!UICONTROL Editable]**. To allow content editing while locking styles, select **[!UICONTROL Editable content only]**. [Learn how to lock components](#lock-components)

    ![Lock type drop-down list with Editable selected for a component with specific locking](assets/template-lock-editable-component.png)

### Lock components {#lock-components}

>[!CONTEXTUALHELP]
>id="ajo_locking_component"
>title="Use specific locking in component"
>abstract="To lock the component in the template, toggle on the **Use specific locking** option. From the **[!UICONTROL Lock type]** drop-down list, select your preferred locking option: **Editable content lock only** allows you to lock the component's styles but allows content editing, while **Locked** fully locks both the content and styles of the component."

To lock a specific component within a structure:

1. Select the component and enable the **[!UICONTROL Use specific locking]** option in the right pane.

1. From the **[!UICONTROL Lock type]** drop-down list, select your preferred locking option:

    ![Lock type drop-down list for choosing the locking option of a component](assets/template-lock-component.png)
    
    * **[!UICONTROL Editable content only]**: Lock the component's styles but allow content editing.
    * **[!UICONTROL Locked]**: Fully lock both the content and styles of the component.

    >[!NOTE]
    >
    >The **[!UICONTROL Editable]** lock type allows users to edit a component, even within a locked structure. [Learn how to lock structures](#lock-structures)

1. By default, users cannot delete locked components. You can enable deletion by activating the **[!UICONTROL Allow delete]** option.

### Identify locked content {#identify}

To easily identify locked structures and components within your template, use the **[!UICONTROL Navigation tree]** located in the left-hand side menu. This menu provides a visual overview of all template elements, highlighting locked items with a lock icon and editable items with a pencil icon.

In the example below, governance is enabled for the template body. *Structure 2* is locked with *Component 1* editable, while *Structure 3* is entirely locked.

![Navigation tree showing locked and editable structures and components in the Email Designer](assets/template-lock-navigation.png)

## Use templates with locked content {#use}

>[!CONTEXTUALHELP]
>id="ajo_email_editable_areas"
>title="Highlight editable areas"
>abstract="Depending on the type of locking applied to the template, you can perform different actions on the template's structures and components. To quickly identify all editable areas within the template, toggle on the **[!UICONTROL Highlight editable areas]** option."

When using a template with locked content, a message displays in the right pane.

Depending on the type of locking applied to the template, you can perform different actions on the template's structures and components. To quickly identify all editable areas within the template, toggle on the **[!UICONTROL Highlight editable areas]** option.

For example, in the template below, all areas are editable except for the top image, which has been locked, meaning that you cannot edit or remove it.

![Highlight editable areas option and locked content message in the Email Designer](assets/template-lock-highlight.png)

Detailed information on the different types of locking that can be applied is available in these sections:

* [Lock structures](#lock-structures)
* [Lock components](#lock-components)

Here are some examples of email editions and the associated content locking configurations that have been set up:

| Content locking type | Template configuration | Email edition |
| ------- | ------- | ------- |
| Read-only content template | ![Governance option set to Read only mode in the Body pane of the template](assets/locking-sample-read-only-conf.png){zoomable="yes"} | ![Read only message in the Body pane when editing an email from the template](assets/locking-sample-read-only.png){zoomable="yes"} |
| Full content is editable but users cannot add any structure or component | ![Governance option with Content locking mode and Enable content addition switched off](assets/locking-sample-no-addition-conf.png){zoomable="yes"} | ![Governance enabled message in the Body pane when editing an email from the template](assets/locking-sample-no-addition.png){zoomable="yes"} |
| Locked structure that cannot be deleted | ![Content locking section of a locked Image component with Allow delete switched off](assets/locking-sample-structure-locked-conf.png){zoomable="yes"} | ![Lock design & content message for a locked Image component in the Email Designer](assets/locking-sample-structure-locked.png){zoomable="yes"} |
| Component with locked styles and that cannot be deleted. Users can only modify the content. | ![Lock type set to Editable content only for a Text component with specific locking](assets/locking-sample-content-only-conf.png){zoomable="yes"} | ![Editable content only message in the Body pane for a Text component of the email](assets/locking-sample-content-only.png){zoomable="yes"} |
| Editable component within a locked structure.| ![Lock type set to Editable for a Text component with specific locking](assets/locking-sample-editable-component-conf.png){zoomable="yes"} | ![Highlight editable areas option switched on in the Email Designer](assets/locking-sample-editable-component.png){zoomable="yes"} |

## How-to video {#video}

Learn how to lock content in email templates.

>[!VIDEO](https://video.tv.adobe.com/v/3451591?quality=12)

{{$include /help/_includes/do-not-localize/content-management/ai-augmented-content-locking.md}}
