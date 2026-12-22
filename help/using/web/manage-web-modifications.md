---
title: Manage web modifications
description: Learn how to manage modifications in Journey Optimizer web page content
feature: Web Channel
topic: Content Management
role: User
level: Beginner, Intermediate
exl-id: 213511b4-7556-4a25-aa23-b50acd11cd34
TQID: https://experienceleague.adobe.com/8T04E9mgfsmZxHAv0lSgWd9owrKjxW9xWRE76iYMvz8
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: d0a62d3c-b79e-47e4-929e-40ef3cffa037
    internal-label: Communication channels
  - id: a984631b-2bae-4860-9b15-69c41a799dcb
    internal-label: APIs and SDKs
subfeature_v2:
  - id: c618a0dc-1818-4c6d-9916-0d92e6796f24
    internal-label: Web channel
  - id: d056adbe-402d-4f42-9746-f3d424e598b1
    internal-label: Web SDK
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
topic_v2:
  - id: a004cc84-67b9-4a33-a3a7-8ec7273ef4dc
    internal-label: Metadata
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
  - id: e9001ce2-5245-4a8e-8601-dd958009072f
    internal-label: Web experience
---
# Manage web modifications {#manage-web-modifications}

>[!BEGINSHADEBOX]

**On this page:** Learn how to review, delete, and undo the changes applied to your web page from the Modifications pane, and how to add CSS selector and page head modifications directly in Adobe Journey Optimizer.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_web_designer_modifications"
>title="Easily manage all your changes"
>abstract="Using this pane, you can navigate through and manage all the adjustments and styles you added to your web page."

You can easily manage all the components, adjustments and styles you added to your web page. You can also add modifications directly from the dedicated pane.

## Work with the Modifications pane {#use-modifications-pane}

To review and manage your web experience changes in the Modifications pane, follow these steps:

1. Select the **[!UICONTROL Modifications]** icon to display the corresponding pane on the left.

    ![Modifications pane listing the changes made to the page](assets/web-designer-modifications-pane.png)

1. You can review each of the changes you made to the page.

1. Select an unwanted modification and click the **[!UICONTROL Delete modification]** option from the **[!UICONTROL More actions]** button to remove it.

    ![Delete modification option in the More actions menu of a modification](assets/web-designer-modifications-delete.png)

    >[!CAUTION]
    >
    >Proceed with care when deleting an action as it may impact subsequent actions.

1. If you are authoring a [single-page application](web-spa.md), you can apply any modification to other views. [Learn more](web-spa.md#apply-modifications-views)

1. To delete multiple modifications at the same time, click the **[!UICONTROL Select]** button on top of the **[!UICONTROL Modifications]** pane, check the modifications of your choice and click the **[!UICONTROL Delete]** icon.

    ![Modifications pane with two modifications selected and the Delete icon](assets/web-designer-modifications-select-delete.png)

1. Use the **[!UICONTROL More actions]** button on top of the **[!UICONTROL Modifications]** pane to delete all modifications at once.

    ![More actions menu on top of the Modifications pane with delete all options](assets/web-designer-delete-modifications.png)

1. You can also delete only the invalid modifications, meaning the changes that were overridden by other changes. For example, if you modify the color of a text and then you delete that text, the color modification becomes invalid as the text does not exist anymore.

1. You can cancel and redo actions using the **[!UICONTROL Undo/Redo]** button on top right of the screen.

    ![Undo/Redo button with the Undo and Redo options in the web designer](assets/web-designer-undo-redo.png)

    Click and hold the button to switch between the **[!UICONTROL Undo]** and **[!UICONTROL Redo]** options. Then click the button itself to apply the desired action.

## Add modifications from the dedicated pane {#add-modifications}

When editing a page using the web designer, you can add new changes to your content directly from the **[!UICONTROL Modifications]** pane - without the need to select a component and edit it from the web designer interface. Follow the steps below.

1. From the **[!UICONTROL Modifications]** pane, click the **[!UICONTROL More actions]** button.

1. Select **[!UICONTROL Add a modification]**.

    ![Add a modification option in the More actions menu of the Modifications pane](assets/web-designer-add-modification.png)

1. Select the modification type:

    * **[!UICONTROL CSS Selector]** - [Learn more](#css-selector)
    * **[!UICONTROL Page `<Head>`]** - [Learn more](#page-head)

1. Enter your content and **[!UICONTROL Save]** your changes.

1. Click the **[!UICONTROL More actions]** button next to your modification and select **[!UICONTROL Info]** to display its details.

    ![Info details of a Set Page Head modification in the Modifications pane](assets/web-designer-add-modification-info.png)

### CSS selector {#css-selector}

To add a **CSS Selector** type modification, follow the steps below.

1. Select **[!UICONTROL CSS Selector]** as the modification type.

1. The **[!UICONTROL CSS Element Selector]** field helps you find and select the HTML elements (or nodes in the DOM tree) you want to apply changes on. <!--specify the desired CSS element that you want to modify.-->

    ![Add a modification pane with CSS Selector as the Modification type](assets/web-designer-add-modification-css.png)

1. Select an action type (**[!UICONTROL Set Content]** or **[!UICONTROL Set Attribute]**) and fill in the required information/content.

    * **[!UICONTROL Set Content]**: specify the content that goes into the element identified by the **[!UICONTROL CSS Element Selector]** field.

    * **[!UICONTROL Set Attribute]**: specify an attribute to be associated with the current CSS selector so that this selector can then be identified also by this attribute. To do so, enter a name in the **[!UICONTROL Attribute name]** field and a value in the **[!UICONTROL Content]** field. If the attribute already exists, the value is updated; otherwise a new attribute is added with the specified name and value.

        ![Add a modification pane with Set attribute as the Action Type](assets/web-designer-add-modification-css-attribute.png)

### Page `<head>` {#page-head}

>[!CONTEXTUALHELP]
>id="ajo_web_designer_head"
>title="Add custom code"
>abstract="The HEAD element is a container for metadata and is placed between the HTML tag and the BODY tag. Add only SCRIPT and STYLE elements. Adding DIV tags and other elements might cause remaining HEAD elements to pop into the BODY."

You can add custom code using the **[!UICONTROL Page `<head>`]** modification type.

The `<head>` element is a container for metadata (data about data) and is placed between the `<html>` tag and the `<body>` tag. In this case, code does not wait for body or page-load events - it is executed at the beginning of the page load.

The `<head>` element is commonly used to add JavaScript or CSS code to the top of the page. Selectors for subsequent visual actions depend on the HTML elements added in this tab.

To add a **Page `<head>`** type modification, follow the steps below.

1. Select **[!UICONTROL Page `<head>`]** as the modification type.

    ![Add a modification pane with Page head as the Modification type](assets/web-designer-add-modification-head-type.png)

1. Add your custom code in the **[!UICONTROL Content]** box.

    >[!CAUTION]
    >
    >You can only add `<script>` and `<style>` elements to the `<head>` section. Adding `<div>` tags and other elements might cause remaining `<head>` elements to pop into the `<body>`.

1. Click the **[!UICONTROL Advanced editing options]** button. The personalization editor opens.

    ![Advanced editing options button in the Add a modification pane](assets/web-designer-add-modification-head-advanced.png)

    You can leverage the [!DNL Journey Optimizer] personalization editor with all its personalization and authoring capabilities. [Learn more](../personalization/personalization-build-expressions.md)

#### Custom code examples {#custom-code-examples}

You can use the **[!UICONTROL Page `<head>`]** modification type to:

* Use JavaScript inline or link to an external JavaScript file.

    For example, to change an element's color:

    ```
    <script type="text/javascript">
    document.getElementById("element_id").style.color = "blue";
    </script>

    ```

* Configure a style inline or link to an external stylesheet.

    For example, to define a class for an overlay element:

    ```
    <style>
    .overlay
    { position: absolute; top:0; left: 0; right: 0; bottom: 0; background: red; }
    </style>
    ```

#### Custom code best practices {#custom-code-best-practices}

+++ **Always wrap the custom code in one element.**

For example:

```
<script>
// Code goes here
</script>
```

In the case that any modifications are needed, make changes inside this container.

If you do not need the custom code anymore, just leave this container empty, but do not remove it. This ensures other experience modifications are not affected.

+++

+++ **Do not perform document.write actions in custom code scripts.**

Scripts are executed asynchronously. This often causes document.write actions to appear in the wrong place on your page. Using document.write in scripts created in custom code is not recommended.

+++

+++ **If you create an element and then modify it, do not delete the original element.**

Each change creates a new element in the **[!UICONTROL Modifications]** panel. Because the second action modifies Element 1, if you delete Element 1, that action no longer has anything to modify, so the change no longer works.

+++

+++ **Be careful when using the [!UICONTROL Page `<head>`] modification type for two campaigns impacting the same URL.**

If you use the **[!UICONTROL Page `<head>`]** modification type for two campaigns impacting the same URL, the JavaScript is injected into the page from both campaigns. [!DNL Journey Optimizer] automatically determines the order of the delivered content. Make sure the code does not depend on placement. It is up to you to make sure there are no conflicts in the code.

+++

{{$include /help/_includes/do-not-localize/web/ai-augmented-manage-web-modifications.md}}
