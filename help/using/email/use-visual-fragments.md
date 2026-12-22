---
solution: Journey Optimizer
product: journey optimizer
title: Use visual fragments
description: Learn how to use visual fragments when creating emails in Journey Optimizer campaigns and journeys
feature: Email Design, Fragments
topic: Content Management
role: User
level: Beginner
exl-id: 25a00f74-ed08-479c-9a5d-4185b5f3c684
TQID: https://experienceleague.adobe.com/YbH8cXjrh5E9v9twpwxB3ENb606W-1JAonJRxnorl9c
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
  - id: dc22c819-3f29-4e91-8b7d-5c6719831141
    internal-label: Content management
  - id: fe338112-e2ce-4876-8989-fc4d497613f1
    internal-label: Email
subfeature_v2:
  - id: ee5bb250-0884-4d71-86eb-d8489e8bcadd
    internal-label: Email design
  - id: b5cb2dff-e9ba-4e50-a3eb-6a50eef729b8
    internal-label: Email rendering
  - id: c6e980f5-2d4f-494f-beef-186b9ecf1513
    internal-label: Fragments
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
topic_v2:
  - id: c1579802-ddd4-4214-8a91-97b2066abe11
    internal-label: Troubleshooting
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
---
# Add visual fragments to your emails {#use-visual-fragments}

>[!BEGINSHADEBOX]

**On this page:** Learn how to insert reusable visual fragments into your emails, customize their editable fields, and break or keep their inheritance with the original fragment.

>[!ENDSHADEBOX]

A fragment is a reusable component that can be referenced in one or more emails across Journey Optimizer campaigns, journeys or content templates. This functionality allows you to prebuild multiple custom content blocks that can be used by marketing users to quickly assemble email contents in an improved design process. [Learn how to create and manage fragments](../content-management/fragments.md).

To compare fragments, templates, and themes, see [Choose between fragments, templates, and themes](fragments-templates-themes.md).

➡️ [Learn how to manage, author and use fragments in this video](../content-management/fragments.md#video-fragments)

## Use a fragment {#use-fragment}

To use a fragment in an email, follow the steps below.

>[!NOTE]
>
>You can add up to 60 unique fragments per variant. In a multilingual message, you can add up to 120 distinct fragments across all variants. Fragments can only be nested up to 1 level.

1. Open any email or template content using the [Email Designer](get-started-email-design.md).

1. Select the **[!UICONTROL Fragments]** icon from the left rail.

    ![Fragments pane opened from the left rail of the Email Designer](assets/fragments-in-designer.png)

1. The list of all visual fragments created on the current sandbox is displayed. They are sorted by creation date: recently added visual fragments are shown first in the list. You can:

    * Search for a specific fragment by starting to type its label.
    * Sort fragments in ascending or descending order.
    * Change the way the fragments are displayed (cards or list view).
    * Refresh the list.

    >[!NOTE]
    >
    >If some fragments were modified or added while you are editing your content, the list will be updated with the latest changes.

1. Drag and drop any fragment from the list into the area where you want to insert it.

    ![Fragment dragged from the Fragments pane into the email content](assets/fragment-insert.png)

    >[!CAUTION]
    >
    >You can add any **Draft** or **Live** fragment to your content. However, you will not be able to activate your journey or campaign if a fragment with the Draft status is being used in it. At journey or campaign publication, draft fragments will show an error and you will need to approve them to be able to publish.
    
1. Like any other component, you can move the fragment around in your content.

1. Select the fragment to display the corresponding pane on the right. From there, you can delete the fragment from your content, or duplicate it. You can also perform these actions directly from the contextual menu that displays on top of the fragment.

    ![Fragment pane displayed on the right of the Email Designer canvas](assets/fragment-right-pane.png)

1. From the **[!UICONTROL Settings]** tab, you can:

    * Choose the devices you want the fragment to be displayed on.
    * Open the fragment in a new tab and edit it if needed. [Learn more](../content-management/manage-fragments.md#edit-fragments)
    * Explore references. [Learn more](../content-management/fragments.md#visual-expression)

1. If needed, you can break the inheritance with the original fragment. [Learn more](#break-inheritance)

    Once unlocked, you can further customize your fragment as any other component and use the **[!UICONTROL Styles]** tab.

1. Add as many fragments as you want and **[!UICONTROL Save]** your changes.

## Manage conditional content in fragments {#fragment-dynamic-content}

When working with visual fragments that contain conditional content, follow these guidelines. [Learn more about dynamic content](../personalization/dynamic-content.md#emails)

>[!CAUTION]
>
>**Nesting fragments with conditional content is not supported.** You cannot place a fragment containing conditional content inside an unlocked fragment that also contains conditional content. This unsupported configuration can cause:
>
>* Loss of conditional content variant mappings
>* Compatibility mode warnings in the Email Designer
>* Inconsistent email rendering

**Structure your email properly:** When using multiple fragments with conditional content, add each fragment directly into its own structure block at the email level. Avoid nesting fragments with conditional content inside other unlocked fragments that also contain conditional content.

**Plan ahead:** Before adding fragments to your email, identify which ones contain conditional content and plan your layout accordingly. This helps prevent configuration issues and ensures a clean structure from the start.

**Design reusable fragments carefully:** When creating fragments that will include conditional content, consider how they will be used. If a fragment needs to be nested within other fragments, avoid adding conditional content to both the parent and child fragments.

**Troubleshooting:** If you experience lost conditional content variant mappings or compatibility mode warnings, follow the steps below.

* Check your email structure for nested fragments containing conditional content
* Restructure by moving each fragment with conditional content into its own structure block at the email level
* Save and verify that conditional content variants are properly restored

>[!NOTE]
>
>If a fragment uses dynamic content and its default state is empty, the fragment may appear blank when added to an email in the Email Designer. This is expected behavior — the system uses the default variant as a fallback to ensure consistency. To preview the actual content, [simulate your email](../content-management/preview-test.md) using a profile that meets the conditions defined in the fragment's dynamic content rules.

## Use implicit variables {#implicit-variables-in-fragments}

The implicit variables enhance the existing fragment functionality to improve efficiency for content reusability & scripting use cases. Fragments can use input variables and create output variables usable in campaign and journey content.

Learn how to use implicit variables in [this section](../personalization/use-expression-fragments.md#implicit-variables).

## Customize editable fields {#customize-fields}

If certain portions of the selected fragment have been made editable, you can override their default value after adding the fragment into your content. [Learn how to make a fragment customizable](../content-management/customizable-fragments.md)

To customize editable fields in a fragment used in an email, follow these steps.

1. Add a customizable fragment to your email content, and select it to open the **[!UICONTROL Fragment]** pane on the right-hand side.

1. All editable fields in the fragment are displayed in the **[!UICONTROL Settings]** tab, under the fragment properties.

    In the example below, the image source and alt text can be edited, as well as the "Title"/"Subtitle" fields and the "More info" button URL.

    ![Editable fields of a fragment in the Settings tab](assets/fragment-editable-fields.png)

1. Hover over any editable field in the central canvas. The field highlights in green and a pencil icon appears when clicking on the text it contains.

    ![Editable text field highlighted in green on the Email Designer canvas](assets/fragment-editable-field-selected.png){width="80%" align="center"}

1. Edit the field text inline directly on the central Email Designer canvas.

    >[!NOTE]
    >
    >To easily locate the editable fields in your content, you can also select them from the right-hand pane, but you can only edit these fields in the central canvas.

1. For **[!UICONTROL Text]**, **[!UICONTROL Button]**, and **[!UICONTROL Html]** components, the Email Designer toolbar also gives access to rich-text formatting options — bold, italic, hyperlinks, and more.

    ![Rich-text formatting options in the Email Designer toolbar](assets/fragment-editable-fields-rich-text.png)

    >[!TIP]
    >
    >Fragments created before the rich-text editing capability was introduced have editable fields set to text-only mode by default. To enable full formatting options, go to the fragment editor using the **[!UICONTROL Open fragment]** button, click **[!UICONTROL Enable]** to unlock rich-text mode and **[!UICONTROL Save]** the fragment. [Learn more](../content-management/customizable-fragments.md#rich-text-visual)
    
    ![Compatibility warning in the Email Designer](assets/email-custom-fragment-compatibility.png){width="50%" align="left" zoomable="yes"}

1. You can click **[!UICONTROL Simulate content]** to see how the editable content and styling render. [Learn more on previewing content](../content-management/preview-test.md)

>[!CAUTION]
>
>When both the **label** and **URL** of a button component are made editable in a fragment, tracking reports show the URL instead of the button label. [Learn more about tracking](message-tracking.md)

## Break inheritance {#break-inheritance}

When you edit a visual fragment, the changes are synchronized. They are automatically propagated to all draft or live journeys/campaigns and content templates containing that fragment.

When added to an email or a content template, fragments are synchronized by default. However, you can break the inheritance from the original fragment. In that case, the content of the fragment is copied into the current design, and the changes are not synchronized anymore.

To break inheritance, follow the steps below:

1. Select the fragment.

1. Click the unlock icon from the contextual toolbar.

    ![Unlock icon used to break fragment inheritance](assets/fragment-break-inheritance.png)

1. That fragment becomes a standalone element that is not linked anymore to the original fragment. Edit it as any other content component in your content. [Learn more](content-components.md)

### Locked fragments {#locked-fragments}

If the fragment was locked by its author, the unlock icon is greyed out and cannot be used to break inheritance.

![Locked fragment with the unlock icon greyed out and a locked message](assets/fragment-locked.png)

Locked fragments remain synchronized everywhere they appear, preventing local edits that could break brand standards or compliance requirements.

Learn how to lock a fragment in [this section](../content-management/create-fragments.md#lock-visual-fragment).

>[!NOTE]
>
>The fragment author can change the setting later for future usages by resetting its behavior to **[!UICONTROL Allow inheritance to be broken]** in the fragment settings.

{{$include /help/_includes/do-not-localize/email/ai-augmented-use-visual-fragments.md}}
