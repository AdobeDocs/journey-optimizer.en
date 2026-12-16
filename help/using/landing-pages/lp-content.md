---
solution: Journey Optimizer
product: journey optimizer
title: Define landing page-specific content
description: Learn how to design landing page specific content in Journey Optimizer
feature: Landing Pages
topic: Content Management
role: User
level: Beginner
keywords: landing, landing page, creation, page, form, component
exl-id: 5bf023b4-4218-4110-b171-3e70e0507fca
TQID: https://experienceleague.adobe.com/F-E8Fy-EYYhS-PqrpQJZKO4MUKfJBTWX9V0DpUyudXU
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: dc22c819-3f29-4e91-8b7d-5c6719831141
    internal-label: Content management
  - id: fe338112-e2ce-4876-8989-fc4d497613f1
    internal-label: Email
subfeature_v2:
  - id: b19d9237-76be-466d-a869-aacf2d72205f
    internal-label: Landing pages
  - id: d595a60b-bcf5-4a63-a189-66a0be755cc7
    internal-label: Templates
  - id: fb9a80eb-bebc-492f-a0e9-584595621ebb
    internal-label: Publish
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
topic_v2:
  - id: cc72dcf1-72e1-48cc-b434-e7c27d62d67c
    internal-label: Accessibility
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
---
# Define landing page-specific content {#lp-content}

>[!BEGINSHADEBOX]

**On this page:** The form component turns a static landing page into an interactive experience — add it so visitors can opt in or out, manage their subscriptions, or submit data that flows straight into your Experience Platform datasets.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ac_lp_components"
>title="Use content components"
>abstract="Content components are empty content placeholders that you can use to create the layout of a landing page. To define specific content that will enable users to select and submit their choices, use the form component."
>additional-url="https://experienceleague.adobe.com/en/docs/journey-optimizer/using/channels/email/design-email/add-content/content-components#add-content-components" text="Add content components"
    
To design your landing page content, you can use the same components as for an email. [Learn more](../email/content-components.md#add-content-components)

To design specific content that will enable users to select and submit their choices, use the **form component**:

* For opt-in, opt-out, and subscription scenarios, use the [built-in form component](#use-form-component) and define its [landing page-specific styles](#lp-form-styles).

* To let users submit data through a specific form (for example to enrich an [!DNL Experience Platform] dataset), [embed a published form](#embed-form) on a **[!UICONTROL Data Capture]** landing page. [Learn more about creating forms](lp-forms.md)

>[!NOTE]
>
>You can also create a click-through landing page without a **[!UICONTROL Form]** component. In that case, the landing page will be displayed to users, but they will not be required to submit any form. This can be useful if you only want to showcase a landing page without requiring any action from your recipients such as opt-in or opt-out, or want to provide information that does not require user input.

Using the landing page content designer, you can also leverage contextual data coming from the primary page in a subpage. [Learn more](#use-primary-page-context)

>[!NOTE]
>
>The [European accessibility act](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32019L0882){target="_blank"} states that all digital communications should be accessible. Make sure you follow the specific guidelines listed on [this page](../email/accessible-content.md) when designing content in [!DNL Journey Optimizer].

## Use the form component {#use-form-component}

>[!CONTEXTUALHELP]
>id="ac_lp_formfield"
>title="Set the form component fields"
>abstract="Define how your recipients will see and submit their choices from your landing page."
>additional-url="https://experienceleague.adobe.com/en/docs/journey-optimizer/using/landing-pages/landing-pages-design/lp-content#lp-form-styles" text="Define landing page form styles"

>[!CONTEXTUALHELP]
>id="ac_lp_submission"
>title="What happens when clicking the button"
>abstract="Define what will happen upon users submitting the landing page form."

To define specific content that will enable users to select and submit their choices from your landing page, use the **[!UICONTROL Form]** component. To do so, follow the steps below.

1. Drag and drop the landing page-specific **[!UICONTROL Form]** component from the left palette into the main workspace.

    ![Landing page designer with the Form component highlighted at the bottom of the Contents list and an arrow pointing to the main workspace.](assets/lp_designer-form-component.png)

    >[!NOTE]
    >
    >The **[!UICONTROL Form]** component can only be used once on the same page.

1. Select it. The **[!UICONTROL Form content]** tab displays in the right palette to let you edit the different fields of the form.

    ![Right palette of the Form component highlighted, with the Content tab showing Form fields, the Checkbox 1 label and update options, and a collapsed Call to action section.](assets/lp_designer-form-content-options.png)

    >[!NOTE]
    >
    >Switch to the **[!UICONTROL Styles]** tab at any time to edit the styles of your form component content. [Learn more](#define-lp-styles)

1. From the **[!UICONTROL Checkbox 1]** section, you can edit the label corresponding to this checkbox.

1. Define if this checkbox is to opt users in or out: do they agree to receive communications or do they ask not to be contacted anymore?

    ![Checkbox 1 section with the three update options highlighted: Opt in if checked, Opt out if checked, and Opt in if checked, opt out if unchecked.](assets/lp_designer-form-update.png)

    Select amongst the three options below:

    * **[!UICONTROL Opt in if checked]**: users need to check the box to consent (opt-in).
    * **[!UICONTROL Opt out if checked]**: users need to check the box to remove their consent (opt-out).
    * **[!UICONTROL Opt in if checked, opt out if unchecked]**: this option enables you to insert a single checkbox for opt-in/opt-out. Users need to check the box to consent (opt-in), and uncheck it to remove their consent (opt-out).

1. For opt-in/opt-out checkboxes, select **[!UICONTROL Make form field mandatory]** if you want to require users to select this checkbox before they can submit the form.

    >[!NOTE]
    >
    >This option is selected by default.

    If this option is enabled and the user does not select the checkbox, the form cannot be submitted.

1. Choose what will be updated between the three following options:

    ![Dropdown list below the update options expanded and highlighted, offering Subscription list, Channel for email, and Email identity.](assets/lp_designer-form-update-options.png)

    * **[!UICONTROL Subscription list]**: You must select the subscription list that will be updated if the profile selects this checkbox. Learn more about [subscription lists](subscription-list.md). Each subscription list can be used only once on a primary page.

        <!--![Checkbox 1 section with the Subscription list option highlighted and a subscription list already selected.](assets/lp_designer-form-subs-list.png)-->

    * **[!UICONTROL Channel (email)]**: The opt-in or opt-out applies to the whole channel. For example, if a profile that opts out has two email addresses, both addresses will be excluded from all your communications.

    * **[!UICONTROL Email identity]**: The opt-in or opt-out only applies to the email address that was used to access the landing page. For example, if a profile has two email addresses, only the one that was used to opt in will receive communications from your brand.

1. Click **[!UICONTROL Add field]** > **[!UICONTROL Checkbox]** to add another checkbox. Repeat the steps above to define its properties.

    ![Form fields now listing Checkbox 2, with the Add field button and the new Checkbox 2 section highlighted, and the new checkbox shown in the form preview.](assets/lp_designer-form-checkbox-2.png)

1. You can also add a **[!UICONTROL Text field]**.

    ![Add field menu highlighted, offering Text field and Checkbox, with the form preview showing a new Text field above the two checkboxes.](assets/lp_designer-form-add-text-field.png)

    * Enter the **[!UICONTROL Label]** that will be displayed on top of the field in the form.
    
    * Enter a **[!UICONTROL Placeholder]** text. It will be displayed inside the field before the user fills in the field.

    * Check the **[!UICONTROL Make form field mandatory]** option if needed. In that case, the landing page can only be submitted if the user has filled in this field. If a mandatory field is not filled in, an error message will display when the user submits the page.

    ![Text field 1 section highlighted with a label, a placeholder and the Make form field mandatory option checked, matching the text field shown in the form.](assets/lp_designer-form-text-field.png)

1. Once you have added all the desired checkboxes and/or text fields, click **[!UICONTROL Call to action]** to expand the corresponding section. It enables you to define the behavior of the button in the **[!UICONTROL Form]** component.

    ![Call to action section expanded and highlighted, with the Button label, the On form submission Confirmation action and Error action dropdowns, and the Additionally update options.](assets/lp_designer-form-call-to-action.png)

1. Define what will happen upon clicking the button:

    * **[!UICONTROL Redirect URL]**: Enter the URL of the page the users will be redirected to.
    * **[!UICONTROL Confirmation text]**: Type the confirmation text that will be displayed.
    * **[!UICONTROL Link to a subpage]**: Configure a [subpage](create-lp.md#configure-subpages) and select it from the drop-down list that displays.

    ![Confirmation action dropdown open and highlighted, listing Redirect URL, Confirmation text and Link to a sub page.](assets/lp_designer-form-confirmation-action.png)

1. Define what will happen upon clicking the button in case an error occurs:

    * **[!UICONTROL Redirect URL]**: Enter the URL of the page the users will be redirected to.
    * **[!UICONTROL Error text]**: Type the error text that will be displayed. You can preview the error text when defining the [form styles](#define-lp-styles).

    * **[!UICONTROL Link to a subpage]**: Configure a [subpage](create-lp.md#configure-subpages) and select it from the drop-down list that displays.

    ![Error action dropdown open and highlighted, listing Redirect URL, Error text and Link to a sub page, with Redirect URL already set as the confirmation action.](assets/lp_designer-form-error.png)

1. If you want to make additional updates upon submitting the form, select **[!UICONTROL Opt in]** or **[!UICONTROL Opt out]**, and define if you want to update a subscription list, the channel or just the email address used.

    ![Additionally update section highlighted with None, Opt in and Opt out, Opt in selected, and a Subscription list dropdown with a Select subscription list button.](assets/lp_designer-form-additionnal-update.png)

    >[!NOTE]
    >
    >Each subscription list can be used only once in the form. If a checkbox already updates a subscription list, select a different list for the additional update, or the page returns a duplicate subscription list error. [Learn more about landing page errors](landing-page-errors.md)

1. Save your content and click the arrow next to the page name to go back to the [landing page properties](create-lp.md#configure-primary-page).

    ![Primary page back arrow and Save button highlighted in the top bar of the designer, above the Call to action settings of the form.](assets/lp_designer-form-save.png)

## Define landing page form styles {#lp-form-styles}

1. To modify the styles of your form component content, switch at any time to the **[!UICONTROL Style]** tab.

    ![Styles tab of the Form component highlighted with an arrow, next to the Content tab, with the form fields and checkboxes shown in the preview.](assets/lp_designer-form-style.png)

1. The **[!UICONTROL Fields]** section is expanded by default and enables you to edit the appearance of the text field, such as the label and placeholder font, the position of the label, the field background color, or the field border.

    ![Styles tab with the Fields section expanded and highlighted, showing text, label position, background and border settings for the form fields.](assets/lp_designer-form-style-fields.png)

1. Expand the **[!UICONTROL Checkboxes]** section to define the appearance of the checkboxes and corresponding text. For example, you can adjust the font family or size, or the checkbox border color.

    ![Styles tab with the Checkboxes section expanded and highlighted, showing font family, size, color, background and border settings with a color picker open.](assets/lp_designer-form-style-checkboxes.png)

1. Expand the **[!UICONTROL Buttons]** section to modify the appearance of the button in the component form. For example, you can change the font, add a border, edit the label color on hover, or adjust the alignment of the button.

    ![Styles tab with the Buttons section expanded and highlighted, showing label font, size, weight, alignment and color settings and the button background color.](assets/lp_designer-form-style-buttons.png)

    You can preview some of your settings such as button label color on hover using either simulation method. [Learn more about testing landing pages](create-lp.md#test-landing-page)

    <!--![Preview of the landing page form with the pointer over the Register button, which changes to a light blue background with a yellow label on hover.](assets/lp_designer-form-style-buttons-preview.png)-->

1. Expand the **[!UICONTROL Form layout]** section to edit the layout settings such as the background color, padding, or margin.

    ![Styles tab with the Form layout section expanded and highlighted, showing background, border, size and padding settings.](assets/lp_designer-form-style-layout.png)

1. Expand the **[!UICONTROL Form error]** section to adjust the display of the error message that displays in case a problem occurs. Check the corresponding option to preview the error text on the form.

    ![Form error section with the Preview error text in form option highlighted, and the error message with a warning icon displayed in place of the form.](assets/lp_designer-form-error-preview.png)

## Embed a form (data capture) {#embed-form}

For landing pages created with the [Data Capture](get-started-lp.md#data-capture-lp) type, you can embed a [published form](lp-forms.md) that you created. Submissions are sent to the streaming connection and dataset configured in the form preset.

In the landing page content designer, follow the steps below.

1. Drag and drop a **[!UICONTROL Structure]** component into your content, then drag and drop the **[!UICONTROL Form]** component into that structure.

    >[!NOTE]
    >
    >Only **published** forms can be selected on the landing page.

1. In the **[!UICONTROL Embed form]** section, select the form to display.

    ![Form component settings with the Embed form section highlighted, showing the Select form dropdown with a form selected, the Follow up type and the Edit form button.](assets/lp_embed-form.png)

    >[!NOTE]
    >
    >Use **[!UICONTROL Edit form]** if you need to change the form content or Thank you page behavior; the form opens in a new tab. [Learn more about editing forms](lp-forms.md#edit-form)

1. In the **[!UICONTROL Follow up type]** section, define what happens after submit:

    * **[!UICONTROL Form defined]** — Use the Thank you page action configured in the embedded form. [Learn more](lp-forms.md#thank-you-page)
    * **Published landing page** — Redirect to another published [landing page](create-lp.md).
    * **External URL** — Redirect to a full URL.

1. Save your landing page content when you are done.

For the full workflow (landing page creation, testing, and publishing), see [Leverage the form in a landing page](lp-forms.md#leverage-form-in-lp).

>[!NOTE]
>
>This embedded form experience applies to **[!UICONTROL Data Capture]** landing pages only.

## Use primary page context {#use-primary-page-context}

You can use contextual data coming from another page within the same landing page.

For example, if you link a checkbox <!-- or the submission of the page--> to a [subscription list](subscription-list.md) on the primary landing page, you can use that subscription list on the "thank you" subpage.

Let us say you link two checkboxes on your primary page to two different subscription lists. If a user subscribes to one of these, you want to display a specific message upon submitting the form, depending on which checkbox they selected.

To do so, follow the steps below:

1. On the primary page, link each checkbox of the **[!UICONTROL Form]** component to the relevant subscription list. [Learn more](#use-form-component).

    ![Form component with two checkboxes for a newsletter and Black Friday offers highlighted, and an arrow pointing to the highlighted Subscription list selected in the right palette.](assets/lp_designer-form-luma-newsletter.png)

1. On the subpage, place the pointer of your mouse where you want to insert your text and select **[!UICONTROL Add personalization]** from the contextual toolbar.

    ![Thank you subpage in the designer with the pointer on the Add Personalization button of the contextual toolbar, in an empty text area below an image.](assets/lp_designer-form-subpage-perso.png)

1. In the **[!UICONTROL Edit personalization]** window, select **[!UICONTROL Contextual attributes]** > **[!UICONTROL Landing Pages]** > **[!UICONTROL Primary Page Context]** > **[!UICONTROL Subscription]**.

1. All the subscription lists that you selected on the primary page are listed. Select the relevant items using the + icon.

    ![Edit Personalization window with Contextual attributes highlighted and the Subscription folder open, listing two subscription lists from the primary page context, each with a plus icon.](assets/lp_designer-form-add-subscription.png)

1. Add the relevant conditions using the personalization editor helper functions. [Learn more](../personalization/functions/functions.md)

    ![Edit Personalization window with Helper functions highlighted in the left menu and the editor holding two if conditions that show a thank you message for each subscription list.](assets/lp_designer-form-add-subscription-condition.png)

    >[!CAUTION]
    >
    >If there is a special character such as a hyphen in the expression, you must escape the text including the hyphen.

1. Save your changes.

Now when users select one of the checkboxes,

![Landing page preview with a personalized greeting, three checkboxes and a Register button, with the Black Friday offers checkbox selected.](assets/lp_designer-form-preview-checked-box.png)

the message corresponding to the selected checkbox is displayed upon submitting the form.

![Thank you subpage displayed after submitting the form, with an image and a message confirming the subscription to Black Friday offers.](assets/lp_designer-form-thankyou-preview.png)

<!--![Landing page preview with the Black Friday offers checkbox selected and an arrow pointing to the thank you page that confirms the subscription to Black Friday offers.](assets/lp_designer-form-subscription-preview.png)-->

>[!NOTE]
>
>If a user selects the two checkboxes, both texts will display.

<!--
## Use landing page additional data {#use-additional-data}

When [configuring the primary page](create-lp.md#configure-primary-page), you can create additional data to enable storing information when the landing page is being submitted.

>[!NOTE]
>
>This data may not be visible to users who visit the page.

If you defined one or more keys with their corresponding values when [configuring the primary page](create-lp.md#configure-primary-page), you can leverage these keys in the content of your primary page and subpages using the [personalization editor](../personalization/personalization-build-expressions.md).

///When you reuse the same text on a page, this enables you to dynamically change that text if needed, without going through each occurrence.

For example, if you define the company name as a key, you can quickly update it everywhere (on all the pages of a given landing page) by changing it only once in the [primary page settings](create-lp.md#configure-primary-page).///

To leverage these keys in a landing page, follow the steps below:

1. When configuring the primary page, define a key and its corresponding value in the **[!UICONTROL Additional data]** section. [Learn more](create-lp.md#configure-primary-page)

    ![Primary page settings with the Additional data section highlighted, showing a key named company, its parameter value, and the Add new row button.](assets/lp_create-lp-additional-data.png)

1. When editing your primary page with the designer, place the pointer of your mouse where you want to insert your key and select **[!UICONTROL Add personalization]** from the contextual toolbar.

    ![Primary page in the designer with the cursor placed inside the heading text and the Add Personalization button highlighted in the contextual toolbar.](assets/lp_designer-context-add-perso.png)

1. In the **[!UICONTROL Edit Personalization]** window, select **[!UICONTROL Contextual attributes]** > **[!UICONTROL Landing Pages]** > **[!UICONTROL Additional Context]**.

    ![Edit Personalization window with Contextual attributes highlighted in the left menu and an arrow pointing to the Landing Pages folder in the middle column.](assets/lp_designer-contextual-attributes.png)

1. All the keys that you created when configuring the primary page are listed. Select the key of your choice using the + icon.

    ![Edit Personalization window showing the Additional Context folder with a key named company and its plus icon, and the corresponding expression added in the editor.](assets/lp_designer-context-select-key.png)

1. Save your changes and repeat the steps above as many times as needed.

    ![Primary page in the designer with two personalization items inserted, one in the page heading and one in a text line, both highlighted with red frames.](assets/lp_designer-context-keys-inserted.png)

    You can see that the personalization item corresponding to your key is now displayed everywhere you inserted it.
-->

{{$include /help/_includes/do-not-localize/landing-pages/ai-augmented-lp-content.md}}
