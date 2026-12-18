---
solution: Journey Optimizer
product: journey optimizer
title: Customizable fragments
description: Learn how to customize fragments by making some of their fields editable.
feature: Fragments
topic: Content Management
role: User
level: Beginner, Intermediate
exl-id: cd47ca1d-f707-4425-b865-14f3fbbe5fd1
TQID: https://experienceleague.adobe.com/cwg-nGPftYg6UgVSKXZPdW6DZr4-m5UM5Wqzfx3w028
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: dc22c819-3f29-4e91-8b7d-5c6719831141
    internal-label: Content management
  - id: fe338112-e2ce-4876-8989-fc4d497613f1
    internal-label: Email
subfeature_v2:
  - id: c6e980f5-2d4f-494f-beef-186b9ecf1513
    internal-label: Fragments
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
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
---
# Customizable fragments {#customizable-fragments}

>[!BEGINSHADEBOX]

**On this page:** Learn how to make specific fields in visual and expression fragments editable so users can customize them when adding the fragment to a campaign or journey, without breaking inheritance from the original fragment.

>[!ENDSHADEBOX]

When fragments are used in a campaign or journey action, they are locked by default due to inheritance. This means any changes made to a fragment are automatically propagated to all campaigns and journeys where the fragment is used.

With **customizable fragments**, specific fields within a fragment can be defined as editable when the fragment is added to a campaign or journey action. For example, suppose you have a fragment with a banner, some text, and a button. You can designate certain fields, such as the image or button target URL, as editable. This allows users to modify these elements when they incorporate the fragment into their campaign or journey, providing a tailored experience without affecting the original fragment.

Customizable fragments eliminate the need to break fragment inheritance, which previously stopped centralized changes at fragment level from being propagated to the campaigns and journeys. This approach allows content portions to be adjusted at the time of use, offering the flexibility to override default values with context-specific details.

By leveraging customizable fragments, you can efficiently manage and personalize your content without creating entirely new content blocks or disrupting the inheritance from the original fragment. This ensures that changes made at the fragment level are still propagated, while allowing for necessary customization at the campaign or journey level.

Both visual and expression fragments can be marked as customizable. For detailed instructions on how to proceed with each type of fragment, refer to the sections below.

![Walkthrough of making fields editable in a fragment](../content-management/assets/do-not-localize/gif-fragments.gif)

## Add editable fields to visual fragments {#visual}

To make portions of a visual fragment editable, follow these steps:

>[!NOTE]
>
>Editable fields can be added to **image**, **text** and **button** components. For **HTML** components, editable fields are added using the personalization editor, similar to expression fragments. [Learn how to add editable fields in HTML components and expression fragments](#expression)

1. Open the fragment content edition screen.

1. Select the component in your fragment where you want to configure editable fields.

1. The component properties pane opens on the right-hand side. Select the **Editable fields** tab, then toggle the **Enable edition** option.

1. All the fields that can be edited for the selected component are listed in the pane. The available fields for editing depend on the selected component type.

    In the example below, we allow the editing of the "Click here" button URL.

    ![Editable fields tab of the Button component with Enable edition turned on](assets/fragment-param-enable.png)

1. Click the **Overview** to check all the editable fields and their default values.

    In this example, the button URL field displays with the default value defined in the component. This value will be customizable by users after they have added the fragment to their content.

    ![Editable fields dialog previewing the default URL of the Button component](assets/fragment-param-preview.png)

1. When ready, save your changes to update the fragment.

1. After adding the fragment into an email, users will be able to customize all the editable fields configured in the fragment. [Learn how to customize editable fields in a visual fragment](../email/use-visual-fragments.md#customize-fields)

>[!CAUTION]
>
>When both the **label** and **URL** of a button component are made editable in a fragment, tracking reports show the URL instead of the button label. [Learn more about tracking](../email/message-tracking.md)

## Enable rich text editing in a customizable visual fragment {#rich-text-visual}

>[!CONTEXTUALHELP]
>id="ajo_editable_fragment_compatibility"
>title="Legacy fragment"
>abstract="Editable fields in this fragment are in text-only mode. This means you can only enter plain text when editing this fragment in emails—full formatting options such as bold, italic, hyperlinks, and line breaks are not supported. Click <b>Enable</b> to allow rich text in editable fields when using the fragment in an email."

>[!CONTEXTUALHELP]
>id="ajo_editable_field_compatibility"
>title="Legacy fragment"
>abstract="This editable field is in text-only mode. Full formatting options (bold, italic, hyperlinks, line breaks, etc.) are not available until the fragment is upgraded to rich-text mode. Go to the fragment body settings and click <b>Enable</b> to unlock rich text in editable fields."
>additional-url="https://experienceleague.adobe.com/en/docs/journey-optimizer/using/channels/email/design-email/add-content/use-visual-fragments#customize-fields" text="Customize editable fields in a fragment"

>[!CONTEXTUALHELP]
>id="ac_editable_fragment_compatibility"
>title="Legacy fragment"
>abstract="Editable fields in this fragment are in text-only mode. Full formatting options (bold, italic, hyperlinks, line breaks, etc.) are not available until the fragment is upgraded to rich-text mode. To unlock this mode, open the fragment editor and click <b>Enable</b>."
>additional-url="https://experienceleague.adobe.com/en/docs/journey-optimizer/using/channels/email/design-email/add-content/use-visual-fragments#customize-fields" text="Customize editable fields in a fragment"

Rich text <!--— including bold, italic, line breaks, and hyperlinks —-->is now natively supported in customizable visual fragments.

When a customizable visual fragment is used in an email, you can leverage full formatting options such as bold, italic, line breaks, bulleted lists, and hyperlinks, directly within any editable field in the **[!UICONTROL Text]**, **[!UICONTROL Button]**, and **[!UICONTROL Html]** components of the fragment. [Learn how to customize editable fields](../email/use-visual-fragments.md#customize-fields) 

However, if you created fragments and defined editable fields before the rich-text capability was introduced, the editable fields are set to text-only mode by default.

* A compatibility warning is displayed in the fragment editor.

    ![Compatibility warning with Enable button in the fragment editor](assets/fragment-custom-compatibility.png){width="100%"}

    To unlock rich-text mode for these editable fields when using the fragment in an email, click the **Enable** button and save the fragment.

* Once you have added the fragment to an email, a compatibility warning is also displayed when selecting the fragment in the Email Designer.

    ![Fragment pane of the Email Designer with a compatibility warning](assets/email-fragment-custom-compatibility.png)

    To upgrade the fragment to rich-text mode, use the **Open fragment** button to access the fragment editor and click the **Enable** button and save the fragment.

Until the rich-text mode is unlocked, the legacy customizable visual fragments continue to support plain text only. Users cannot enter rich text into the editable fields of these fragments. Editable text in these fragments can also be cut off when the fragment is rendered. To avoid this, enable rich-text mode.

>[!CAUTION]
>
>Enabling rich text may cause styling loss in journeys, campaigns, or templates already using the fragment. To work around this, either correct the styling in the affected contents (email or template), or create a new fragment with rich text enabled, then replace the old fragment with the new one in your contents.

## Add editable fields to HTML components and expression fragments {#expression}

To make portions of an HTML component or an expression fragment editable, you must use a specific syntax in the expression editor. This involves declaring a **variable** with a default value that users can override after adding the fragment to their content.

For example, suppose you want to create a fragment to add to your emails, and allow users to customize a specific color used in different locations, such as frames or buttons' background colors. When creating your fragment, you need to declare a variable with a **unique ID**, for example "color", and call it at the desired locations in the fragment content where you want to apply this color. When adding the fragment to their content, users will be able to customize the color used wherever the variable is referenced.

For HTML components, only specific elements can become editable fields. Expand the section below for more information.

+++Editable elements in HTML components:

The elements below can become editable fields in an HTML component: 

* A portion of text 
* A full URL for link or image (does not work with portion of a URL) 
* Entire CSS property (does not work with partial property) 

For example, in the code below, each element highlighted in red can become a property:

![HTML code of a fragment with style values that can become editable properties](assets/fragment-html.png){width="70%"}

+++

To declare a variable and use it in your fragment, follow these steps:

1. Open your expression fragment, then edit its content in the personalization editor. 

    ![Show the source code button in the toolbar of an HTML component](assets/fragment-html-edit.png)

    For HTML components, select the component in the fragment and click the **Show the source code** button. 

1. Declare the variable you want users to edit. Navigate to the **Helper functions** menu in the left navigation pane and add the **inline** helper function. The syntax to declare and call the variable is automatically added in your content.
    
    ![Inline helper function in the Helper functions menu of the personalization editor](assets/fragment-add-helper.png)

1. Replace `"name"` with a unique ID to identify the editable field.

    >[!NOTE]
    >
    >The field ID must be unique and must not have spaces. This ID should be used everywhere in your content where you want to display the variable's value.

1. Adapt the syntax to suit your needs by adding parameters detailed in the table below:

    | Action | Parameter| Example |
    | ------- | ------- | ------- |
    |Declare an editable field with a **default value**. When adding the fragment to your content, this default value will be used if you do not customize it.|Add the default value between the inline tags.|`{{#inline "editableFieldID"}}default_value{{/inline}}`|
    |Define a **label** for the editable field. This label will display in the Email Designer when editing the fragment's fields.|`name="title"`|`{{#inline "editableFieldID" name="title"}}default_value{{/inline}}`|
    |Declare an editable field containing an **Image source** that needs to be published.|`assetType="image"`|`{{#inline "editableFieldID" assetType="image"}}default_value{{/inline}}`|
    |Declare an editable field containing a **URL** that needs to be tracked.<br/>Note that out-of-the-box "Mirror page URL" and "Unsubscribe link" predefined blocks cannot become editable fields.|`assetType="url"`|`{{#inline "editableFieldID" assetType="url"}}default_value{{/inline}}`|

1. Use the `{{{name}}}` syntax in your code at every place where you want to display the value of the editable field. Replace `name` with the unique ID of the field defined earlier.

    ![Editable field variable called in the code of an expression fragment](assets/fragment-call-variable.png)

1. Save and publish your fragment.

When adding the fragment to their email content, users can now override the variables' default values with their chosen values:

* For expression fragments, a specific syntax is used to override variable values. [Learn how to customize editable fields in an expression fragment](../personalization/use-expression-fragments.md#customize-fields)

* For HTML components, the variable displays in the list of editable fields in the Email Designer. [Learn how to customize editable fields in a visual fragment](../email/use-visual-fragments.md#customize-fields)

### Example: customizable expression fragment {#example}

In the example below, we are creating an expression fragment presenting new sports collections. By default, the fragment displays this content: *Looking for more? Don't miss our latest sports collection!*

We want to allow users to replace "sports" in this content with the sport of their choice. For example: *Looking for more? Don't miss our latest yoga collection!*

To do so:

1. Declare a "sport" variable with the ID "sport".

    By default, if users do not change the variable's value after adding the fragment in their content, it will show the value defined between the `{{#inline}}` and `{{/inline}}` tags, i.e. "sports".

1. Add the ``{{{sport}}}`` syntax in the fragment content where you want to display the variable value, i.e. "sports" by default, or the value chosen by users.

    ![Expression fragment with a sport variable declared and displayed in its content](assets/fragment-expression-custom.png)

1. When adding the expression fragment to their content, users can change the variable's value with their choice directly from the expression editor. [Learn how to customize editable fields in an expression fragment](../personalization/use-expression-fragments.md#customize-fields)

    ![Expression editor with a fragment added and a custom value for its variable](assets/fragment-expression-use.png)

<!--
## Add rich text to a customizable fragment {#rich-text}

Rich text such as line breaks, bold, italics etc., can be added to a customizable fragment by using HTML components. To do so, follow the steps below.

➡️ [Learn how to add and use rich text in a customizable fragment in this video](#video)

### Create a fragment including rich text {#add-rich-text}

The approach below (using HTML components with inline variables) remains fully supported for advanced HTML-based scenarios??

1. Create a visual [fragment](create-fragments.md) and start adding components.

1. Add an [HTML component](../email/content-components.md#HTML) and open the HTML editor.

1. Navigate to the **[!UICONTROL Helper functions]** menu in the left navigation pane and add the **inline** helper function.

1. Replace `"name"` with the ID you want to use for your editable content, for example "EditableContent".

1. Replace `render_content` with the HTML code corresponding to the default rich content you want. You can add bold, italic, line breaks, bulleted lists, etc.

    ![](assets/fragment-rich-editable-content.png)

1. Within the same HTML component, add another **inline** helper function for your styling elements.

1. Replace `"name"` and `render_content` with the ID and HTML code corresponding to the default styling you want.

    ![](assets/fragment-rich-editable-styling.png)

1. Save your content. The selected editable fields are displayed on the right-hand side.

    ![](assets/fragment-rich-editable-fields.png)

1. Save and [publish](create-fragments.md#publish) the fragment.

### Use rich text in customizable fragments {#use-rich-text}

When adding the fragment to your email, you can now edit the rich text content and styling that you created. As a marketer, follow the steps below.

1. [Create an email](../email/create-email.md) in a campaign or a journey, then add the fragment with rich text that was [created](#add-rich-text).

    You can see the two editable fields that were created on the right-hand side.

    ![](assets/fragment-use-rich-editable-fields.png)

1. Use either simulation method to see how the editable content and styling render: click **[!UICONTROL Simulate content]** to test content variations with sample input data or AI auto-generation, or click **[!UICONTROL Simulate content]**, then select **[!UICONTROL Simulate content (AEP profiles)]** from the dropdown to preview with test profiles. [Learn more on previewing content](preview-test.md)

1. Select the **[!UICONTROL Add personalization]** icon next to one of the editable fields.

1. In the personalization editor that opens, update the styling and/or content as wanted by adding or removing elements of the editable field.

    ![](assets/fragment-rich-editable-fields-update-styling.png)

## How-to video {#video}

This video shows how to make HTML components within a fragment editable, allowing for dynamic updates to both content and styling.

>[!VIDEO](https://video.tv.adobe.com/v/3464363/?learn=on&#x26;enablevpops)
-->

{{$include /help/_includes/do-not-localize/content-management/ai-augmented-customizable-fragments.md}}
