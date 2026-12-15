---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how a development team adds predefined editable form fields to JSON or HTML code-based experience content templates, and how non-technical marketers edit these fields in a code-based experience journey or campaign without opening the personalization editor.

**Intents:**

* Create a content template with the Code-based experience channel, select the HTML or JSON authoring mode, and declare editable form fields with the inline attribute from the Helper functions menu of the personalization editor.
* Give each editable form field a unique ID, a default value between the inline tags, and a label with the `name="..."` parameter, and display the field value in the code with the `{{{name}}}` syntax.
* Check how the editable form fields will display in the code-based experiences applying the template with Preview form fields.
* Use a decision policy in a code-based experience content template so that editable form fields leverage offers, with the inline syntax placed between the `{{#each}}` and `{{/each}}` tags.
* From the journey activity or the campaign edition screen, select a content template containing editable form fields and edit the field values from the Editable form fields section of the right pane.
* Edit the full code-based experience content, including the editable form fields, with Edit code.

**Glossary:**

* **Editable form field** *(product-specific)*: A predefined field that a development team declares in a JSON or HTML content template, so that non-technical marketers can edit it directly in the interface when creating a code-based experience, without opening the personalization editor or touching other code elements in their journey or campaign. It is declared as a variable with a unique ID and a default value that users can override after applying the content template to their code-based experience.
* **Default value** *(product-specific)*: The value placed between the inline tags (`{{#inline "editableFieldID"}}default_value{{/inline}}`). When the template is added to the content, this default value is used if it is not customized.
* **Label** *(product-specific)*: The text defined with the `name` parameter (for example `{{#inline "editableFieldID" name="title"}}default_value{{/inline}}`). This label displays in the code editor when editing the template's fields.
* **Authoring mode** *(product-specific)*: The format of the content template code, HTML or JSON.

**Guardrails:**

* Changing the authoring mode of a content template results in losing all of the current code. The code-based experiences based on the template need to use the same authoring mode.
* The field ID must be unique and cannot contain spaces. This ID should be used everywhere in the content where the variable's value is displayed.
* When referencing the inline fields in a JSON payload, string-type fields must be enclosed in double quotes, and integers or booleans must not be enclosed in double quotes.
* When rendering string values from decision items in a JSON array, enclose the Handlebars expressions in double quotes and keep the quotes around expressions inside the `{{#each}}` block; otherwise, the code-based experience may not render the offer array correctly.
* Inline fields for which you want to use decisioning items need to be placed inside the decision policy block, between the `{{#each}}` and `{{/each}}` tags.
* The templates available to choose from the journey activity or the campaign edition screen are scoped to either HTML or JSON based on the channel configuration selected beforehand. Only compatible templates are displayed.
* Whether editing a value directly inside an editable field or with the personalization icon, you can only edit one field at a time, and you cannot edit the rest of the code-based experience content.

**Terminology:**

* Canonical name: Editable form field — variants: editable field, form field, inline field
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer

**FAQ:**

* **Who usually performs each step?** Adding editable fields to the content template is usually performed by a developer persona. Editing the form fields in a code-based experience is usually performed by a marketer persona.
* **How do I add the editable form field syntax to my template?** In the personalization editor, navigate to the Helper functions menu in the left navigation pane and add the inline attribute. The syntax to declare and call the variable is automatically added in your content; replace `"name"` with a unique ID.
* **How do I add several editable fields?** Proceed similarly for each field, wrapping each of them with the `{{#inline}}` and `{{/inline}}` tags.
* **How do I add a decision policy to a code-based experience content template?** Select Add decision policy either using the Show Decisioning icon from the right rail of the edition screen, or in the expression editor from the Decision policy section on the left menu, then select Insert policy. The code corresponding to the decision policy is added.
* **What can I edit when the content template contains a decision policy?** The decision policy comes with all the attributes available in the offers catalog schema. You can edit the decision item inline or using the expression editor, and you can change or edit the decision policy from the Decisioning section in the right rail, without opening the code editor.
* **How do I edit the rest of the code?** Select Edit code and update your full code-based experience content, including the editable form fields.

**Examples:**

* Content template with a color variable: to let users customize a color used in different locations, such as frames or buttons' background colors, declare a variable with a unique ID, for example "color", and call it at the desired locations. Users applying the template can customize the color used wherever the variable is referenced.
* JSON template field: `{{#inline "number_of_items" name="Number of items"}}23{{/inline}}` is referenced as `"number_of_items": {{{number_of_items}}}` without double quotes, while `{{#inline "title" name="Title"}}Best gear for winter is here for you!{{/inline}}` is referenced as `"title": "{{{title}}}"`.
* HTML template with decisioning: inside the `{{#each decisionPolicy.<ID>.items as |item|}}` block, `{{#inline "title" name="Title"}}Title is: {{item._mobiledx.Title1}}{{/inline}}` declares a field whose value is displayed with `{{{title}}}`.

**Related pages:**

* To create a code-based experience content template where you define form fields: [content template](/help/using/content-management/content-templates.md)
* To create a content template: [Learn how to create templates](/help/using/content-management/create-content-templates.md)
* To edit the code content and to edit each field with the code editor: [personalization editor](/help/using/personalization/personalization-build-expressions.md)
* To edit the rest of the code, including the IDs of the editable fields: [Create code-based experiences](/help/using/code-based/create-code-based.md)
* To create a decision policy: [Get started with decision policies](/help/using/experience-decisioning/create-decision.md)
* To select a content template from the journey activity or the campaign edition screen: [Learn how to use content templates](/help/using/content-management/use-content-templates.md)
* For the attributes that come with a decision policy added to the content template: [offers catalog schema](/help/using/experience-decisioning/catalogs.md)

**Personas:**

* **marketer:** Can select the content template containing editable form fields from the journey activity or the campaign edition screen. Can edit each value directly inside the editable fields from the Editable form fields section, without opening the code editor. Can select the personalization icon to edit each field using the code editor. When editing a value inside the field or using the personalization icon, only one field can be edited at a time, and the rest of the code-based experience content cannot be edited. Can select Edit code to update the full code-based experience content, including the editable form fields. Where: "Edit form fields in a code-based experience".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** From the journey activity or the campaign edition screen, select the content template containing editable form fields.
* **Success check:** The fields that were predefined in the selected content template are available on the right pane.
* **Previous:** To make some JSON or HTML code editable, start by creating a code-based experience content template where specific form fields are defined: [content template](/help/using/content-management/content-templates.md)

+++

<!-- ai-section-version: 1 | source-hash: b5effd84 -->
