---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to create form presets and forms, configure form fields and the Thank you page, edit published forms, and embed forms in Data Capture landing pages to collect profile data into Experience Platform datasets.

**Intents:**

* Create a form preset that selects the streaming connection where form submission data is sent and the dataset where the data captured through the form is stored.
* Access the form list from Content Management > Forms and filter forms based on their status, creation or modification date.
* Create a form and add fields to it, either by selecting a field attribute based on the dataset schema or by adding a custom field.
* Configure the field details and field behaviors of each form field.
* Configure the Thank you page of a form to define what happens when a user fills out the form.
* Edit a published form through a draft version, then embed a published form in a Data Capture landing page.

**Glossary:**

* **Form preset** *(product-specific)*: A dedicated preset where you select the connection endpoint where form submission data is sent and the dataset where the data captured through the form is stored. Form presets are listed in the Form presets inventory, under Administration > Channels > Form settings.
* **Streaming connection**: In a form preset, the streaming endpoint where data is sent upon submitting the form.
* **Source connection**: A resource that each streaming connection automatically generates; it is where the data originates.
* **Target connection**: A resource that each streaming connection automatically generates; it is where the data is stored or consumed.
* **Source flow**: A resource that each streaming connection automatically generates; it is the pipeline that moves data from the source connection into Experience Platform, handling mapping, transformation, and validation.
* **Select field attribute** *(product-specific)*: A choice for a Field component that selects an attribute based on the dataset schema linked to the form. The dataset is defined in the preset selected for the form.
* **Add custom field** *(product-specific)*: A choice for a Field component that defines a free field without mapping it to a field in the linked dataset.
* **Profile identity field**: A field that you select to map the collected data with a Profile. Identity fields are marked as Required in the attribute list, and you can filter on them.
* **Field details** *(product-specific)*: A section of the Content tab of a field where you can specify the Label, the Field type, a Placeholder, Instructions, a Default value (displayed before the users of the form fill in the field), a custom Validation message and a Maximum length (an error message displays if the limit is exceeded). The other field details may vary according to the selected field type.
* **Field behaviors** *(product-specific)*: A section of a field configuration where you can select Required (users who do not fill in the field cannot submit the form), Sensitive (makes the field case-sensitive), Prefilled Enabled (populates the field from the profile information if available) and Enable input mask (replaces users' input with generic characters).
* **Thank you page** *(product-specific)*: A section of the form details where you configure what happens when a user fills out the form, with one of these actions: Stay on page, Landing page (a published landing page to which the user is redirected), External URL (the full URL of the follow-up page) or Conditional redirect.
* **Conditional redirect** *(product-specific)*: A Thank you page action where you set up rules to dynamically show different follow-up actions based on the form responses, plus a default action for users who do not fall in any rule. The conditions defined in a rule are read sequentially.
* **Follow up type** *(product-specific)*: A section of the Form component in a landing page where you configure what happens when a user fills out the form: Form defined (the action defined in the embedded form), a published landing page to which the user is redirected, or an External URL.

**Guardrails:**

* Currently, only Profile-enabled and Non-Profile-enabled Adobe Experience Platform datasets are available for selection in a form preset.
* One dataset can be selected at a time in a form preset.
* System datasets cannot be used for saving form data.
* Whether the form is used to capture data from an existing profile or in a public landing page, the form must include all required root-level fields of the dataset schema, so that the submitted data can be successfully ingested in Adobe Experience Platform.
* Do not override the mandatory fields in the form configuration: this leads to ingestion failure.
* Only published forms can be selected in a landing page.
* Data Capture is the only landing page type that supports embedding a form for data collection.
* Once a landing page that embeds a form is published and used in a journey, allow up to 15 minutes for the submitted form data to be processed and available for use.

**Prerequisites and permissions:**

* Before being able to create a form, you need to create a form preset.

**Applicability:**

* Mapping the collected data with a Profile through a profile identity field does not apply to forms used in public landing pages with a non-profile enabled dataset: submissions are not mapped to a profile.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Experience Platform, Platform
* Canonical name: Experience Data Model — Acronym: XDM
* Canonical name: Non-Profile-enabled dataset — variants: non-profile enabled dataset
* Do not confuse: "Published (with draft)" (the form status once an updated version is saved) ≠ "Published" (the status the current version keeps until you publish the updated version) ≠ "Draft" (the status of the updated version).

**FAQ:**

* **Can I reuse the same dataset or streaming connection across multiple form presets?** Yes. The same dataset or streaming connection can be reused across multiple presets, and you can set up multiple presets using different combinations of datasets and streaming connections.
* **Where does form submission data go after a user submits the form?** The data is sent to the streaming connection defined in the form preset, is linked with the dataset information, and is pushed into the dataset using the generated source connection, target connection and source flow.
* **How do I edit a published form?** Select the published form in the form list, select Edit form, then Create draft version. After you update and save the form, it has the Published (with draft) status, and you can publish or discard the draft from the Draft section.
* **If I edit and republish a form that is already embedded in a landing page, which version does the landing page use?** The landing page always uses the latest published version of the form. Draft changes do not take effect until the updated form is published.
* **Can I redirect users to different pages based on how they filled out the form?** Yes. Configure a Conditional redirect on the Thank you page and define rules to show different follow-up actions based on the form responses, with a default action for users who do not fall in any rule.
* **Can form fields be pre-filled with existing profile data?** Yes. Select Prefilled Enabled in the Field behaviors section to populate the field from the profile information if available.

**Troubleshooting:**

* **Streaming connection does not appear in the list:** For an HTTP API streaming connection to display in the Streaming connection dropdown list, it must meet these requirements when created in Adobe Experience Platform: Data type must be set to XDM (not Raw data), and Authentication must be disabled (non-authenticated connection). Verify that both of these conditions are met.

**Examples:**

* With Select field attribute, you can set the Email and Person ID fields. When users fill in these fields, the information entered is saved to the selected dataset.
* The Field type of a form field can be, for example, a checkbox, currency, date, slider or URL.
* With Enable input mask, you can use 9 to mean any number, a to mean any letter, or * to mean any number or letter.
* With a Conditional redirect, you can define a rule for each specific audience, for example a specific landing page for US residents and another page for Canada residents.

**Best practices:**

* Recommendation: to use forms in public landing pages, Adobe recommends selecting a Non-Profile-enabled dataset in the form preset, and it is strongly recommended to create the form from a preset linked to a Non-Profile-enabled dataset.
* Avoid profile-enabled datasets with public landing pages: they can create a large number of unnecessary lead profiles and corrupt existing ones.

**Related pages:**

* For an overview of data capture scenarios and requirements: [Data capture with landing pages](/help/using/landing-pages/get-started-lp.md)
* To learn more about datasets: [Get Started with datasets](/help/using/data/get-started-datasets.md)
* To use forms in public landing pages: [public landing pages](/help/using/landing-pages/lp-anonymous.md)
* To add structures and content components in the form designer: [components](/help/using/email/content-components.md)
* To adjust the form's layout, styling and dimensions in the Styles pane: [Get started with email style](/help/using/email/get-started-email-style.md)
* To create, configure, test and publish the landing page that embeds the form, or to select a published landing page as a follow-up page: [Create and publish landing pages](/help/using/landing-pages/create-lp.md)
* To open the landing page designer and add the Form component: [landing page designer](/help/using/landing-pages/design-lp.md)

**Personas:**

* **marketer:** Can create a form from the Forms list, select a Preset and add Text and Field components in the form designer. Can configure the Thank you page with Stay on page, Landing page, External URL or Conditional redirect. Can embed a published form in a Data Capture landing page with a Form component and select a Follow up type. The page states that only published forms can be selected in a landing page. Where: "Create and design a form".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Select Administration > Channels > Form settings from the left menu, then select Create form preset.
* **Success check:** Once the landing page is published and used in a journey, the information entered in the form is ingested into the selected dataset.

+++

<!-- ai-section-version: 1 | source-hash: 2a2f4668 -->
