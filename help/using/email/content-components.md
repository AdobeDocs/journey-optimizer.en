---
solution: Journey Optimizer
product: journey optimizer
title: Use Email Designer content components
description: Learn how to use content components in your emails
feature: Email Design
topic: Content Management
role: User
level: Beginner, Intermediate
keywords: components, Email Designer, editor, email
exl-id: a4aaa814-3fd4-439e-8f34-faf97208378a
TQID: https://experienceleague.adobe.com/t-8ADluALsr8pglh8Rv1y9TvObyUjjTAfXaagM-N7cs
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
  - id: cc72dcf1-72e1-48cc-b434-e7c27d62d67c
    internal-label: Accessibility
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
---
# Use the Email Designer content components {#content-components}

>[!BEGINSHADEBOX]

**On this page:** Learn how to add and configure Email Designer content components such as buttons, text, images, dividers, HTML, social links, offer decisions, grids, and tables to build your email content.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ac_content_components_email"
>title="About Content components"
>abstract="Content components are empty content placeholders that you can use to create the layout of an email."

>[!CONTEXTUALHELP]
>id="ac_content_components_landing_page"
>title="About Content components"
>abstract="Content components are empty content placeholders that you can use to create the layout of a landing page."

>[!CONTEXTUALHELP]
>id="ac_content_components_fragment"
>title="About Content components"
>abstract="Content components are empty content placeholders that you can use to create the layout of a fragment."

>[!CONTEXTUALHELP]
>id="ac_content_components_template"
>title="About Content components"
>abstract="Content components are empty content placeholders that you can use to create the layout of a template."

When creating your email content, **[!UICONTROL Content components]** allows you to further personalize your email with raw components that you can edit once placed in an email.

You can add as many content components as you need inside one or more structure components, which define the layout of your email.

>[!NOTE]
>
>The [European accessibility act](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32019L0882){target="_blank"} states that all digital communications should be accessible. Make sure you follow the specific guidelines listed on [this page](accessible-content.md) when leveraging content components to design emails in [!DNL Journey Optimizer], such as using accessible fonts, readable formats, and providing alternative text for images.

## Add content components {#add-content-components}

To add content components to your email and adjust them to your needs, follow the steps below.

1. In the Email Designer, use an existing content or drag and drop **[!UICONTROL Structure components]** into your empty content to define the layout of your email. [Learn how](content-from-scratch.md)

1. To access the **[!UICONTROL Content components]** section, select the corresponding button from the Email Designer left pane.

    ![Content components panel in Email Designer](assets/email_designer_content_components.png)

1. Drag and drop the content components of your choice inside the relevant structure components.

    ![Dragging content components into a structure](assets/email_designer_add_content_components.png)

    >[!NOTE]
    >
    >You can add several components into a single structure component and into each column of a structure component.

1. Select the newly added component.

1. Adjust the attributes and styling for each component using the **[!UICONTROL Settings]** and **[!UICONTROL Style]** tabs on the right. For example, you can change the text style, padding or margin of each component. [Learn more about alignment and padding](alignment-and-padding.md)

    ![Content component Settings and Style tabs](assets/email_designer_content_components_settings.png)

1. From the advanced menu of your **[!UICONTROL Content component]**, you can easily delete or duplicate any content components as needed. 

    ![Advanced menu for content component actions](assets/email_designer_content_components_settings_2.png)

## Container {#container}

To apply specific styling to a group of content components, you can add a **[!UICONTROL Container]** component and then add your desired content component(s) inside it. This enables you to apply a distinct style to the container, which will differ from the style applied to the content components inside.

For example, add a **[!UICONTROL Container]** component and then add a [Button](#button) component inside that container. You can use a specific background for the container, and another one for the button.

![Container component selected showing its Style settings in Email Designer](assets/email_designer_container_component.png)

## Button {#button}

Use the **[!UICONTROL Button]** component to insert one or multiple buttons into your email and redirect your email audience to another page.

1. Click your newly added button to personalize the text and to have access to the **[!UICONTROL Settings]** and **[!UICONTROL Styles]** tabs in the Email Designer right pane.

    ![Button component selected with the Settings tab open in Email Designer](assets/email_designer_button_component.png)

1. From the **[!UICONTROL Link]** menu, add the URL you want to redirect to when clicking the button.

1. Choose how your audience will be redirected with the **[!UICONTROL Target]** drop-down list:

    * **[!UICONTROL None]**: opens the link in the same frame as it was clicked (default).
    * **[!UICONTROL Blank]**: opens the link in a new window or tab.
    * **[!UICONTROL Self]**: opens the link in the same frame as it was clicked.
    * **[!UICONTROL Parent]**: opens the link in the parent frame.
    * **[!UICONTROL Top]**: opens the link in the full body of the window.

    ![Target drop-down list options for the Button component](assets/email_designer_button_link.png)

1. You can further personalize your button by changing styling attributes such as **[!UICONTROL Border]**, **[!UICONTROL Size]**, **[!UICONTROL Margin]**, etc. from the **[!UICONTROL Component settings]** pane.

## Text {#text}

Use the **[!UICONTROL Text]** component to insert text into your email, and adjust the style (border, size, padding, etc.) using the **[!UICONTROL Styles]** tab.

![Text component added in the Email Designer with Settings and Styles tabs highlighted](assets/email_designer_text_component.png)

1. Click your newly added component to personalize the text and to have access to the **[!UICONTROL Settings]** and **[!UICONTROL Styles]** tabs in the right pane of the Email Designer.

1. Change your text with the following options available in the toolbar. These options apply to the text you select, so you can use different styles within the same component:

    ![Text formatting toolbar in the Email Designer](assets/email_designer_27.png)

    * **[!UICONTROL Change text style]**: apply bold, italic, underline or strike through to your text.
    * **Change alignment**: choose between left, right, center or justified alignment for your text.
    * **[!UICONTROL Create list]**: add bullet or number list to your text.
    * **[!UICONTROL Set heading]**: add up to six heading levels to your text.
    * **Font size**: select the font size of your text in pixels.
    * **[!UICONTROL Change font color]**: choose the color of your font.  
    * **[!UICONTROL Insert link]**: add any type of link to your content. 
    * **[!UICONTROL Edit image]**: add an image or an asset to your text component. [Learn more about asset management](../integrations/assets.md)
    * **[!UICONTROL Add personalization]**: add personalization fields to customize the content from your profiles data. [Learn more about content personalization](../personalization/personalize.md)
    * **[!UICONTROL Show the source code]**: display the source code of your text. It cannot be modified.
    * **[!UICONTROL Enable conditional content]**: add conditional content to adapt the content of the component to the targeted profiles. [Learn more about dynamic content](../personalization/get-started-dynamic-content.md)
    * **[!UICONTROL Duplicate]**: add a copy of your text component.
    * **[!UICONTROL Delete]**: delete the selected text component from your email.

1. Adjust the other styling attributes such as text color, font family, border, padding, margin, etc. from the **[!UICONTROL Styles]** tab.

    The settings in the **[!UICONTROL Styles]** tab apply to the whole text component, while the toolbar formats only the text you select. The **[!UICONTROL Styles]** tab can therefore show a different value, such as the font size, than the one you set from the toolbar.

    ![Text component Styles tab showing font and background options](assets/email_designer_text_component_2.png)

## Divider {#divider}

Use the **[!UICONTROL Divider]** component to insert a dividing line to organize the layout and content of your email.

You can adjust styling attributes such as the line color, style and height from the **[!UICONTROL Settings]** and **[!UICONTROL Styles]** tabs.

![Divider component selected with its Style settings in Email Designer](assets/email_designer_divider.png)

## Html {#Html}

Use the **[!UICONTROL Html]** component to copy-paste the different parts of your existing HTML. This enables you to create free modular HTML components to reuse some external content.

1. Click on your newly added component, then select **[!UICONTROL Show the source code]** from the contextual toolbar to add your HTML.

    ![Html component selected with the Show the source code option highlighted](assets/email_designer_html_component.png)

1. Copy-paste the HTML code you want to add to your email and click **[!UICONTROL Save]**.

    ![Edit HTML dialog showing the code editor and Save option](assets/email_designer_html_content.png)

>[!NOTE]
>
>To simply make an external content compliant with the Email Designer, Adobe recommends creating a message from scratch and copy the content from your existing email into components.

## Dynamic Media Template {#dynamic-media-template}

Use the **[!UICONTROL Dynamic Media Template]** component to leverage personalized and interactive [dynamic media](../integrations/aem-dynamic.md) within your emails.

Use this component to insert a Dynamic Media Template from Adobe Experience Manager into your email content, and edit it directly in the Dynamic Media Template Editor, without leaving the Email Designer. You can also upload a PSD (Photoshop) file and edit it similarly as a Dynamic Media Template. [Learn more](../integrations/aem-dynamic.md#dynamic-media-template)

![Dynamic Media Template component highlighted with the Add Dynamic Media Template drop zone in Email Designer](../integrations/assets/dynamic-media-template-1.png)

## Image {#image}

Use the **[!UICONTROL Image]** component to insert an image file from your computer into your email content.

![Image component added with Browse and Import media options in Email Designer](assets/email_designer_image_content.png)

1. Select the newly added component.

1. From the **[!UICONTROL Settings]** tab, click **[!UICONTROL Browse]** to choose an image file from your assets or **[!UICONTROL Import media]** to upload an asset to Adobe Experience Manager Assets.

   To learn more about [!DNL Adobe Experience Manager Assets], refer to [Adobe Experience Manager Assets documentation](https://experienceleague.adobe.com/docs/experience-manager-assets-essentials/help/introduction.html){target="_blank"}.

    >[!NOTE]
    >
    > To ensure your links remain active and avoid any expiration issues, we recommend using Adobe Assets instead of relying on a source URL for your images.

1. You can also directly search in Adobe Stock with the **[!UICONTROL Find Adobe Stock photos]** option.

1. Click your newly added component and set up your image properties:

    * **[!UICONTROL Image title]** lets you define a title to your image.
    * **[!UICONTROL Alt text]** lets you define the caption linked to your image. This corresponds to the alt HTML attribute. [Learn more](../email/accessible-content.md#alt-text)

    ![Image title and Alt text fields in the Settings tab of the Image component](assets/email_designer_10.png)

1. You can also choose to **[!UICONTROL Find similar Stock photos]**. [Learn more](../integrations/stock.md)

1. From the **[!UICONTROL Styles]** tab, adjust the other styling attributes such as margin, border, etc. or adding a link to redirect your audience to another content from the **[!UICONTROL Component settings]** pane.

## Social {#social}

Use the **[!UICONTROL Social]** component to insert links to social media pages into your email content.

1. Select your newly added component. In the **[!UICONTROL Social]** field of the **[!UICONTROL Settings]** tab, choose which social media you want to add or remove.

    ![Social media selection drop-down list for the Social component](assets/email_designer_20.png)

1. Choose the size of your icons through the dedicated field.

1. Click each of your social media icons to configure the **[!UICONTROL URL]** to which your audience will be redirected.

    ![URL and Alt text fields for a social media icon in the Social component](assets/email_designer_21.png)

1. You can also change the icons of each of your social media if needed from your Assets.

1. Adjust the other styling attributes such as style, margin, border, etc. from the **[!UICONTROL Styles]** tab.

## Offer decision {#offer-decision}

Use the **[!UICONTROL Offer decision]** component to insert offers into your messages. The [decision management](../offers/get-started/starting-offer-decisioning.md) engine will pick the best offer to deliver to your customers.

1. Select the newly added component and click **[!UICONTROL Add]** to select your **[!UICONTROL Offer decision]**.

    ![Offer decision component with the Add button in Email Designer](assets/component_offers.png)

1. From the drop-down, select your **[!UICONTROL Placements]**.

1. Then, select the **[!UICONTROL Offer decision]** you want to add to your content and click **[!UICONTROL Add]**.

    ![Select Offer decision dialog with placements and offer list](assets/component_offers_2.png)

1. From the **[!UICONTROL Offer decision]** tab, you can preview or change the inserted Offer.

Learn how to add personalized offers into an email in [this section](add-offers-email.md).

>[!IMPORTANT]
>
>If changes are made to an offer decision which is being used in a journey's message, you need to unpublish the journey and republish it.  This will ensure that the changes are incorporated into the journey's message and that the message is consistent with the latest updates.

## Grid {#grid}

Use the **[!UICONTROL Grid]** component to organize content into a structure composed of rows and columns, where each cell can contain other content components.

![Grid component added with empty cells ready for content in Email Designer](assets/email_designer_grid_component.png){width="90%"}

1. Just like the [Container](#container) component, drag and drop other content components into each cell of the grid.

    For example, you can add a **[!UICONTROL Text]** component, an **[!UICONTROL Image]** component, and two **[!UICONTROL Button]** components. You can then add an image and edit the content of each component individually.

    ![Text, Image, and Button components added inside grid cells](assets/email_designer_grid_component_2.png){width="90%"}

1. To adjust the structure of your grid, select it and go to the **[!UICONTROL Settings]** tab of the Email Designer right pane.

    ![Grid Settings tab showing number of columns, rows, and spacing options](assets/email_designer_grid_component_3.png){width="90%"}

1. You can define how many columns and rows the grid contains, edit the spacing between columns and rows, and change the width of each individual column in percentage.

    >[!NOTE]
    >
    >Use the **[!UICONTROL Do not stack columns on mobile]** option to preserve the grid layout on mobile devices instead of stacking columns vertically.

1. Drop other content components into each cell as needed, and adjust styling from the **[!UICONTROL Styles]** tab for each component.

## Table {#table}

Use the **[!UICONTROL Table]** component to structure content in rows and columns directly within your email, creating clear, organized layouts without relying on custom HTML.

![Table component added below an image in Email Designer](assets/email_designer_table_component.png){width="90%"}

1. Once added, click the component and select the **[!UICONTROL Settings]** tab of the Email Designer right pane.

1. From there, you can adjust the number of rows and columns for your table.

    ![Table Settings tab showing columns, rows, and header row options](assets/email_designer_table_component_2.png)

1. Use the **[!UICONTROL Include header row]** option (enabled by default) to add a header row to your table, and toggle the **[!UICONTROL Stripe rows]** option to apply alternating row colors for improved readability.

1. You can also click the arrows corresponding to a column or a row directly in the table, and use the contextual menu to add or delete a row or a column.

    ![Contextual menu to add or delete rows and columns in a table](assets/email_designer_table_component_3.png)

1. Adjust other styling attributes such as cell color, font size, text alignment, or font color from the **[!UICONTROL Styles]** tab.

{{$include /help/_includes/do-not-localize/email/ai-augmented-content-components.md}}
