---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The page explains how to define specific fields of visual fragments, HTML components and expression fragments as editable, so that users can modify them when they add the fragment to a campaign or journey action without affecting the original fragment.

**Intents:**

* Make fields of image, text and button components in a visual fragment editable, from the Editable fields tab of the component properties pane with the Enable edition option toggled.
* Select Overview to check all the editable fields of a visual fragment and their default values.
* Unlock rich-text mode for the editable fields of a customizable visual fragment created before the rich-text capability was introduced.
* Make portions of an HTML component or an expression fragment editable with the inline helper function of the Helper functions menu and the `{{{name}}}` syntax.
* Define a label that displays in the Email Designer for an editable field of an HTML component or an expression fragment, or declare an editable field containing an Image source that needs to be published or a URL that needs to be tracked.

**Glossary:**

* **Customizable fragments** *(product-specific)*: Fragments in which specific fields are defined as editable when the fragment is added to a campaign or journey action, so that users can modify these fields without affecting the original fragment.
* **Inheritance** *(product-specific)*: When fragments are used in a campaign or journey action, they are locked by default due to inheritance: any changes made to a fragment are automatically propagated to all campaigns and journeys where the fragment is used.
* **Variable** *(product-specific)*: In an HTML component or an expression fragment, an editable field declared with a unique ID and a default value that users can override after adding the fragment to their content.
* **Rich-text mode** *(product-specific)*: The mode in which the editable fields of the Text, Button, and Html components of a customizable visual fragment used in an email accept full formatting options such as bold, italic, line breaks, bulleted lists, and hyperlinks.
* **Text-only mode** *(product-specific)*: The default mode of the editable fields of customizable visual fragments whose editable fields were defined before the rich-text capability was introduced.

**Guardrails:**

* For HTML components, only specific elements can become editable fields: a portion of text, a full URL for a link or image (a portion of a URL does not work), and an entire CSS property (a partial property does not work).
* In HTML components and expression fragments, the field ID of an editable field must be unique and must not have spaces.
* In HTML components and expression fragments, out-of-the-box "Mirror page URL" and "Unsubscribe link" predefined blocks cannot become editable fields.
* When both the label and the URL of a button component are made editable in a fragment, tracking reports show the URL instead of the button label.
* Until the rich-text mode is unlocked, the legacy customizable visual fragments continue to support plain text only, and users cannot enter rich text into the editable fields of these legacy fragments.
* Editable text in the legacy customizable visual fragments can be cut off when the fragment is rendered. Enabling rich-text mode avoids this.
* Enabling rich text may cause styling loss in journeys, campaigns, or templates already using the fragment. To work around this, either correct the styling in the affected contents (email or template), or create a new fragment with rich text enabled, then replace the old fragment with the new one in your contents.

**Terminology:**

* Canonical name: Customizable fragments
* Canonical name: Rich-text mode — variants: rich text

**FAQ:**

* **Are changes made to the original fragment still propagated when its fields are editable?** Yes. Customizable fragments eliminate the need to break fragment inheritance: changes made at the fragment level are still propagated, while customization is possible at the campaign or journey level.
* **Which fragments can be marked as customizable?** Both visual and expression fragments can be marked as customizable.
* **Which value does an editable field of an HTML component or an expression fragment use if users do not customize it?** The default value added between the inline tags is used when the fragment is added to content and the field is not customized.
* **How do users override the default values of variables after adding the fragment to their email content?** For expression fragments, a specific syntax is used to override the variable values. For HTML components, the variable displays in the list of editable fields in the Email Designer.
* **Can rich text be entered in the editable fields of a customizable visual fragment?** Yes, in the Text, Button, and Html components when the fragment is used in an email, except in legacy customizable visual fragments until rich-text mode is unlocked.

**Troubleshooting:**

* **A compatibility warning is displayed in the fragment editor:** The editable fields of the fragment are in text-only mode. To unlock rich-text mode for the editable fields when using the fragment in an email, select the Enable button and save the fragment.
* **A compatibility warning is displayed when selecting the fragment in the Email Designer:** The fragment was added to an email and its editable fields are in text-only mode. To upgrade the fragment to rich-text mode, use the Open fragment button to access the fragment editor, select the Enable button and save the fragment.

**Examples:**

* Customizable fragment: a fragment with a banner, some text, and a button, in which fields such as the image or the button target URL are designated as editable.
* Visual fragment: the "Click here" button URL is made editable; in Overview, the button URL field displays with the default value defined in the component.
* HTML component or expression fragment: a variable with the unique ID "color" is called at the locations where the color applies, such as frames or buttons' background colors, so that users can customize the color wherever the variable is referenced.
* Expression fragment: a fragment presenting new sports collections declares a variable with the ID "sport" and the default value "sports", and uses `{{{sport}}}` in its content, so that users can replace "sports" with the sport of their choice, for example "yoga".
* Syntax of the inline helper function: default value `{{#inline "editableFieldID"}}default_value{{/inline}}`; label `{{#inline "editableFieldID" name="title"}}default_value{{/inline}}`; Image source `{{#inline "editableFieldID" assetType="image"}}default_value{{/inline}}`; tracked URL `{{#inline "editableFieldID" assetType="url"}}default_value{{/inline}}`.

**Related pages:**

* To customize the editable fields of a visual fragment or of an HTML component after adding the fragment to an email: [Learn how to customize editable fields in a visual fragment](/help/using/email/use-visual-fragments.md)
* To customize the editable fields of an expression fragment after adding it to content: [Learn how to customize editable fields in an expression fragment](/help/using/personalization/use-expression-fragments.md)
* For tracking: [Learn more about tracking](/help/using/email/message-tracking.md)

**Personas:**

* **marketer:** Can add editable fields to image, text and button components of a visual fragment from the Editable fields tab, with the Enable edition option toggled. Can select Overview to check all the editable fields and their default values. Can select the Enable button and save the fragment to unlock rich-text mode for legacy editable fields when using the fragment in an email. Can declare a variable with the inline helper function of the Helper functions menu and display its value with the `{{{name}}}` syntax. The page states that enabling rich text may cause styling loss in journeys, campaigns, or templates already using the fragment. Where: "Customizable fragments".

**Onboarding:**

* **Level:** Beginner, Intermediate
* **First minimal step:** Open the fragment content edition screen.
* **Success check:** After adding the fragment into an email, users will be able to customize all the editable fields configured in the fragment.
* **Next:** To customize a visual fragment in an email: [Learn how to customize editable fields in a visual fragment](/help/using/email/use-visual-fragments.md); When adding an expression fragment to content, to change the value of its variables: [Learn how to customize editable fields in an expression fragment](/help/using/personalization/use-expression-fragments.md)

+++

<!-- ai-section-version: 1 | source-hash: 39e5757c -->
