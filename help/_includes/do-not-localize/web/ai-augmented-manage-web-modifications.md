---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to review, delete, and undo the changes applied to a web page from the Modifications pane, and how to add CSS Selector and Page `<head>` modifications directly in Adobe Journey Optimizer.

**Intents:**

* Review each of the changes made to a web page from the Modifications pane, and delete one modification, several modifications at the same time, or all modifications at once.
* Delete only the invalid modifications of a web page.
* Cancel and redo actions with the Undo/Redo button on top right of the screen.
* Add a CSS Selector modification from the Modifications pane, without the need to select a component and edit it from the web designer interface, using the Set Content or Set Attribute action type.
* Add custom code, such as JavaScript or CSS code, with the Page `<head>` modification type.
* Display the details of a modification with Info, from the More actions button next to the modification.

**Glossary:**

* Modifications pane *(product-specific)*: the pane displayed on the left when you select the Modifications icon. It lets you manage the components, adjustments and styles you added to your web page, and add modifications directly.
* Invalid modification: a change that was overridden by other changes. For example, if you modify the color of a text and then you delete that text, the color modification becomes invalid as the text does not exist anymore.
* CSS Element Selector: the field that helps you find and select the HTML elements (or nodes in the DOM tree) you want to apply changes on, in a CSS Selector modification.
* Set Content: the action type of a CSS Selector modification that specifies the content that goes into the element identified by the CSS Element Selector field.
* Set Attribute: the action type of a CSS Selector modification that specifies an attribute to be associated with the current CSS selector, so that this selector can then be identified also by this attribute. You enter a name in the Attribute name field and a value in the Content field. If the attribute already exists, the value is updated; otherwise a new attribute is added with the specified name and value.
* Page `<head>` *(product-specific)*: the modification type used to add custom code, entered in the Content box. The `<head>` element is a container for metadata (data about data) and is placed between the `<html>` tag and the `<body>` tag. Code added with this modification type does not wait for body or page-load events: it is executed at the beginning of the page load.

**Guardrails:**

* You can only add `<script>` and `<style>` elements to the `<head>` section. Adding `<div>` tags and other elements might cause remaining `<head>` elements to pop into the `<body>`.
* Proceed with care when deleting an action as it may impact subsequent actions.
* Selectors for subsequent visual actions depend on the HTML elements added with the Page `<head>` modification type.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Modifications pane — variants: Modifications panel
* Canonical name: Page `<head>` — variants: Page `<Head>`

**FAQ:**

* **How do I delete several modifications at the same time?** Select the Select button on top of the Modifications pane, check the modifications of your choice and select the Delete icon.
* **Can I delete all modifications at once?** Yes. Use the More actions button on top of the Modifications pane to delete all modifications at once.
* **Can I delete only the invalid modifications?** Yes. You can delete only the changes that were overridden by other changes.
* **How do I switch between Undo and Redo?** Select and hold the Undo/Redo button to switch between the Undo and Redo options, then select the button itself to apply the desired action.
* **If I am authoring a single-page application, can I apply a modification to other views?** Yes. If you are authoring a single-page application, you can apply any modification to other views.
* **Can I use personalization in a Page `<head>` modification?** Yes. Selecting the Advanced editing options button opens the Journey Optimizer personalization editor, with all its personalization and authoring capabilities.

**Examples:**

* With the Page `<head>` modification type, you can use JavaScript inline or link to an external JavaScript file. For example, to change an element's color: `<script type="text/javascript">document.getElementById("element_id").style.color = "blue";</script>`.
* With the Page `<head>` modification type, you can configure a style inline or link to an external stylesheet. For example, to define a class for an overlay element: `<style>.overlay { position: absolute; top:0; left: 0; right: 0; bottom: 0; background: red; }</style>`.

**Best practices:**

* Custom code: always wrap the custom code in one element, for example a `<script>` container. If any modifications are needed, make changes inside this container. If you do not need the custom code anymore, leave this container empty, but do not remove it. This ensures other experience modifications are not affected.
* Custom code: do not perform document.write actions in custom code scripts. Scripts are executed asynchronously, which often causes document.write actions to appear in the wrong place on your page. Using document.write in scripts created in custom code is not recommended.
* Custom code: if you create an element and then modify it, do not delete the original element. Each change creates a new element in the Modifications panel. Because the second action modifies Element 1, if you delete Element 1, that action no longer has anything to modify, and the change no longer works.
* Custom code: be careful when using the Page `<head>` modification type for two campaigns impacting the same URL. The JavaScript is injected into the page from both campaigns, and Journey Optimizer automatically determines the order of the delivered content. Make sure the code does not depend on placement. It is up to you to make sure there are no conflicts in the code.

**Related pages:**

* To apply modifications to other views when authoring a single-page application: [single-page application](/help/using/web/web-spa.md)
* To use the personalization and authoring capabilities of the personalization editor in a Page `<head>` modification: [Add personalization](/help/using/personalization/personalization-build-expressions.md)

**Personas:**

* **marketer:** Can review each of the changes made to the web page from the Modifications pane. Can delete one modification, several modifications at the same time, or all modifications at once. Can delete only the invalid modifications, and cancel and redo actions with the Undo/Redo button. Can add CSS Selector and Page `<head>` modifications directly from the Modifications pane. Where: "Work with the Modifications pane".

**Onboarding:**

* **Level:** Beginner, Intermediate
* **First minimal step:** Select the Modifications icon to display the corresponding pane on the left.

+++

<!-- ai-section-version: 1 | source-hash: 0fe1ec14 -->
