---
solution: Journey Optimizer
product: journey optimizer
title: Adjust vertical alignment and padding in Journey Optimizer
description: Learn how to adjust vertical alignment and padding
feature: Email Design
topic: Content Management
role: User
level: Beginner, Intermediate
keywords: vertical alignment, email editor, padding
exl-id: 1e1d90ff-df5d-4432-a63a-a32d0d281d48
TQID: https://experienceleague.adobe.com/vJhROWi5ZiOLJrESMe-oUkmve1vSXrE5sNewDLpv-eE
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: dc22c819-3f29-4e91-8b7d-5c6719831141
    internal-label: Content management
  - id: fe338112-e2ce-4876-8989-fc4d497613f1
    internal-label: Email
subfeature_v2:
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
---
# Adjust vertical alignment & padding {#alignment-and-padding}

>[!BEGINSHADEBOX]

**On this page:** Learn how to adjust the vertical alignment and padding of columns and structures in the Email Designer, including how to fix residual fragment padding for correct mobile rendering.

>[!ENDSHADEBOX]

In this example, we will adjust padding and vertical alignment inside a structure component composed of three columns.

1. Select the structure component directly in the email or using the **[!UICONTROL Navigation tree]** available in the left-hand menu.

1. From the toolbar, click **[!UICONTROL Select a column]** and choose the one that you want to edit. You can also select it from the structure tree.

   The editable parameters for that column are displayed in the **[!UICONTROL Styles]** tab.

   ![Select a column button in the toolbar of a Structure component](assets/alignment_2.png)

1. Under **[!UICONTROL Alignment]**, select **[!UICONTROL Top]**, **[!UICONTROL Middle]** or **[!UICONTROL Bottom]**.

   ![Alignment options in the Styles tab of a column](assets/alignment_3.png)

1. Under **[!UICONTROL Padding]**, define the padding for all sides. 

   Select **[!UICONTROL Different padding for each side]** if you want to fine tune the padding. Click the lock icon to break synchronization.

   ![Padding section in the Styles tab of a column](assets/alignment_4.png)

1. Proceed similarly to adjust the other columns' alignment and padding.

1. Save your changes.

>[!TIP]
>
>When designing email content for Gmail on Android devices, ensure that images and dividers use column padding rather than large, fixed margins. Gmail on Android often renders oversized images and margins incorrectly, causing layout overflow or reduced divider lines. Use a smaller image width or rely on column-based padding for consistent display.
>
>To position a button, use the button **[!UICONTROL Margin]** setting rather than the container margin. Container margin on a button can render inconsistently in some email clients, such as Gmail mobile.

## Manage fragment padding with breadcrumb navigation {#fragment-padding-breadcrumb}

When working with [fragments](../content-management/fragments.md) in the Email Designer, you may encounter hidden or residual padding that affects mobile rendering differently than desktop. This is particularly common when fragments have been unlocked or when [inheritance has been broken](use-visual-fragments.md#break-inheritance), as leftover styling can remain in the underlying column or text components.

To identify and edit leftover padding in fragments:

1. Use the **[!UICONTROL Navigation tree]** or click directly on elements in the editor to select each parent structure or column within your fragment. This helps you locate hidden padding or margin that may be specific to mobile devices.

1. After selecting the element in the breadcrumb, navigate to the **[!UICONTROL Styles]** tab on the right.

1. Review the **[!UICONTROL Padding]** settings and remove or readjust the padding as needed to achieve correct mobile alignment.

1. If alignment issues persist when reusing fragments, repeat this process for other columns or text components within the fragment.

>[!NOTE]
>
>This behavior is expected when fragments are repeatedly inserted and removed, as styling rules can accumulate. Always verify padding values using the breadcrumb navigation, especially when targeting mobile devices.

{{$include /help/_includes/do-not-localize/email/ai-augmented-alignment-and-padding.md}}