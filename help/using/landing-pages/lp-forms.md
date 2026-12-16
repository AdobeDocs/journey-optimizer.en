---
solution: Journey Optimizer
product: journey optimizer
title: Create and use forms for your landing pages
description: Learn how to create and use forms for your landing pages in Journey Optimizer
feature: Landing Pages
topic: Content Management
role: User
level: Beginner
keywords: landing, landing page, creation, page, form
exl-id: c688ac5e-eb09-445b-a3f0-1627b40cddc8
TQID: https://experienceleague.adobe.com/ecrWN9KOSy0Ha4OgJ9pW7RHp2X3pnGtxsH5tOfXvDgA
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
  - id: fb9a80eb-bebc-492f-a0e9-584595621ebb
    internal-label: Publish
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
topic_v2:
  - id: eddd9b14-83bd-4ff4-9072-54a4a484abb7
    internal-label: Administration
---
# Use forms in your landing pages {#lp-forms}

>[!BEGINSHADEBOX]

**On this page:** Learn how to build forms and embed them in Data Capture landing pages to collect profile attributes from visitors and write the submissions to your Experience Platform datasets.

>[!ENDSHADEBOX]

To capture profile data with your [!DNL Journey Optimizer] landing pages and enrich your [!DNL Experience Platform] datasets, you can leverage forms in your landing pages. For an overview of data capture scenarios and requirements, see [Data capture with landing pages](get-started-lp.md#data-capture-lp).

## Create a form preset {#create-form-preset}

>[!CONTEXTUALHELP]
>id="ajo_lp_form_connection"
>title="Select the endpoint to use"
>abstract="Define the streaming endpoint where data is sent upon submitting the form."
>additional-url="https://experienceleague.adobe.com/en/docs/experience-platform/sources/ui-tutorials/create/streaming/http" text="Create an HTTP API streaming connection"

>[!CONTEXTUALHELP]
>id="ajo_lp_form_dataset"
>title="Select a dataset"
>abstract="Define a dataset where the form responses will be stored and reflected. You can type to search a specific dataset or select it from the list."

<!--
>[!NOTE]
>
>To access and edit form presets, you must have the **[!UICONTROL View form presets]**, **[!UICONTROL Manage form presets]**, and **[!UICONTROL Publish form presets]** permissions. Learn more about permissions in [this section](../administration/high-low-permissions.md#administration-permissions).
-->

Before being able to create a form, you need to create a dedicated preset where you select the connection endpoint where form submission data is sent, and the dataset where the data captured through the form will be stored.

Once data lands on the streaming endpoint, it is linked with the dataset information. Using the generated source/target connections and source flow, the data is then pushed into the dataset.

When creating a preset:

* You can set up multiple presets using different combinations of datasets and streaming connections.
* The same dataset or streaming connection can be reused across multiple presets.
* Each streaming connection automatically generates resources such as:
    * **Source connection** – where the data originates.
    * **Target connection** – where the data is stored or consumed.
    * **Source flow** – the pipeline that moves data from the source connection into [!DNL Experience Platform], handling mapping, transformation, and validation.

To create a form preset, follow the steps below.

1. To access the **[!UICONTROL Form presets]** inventory, select **[!UICONTROL Administration]** > **[!UICONTROL Channels]** > **[!UICONTROL Form settings]** from the left menu.

1. Click **[!UICONTROL Create form preset]**.

1. Update the name to retrieve it more easily and add a description if needed.

    ![Create form preset screen with the Name, Description, Streaming connection and Select datasets fields, and the Cancel and Save as Draft buttons at the top.](assets/lp_create-form-preset.png){width=80%}

1. Select the **[!UICONTROL Streaming connection]** to use for that form. This is the streaming endpoint where data is sent upon submitting the form.

    Learn more on creating a streaming source connection in the [Experience Platform documentation](https://experienceleague.adobe.com/en/docs/experience-platform/sources/ui-tutorials/create/streaming/http){target="_blank"}.

    >[!IMPORTANT]
    >
    >For an HTTP API streaming connection to display in the dropdown list, it must meet the following requirements when created in Adobe Experience Platform:
    >
    >* **Data type** must be set to **XDM** (not Raw data)
    >* **Authentication** must be **disabled** (non-authenticated connection)
    >
    >If your streaming connection does not appear in the list, verify that both of these conditions are met. <!--Learn how to [create a non-authenticated connection with XDM data type](https://experienceleague.adobe.com/en/docs/experience-platform/sources/ui-tutorials/create/streaming/http#create-a-streaming-connection){target="_blank"}.-->

1. Select a **[!UICONTROL Dataset]** to link with the form. This is where the form responses will be stored and reflected. You can type to search a specific dataset or select it from the list.

    >[!NOTE]
    >
    >Currently only **Profile-enabled** and **Non-Profile-enabled** [!DNL Adobe Experience Platform] datasets are available for selection. One dataset can be selected at a time. System datasets cannot be used for saving form data. [Learn more on datasets](../data/get-started-datasets.md)

    To use forms in [public landing pages](lp-anonymous.md), Adobe recommends selecting a **Non-Profile-enabled** dataset.

    >[!CAUTION]
    >
    >Avoid profile-enabled datasets with public landing pages. They can create a large number of unnecessary lead profiles and corrupt existing ones.

1. Click **[!UICONTROL Publish]**. Your preset is now ready to be used in a form.

## Access and manage forms {#access-forms}

<!--
>[!NOTE]
>
>To access and edit forms, you must have the **[!UICONTROL View forms]**, **[!UICONTROL Manage forms]**, and **[!UICONTROL Publish forms]** permissions. Learn more about permissions in [this section](../administration/high-low-permissions.md#administration-permissions).
-->

To access the form list, select **[!UICONTROL Content Management]** > **[!UICONTROL Forms]** from the left menu.

All the existing forms are displayed. You can filter forms based on their status, creation or modification date.

![Forms list with filters on the left for Status, creation and modification, and a table of forms showing Name, Status, Created and Modified, with the Create form button at the top right.](assets/lp_form-list.png)
    
## Create and design a form {#create-form}

>[!CONTEXTUALHELP]
>id="ajo_lp_form_preset"
>title="Select a preset"
>abstract="Choose a predefined preset that contains the connection to be used and a predefined dataset for your form."
>additional-url="https://experienceleague.adobe.com/en/docs/journey-optimizer/using/content-management/landing-pages/lp-forms#create-form-preset" text="Create a form preset"

To create a form, follow the steps below.

1. From the **[!UICONTROL Forms]** list, click **[!UICONTROL Create form]**.

1. Add a name. You can add a description if needed.

    ![Create form dialog over the Forms list, with the Name filled in, an empty Description, a Preset drop-down showing Select a preset, and the Cancel and Create buttons.](assets/lp_create-form.png)

1. Select a **[!UICONTROL Preset]** that contains the connection to be used and a predefined dataset for your form. [Learn how to create a form preset](#create-form-preset)

    >[!NOTE]
    >
    >If you plan to use the form in a [public landing page](lp-anonymous.md), it is strongly recommended to select a preset linked to a **Non-Profile-enabled** dataset.

1. Click **[!UICONTROL Create]**. The form designer opens, which enables you to add structures and content [components](../email/content-components.md#add-content-components) to build your content. You can use [Text](../email/content-components.md#text) and **[!UICONTROL Field]** components.

1. To capture profile data and attributes, add specific fields to your form. [Learn more](#define-fields)

1. Configure and design these fields. [Learn more](#configure-fields)

1. You can adjust the form's layout, styling and dimensions as needed using the **[!UICONTROL Styles]** pane. [Learn more on styling](../email/get-started-email-style.md)

1. Once you configured all the fields, click **[!UICONTROL Save & close]**.

1. Configure the Thank you page. [Learn how](#thank-you-page)

1. **[!UICONTROL Publish]** the form to make it available for selection in landing pages.

### Define specific fields {#define-fields}

To add specific fields to your form, drag and drop a structure into the canvas, and drag a **[!UICONTROL Field]** component inside.<!--**[!UICONTROL Select field attribute]** or **[!UICONTROL Add custom field]**.-->

![Form designer with the Field component highlighted in the Components list, a Field in the canvas, and the open drop-down in the right pane offering Select field attribute and Add custom field.](assets/lp_create-form-field.png)

Then select one of the following options:

>[!BEGINTABS]

>[!TAB Select field attribute]

Use this option to select an attribute based on the dataset schema linked to your form.
    
>[!NOTE]
>
>The dataset is defined in the preset selected for your form. [Learn more](#create-form-preset)

![Select field attribute screen listing dataset fields with their path, required status, attribute type, schema and dataset, with the Identifier field checked and the Select button available.](assets/lp_select-field-attribute.png){width=100%}

For example, you can set the Email and Person ID. When users fill in these fields, the information entered is saved to the selected dataset.

![Form with Email and Person ID fields and a Submit button, the two fields highlighted, and Person ID marked with a required asterisk.](assets/lp_create-form-field-attributes.png){width=55%}

To map the collected data with a Profile, select a profile identity field. The identity fields are marked as **[!UICONTROL Required]** in the attribute list - you can filter on them.

>[!NOTE]
>
>This does not apply to forms used in [public landing pages](lp-anonymous.md) with a non-profile enabled dataset (recommended): submissions are not mapped to a profile.
    
![Select field attribute list with the Required option selected in the Required fields filter, showing only required fields such as Identifier and Timestamp.](assets/lp_create-form-required-attributes.png){width=65%}

>[!TAB Add custom field]

With this option, you can just define a free field without mapping it to a field in the linked dataset.

![Form designer with a Custom Field in the canvas, and the right pane showing Add custom field selected in the Select field attribute drop-down, with Field details such as Label and Field type below.](assets/lp_create-form-custom-field.png){width=85%}

>[!ENDTABS]

>[!IMPORTANT]
>
>Whether the form is used to capture data from an existing profile or in a public landing page, it must include all required root-level fields of the dataset schema, so that the submitted data can be successfully ingested in Adobe Experience Platform. Do not override the mandatory fields in the form configuration: this leads to ingestion failure.

<!-- TBC (engineering): confirm that no identity field is required for forms linked to a non-profile enabled dataset, and whether the PII/restricted field guardrails from the PRD apply. -->

### Configure and design a field {#configure-fields}

Once you selected a field attribute or added a custom field, you can further adjust its details as well as its behavior upon submitting the form.

1. In the **[!UICONTROL Field details]** section of the **[!UICONTROL Content]** tab on the right, you can specify the following elements as needed:

    * Adjust the **[!UICONTROL Label]** to make it clear for the recipients of your form.
    * Change the **[!UICONTROL Field type]** according to your needs. It can be a checkbox, currency, date, slider, URL, etc.

        >[!NOTE]
        >
        >The other field details may vary according to the selected field type.

    * Add a **[!UICONTROL Placeholder]**.<!--To explain-->
    * Specify **[!UICONTROL Instructions]**.<!--How will they be displayed in the form? To explain-->
    * Enter a **[!UICONTROL Default value]** which will be displayed before the users of your form fill in the field.
    * You can define a custom **[!UICONTROL Validation message]**.
    * Set a **[!UICONTROL Maximum length]**. An error message displays if the recipients of the form exceed the limit when filling in the field.

    ![Form designer with the Person ID field selected and the Field details section highlighted, listing Label, Field type, Placeholder, Instructions, Default value, Validation message and Max length.](assets/lp_create-form-field-details.png){width=85%}

1. In the **[!UICONTROL Field behaviors]** section, you can define the following:

    * Select **[!UICONTROL Required]** to make this field compulsory. If users do not fill in the field, they cannot submit the form.
    * Select **[!UICONTROL Sensitive]** to make the field case-sensitive. <!--To confirm - do you mean retain capitalization when added to the dataset?-->
    * Select **[!UICONTROL Prefilled Enabled]** to populate the field from the profile information if available.<!--Even for a custom field, or a field not mapped to a profile? What happens if no data is available?-->
    * Select **[!UICONTROL Enable input mask]** to replace users' input with generic characters. You can use *9* to mean any number, *a* to mean any letter, or * to mean any number or letter.<!--Not sure how you define that in the form-->

    ![Form designer with the Person ID field selected and the Field behaviors section highlighted, with Required checked and Sensitive, Prefilled Enabled and Enable input mask unchecked.](assets/lp_create-form-field-behaviors.png){width=75%}

### Configure the Thank you page {#thank-you-page}

>[!CONTEXTUALHELP]
>id="ajo_lp_forms_thankyou_page"
>title="Thank you page"
>abstract="Configure what happens when someone fills out or forwards the form."

Back in the form details, from the **[!UICONTROL Thank you page]** section, configure what happens when a user fills out the form.

Set up one of the following actions:

* **[!UICONTROL Stay on page]** - This option keeps the visitor on the same page when the form has been submitted.
* **[!UICONTROL Landing page]** - Select a published [landing page](create-lp.md) to which the user is redirected after submitting the form.
* **[!UICONTROL External URL]** - Enter the full URL you want as the follow-up page. Once the user has submitted the form, they are directed to the URL specified.
* **[!UICONTROL Conditional redirect]** - Set up rules to dynamically show different follow-up actions based on the form responses.

    You can define a rule for each specific audience. For example, you can display a specific landing page for US residents, another page for Canada residents, and so on. Finally, set up a default action for users who do not fall in any rule that you defined.

    >[!NOTE]
    >
    >The conditions defined in a rule are read sequentially.

    ![Thank you page settings with Follow up with set to Conditional redirect, an Add rule button, a rule for a country condition leading to a landing page, and a default rule leading to an external URL.](assets/lp_create-form-thank-you-conditional.png){width=40%}

## Edit a published form {#edit-form}

Once a form is published, you can still edit it. Follow the steps below.

1. Access the [form list](#access-forms) and select a published form.

1. Click the **[!UICONTROL Edit form]** button.

    ![Summary pane of a published form with the Edit form button highlighted in the Body section, below the Name, Description and Preset fields.](assets/lp_edit-form-button.png){width=90%}

1. A new version of the form is created with the draft status. Click **[!UICONTROL Create draft version]**.

1. Update the form as needed and click **[!UICONTROL Save]**. The form has now the **[!UICONTROL Published (with draft)]** status:

    * The current version continues to have the **[!UICONTROL Published]** status, until you publish the updated version.

    * The updated version has the **[!UICONTROL Draft]** status.

1. Back in the form summary, you can navigate between the two versions of the form.

    ![Form summary with the Published with draft status and the Published and Draft tabs highlighted, the Draft version open and the Publish draft and Discard draft options displayed.](assets/lp_published-with-draft-form.png){width=70%}

1. In the **[!UICONTROL Draft]** section, you can either publish or discard the draft, as well as edit the details or content of the form.

    ![Draft version of a form with the Summary pane highlighted, showing Publish draft, Discard draft, the Details tab with Name, Description and Preset, and the Edit form button.](assets/lp_edit-draft-form.png){width=75%}

## Leverage the form in a landing page {#leverage-form-in-lp}

You can now embed this form into a landing page in order to capture data corresponding to the attributes you defined in the form, and save it into the selected dataset. Follow the steps below.

>[!NOTE]
>
>To use a form in a [public landing page](lp-anonymous.md), it is strongly recommended to create the form from a preset linked to a **non-profile enabled** dataset.

1. Create a landing page. [Learn how](create-lp.md#create-landing-page)

1. Select **[!UICONTROL Data Capture]** as the landing page type and click **[!UICONTROL Create]**.

    ![Type step of landing page creation with the options Subscription / Unsubscription and Data Capture, and Data Capture selected.](assets/lp_create-lp-data-capture.png){width=65%}

1. Configure the primary page. [Learn how](create-lp.md#configure-primary-page)

1. Open the [landing page designer](design-lp.md).

1. Drag and drop a **[!UICONTROL Structure component]** into your content. Drag and drop a **[!UICONTROL Form]** component into that structure.

    >[!NOTE]
    >
    >Only published forms can be selected in a landing page.

1. In the **[!UICONTROL Embed form]** section, select the form that you created.

    ![Landing page designer with a Form component in the canvas and the Embed form section highlighted in the right pane, showing a form selected in Select form and Follow up type set to Form defined.](assets/lp_embed-form.png)

    >[!NOTE]
    >
    >You can update the selected form using the **[!UICONTROL Edit form]** button. The form opens in a new tab. The steps to edit the form content are detailed in [this section](#edit-form).

1. In the **[!UICONTROL Follow up type]** section, configure what happens when a user fills out the form:

    * Choose **[!UICONTROL Form defined]** to select the action that was defined in the embedded form. [Learn more](#thank-you-page)

    * You can also select a published [landing page](create-lp.md) to which the user is redirected after submitting the form.

    * Or define an **[!UICONTROL External URL]** as the follow-up page where users are directed when they submit the form.

1. Save and test your landing page. [Learn how](create-lp.md#test-landing-page)

Once your landing page is [published](create-lp.md#publish-landing-page) and used in a journey, when users fill in the form, the information entered is ingested into the selected dataset. Allow up to 15 minutes for the data to be processed and available for use.

>[!NOTE]
>
>If you unpublish a form that is used in a landing page, edit this form and publish it again, the landing page is always using the latest published version of the form.

## Frequently asked questions {#lp-forms-faq}

+++What type of landing page do I need to use a form?

When creating a landing page, select **[!UICONTROL Data Capture]** as the landing page type. This is the only landing page type that supports embedding a form for data collection.

+++

+++Can I use any dataset with a form preset?

Only **Profile-enabled** and **Non-Profile-enabled** [!DNL Adobe Experience Platform] datasets are available for selection. System datasets cannot be used to save form data, and only one dataset can be selected per preset.

+++

+++Can I reuse the same dataset or streaming connection across multiple form presets?

Yes. The same dataset or streaming connection can be reused across multiple presets. You can also set up multiple presets using different combinations of datasets and streaming connections to support different data capture scenarios.

+++

+++Can I use a draft form in a landing page?

No. Only **published** forms can be selected and embedded in a landing page.

+++

+++If I edit and republish a form that is already embedded in a live landing page, which version does the landing page use?

The landing page always uses the **latest published version** of the form. Draft changes do not take effect until the updated form is published.

+++

+++Can I redirect users to different pages based on how they filled out the form?

Yes. You can configure a **[!UICONTROL Conditional redirect]** on the Thank you page and define rules to show different follow-up actions based on form responses—for example, redirecting visitors in one country to one page and visitors in another country to a different page, with a default fallback for everyone else. [Learn more](#thank-you-page)

+++

+++Can form fields be pre-filled with existing profile data?

Yes. When configuring a field, you can enable the **[!UICONTROL Prefilled Enabled]** option so the field is automatically populated from the known profile's information when it is available.

+++

+++Can I make a field mandatory so users cannot skip it?

Yes. In the **[!UICONTROL Field behaviors]** section of a field's configuration, select **[!UICONTROL Required]**. Users cannot submit the form until all required fields are completed.

+++

+++Where does form submission data go after a user submits the form?

When the form is submitted, data is sent to the **streaming connection** defined in the form preset. It is then pushed into the linked **[!DNL Experience Platform] dataset** through an automatically generated source flow that handles mapping, transformation, and validation.

+++

{{$include /help/_includes/do-not-localize/landing-pages/ai-augmented-lp-forms.md}}
