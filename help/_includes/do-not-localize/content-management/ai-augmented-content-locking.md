---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Journey Optimizer allows you to lock content in email templates, either by locking the entire template or specific structures and components, to prevent unintentional edits or deletions when the templates are reused.

**Intents:**

* Enable content locking for a new or existing email template in the Email Designer by toggling on the Governance option in the Body pane.
* Select the Content locking mode or the Read only mode from the Mode drop-down list.
* In the Content locking mode, toggle on the Enable content addition option and choose Allow structure & content addition or Allow content addition only.
* Lock a structure, and set individual components within a locked structure as editable.
* Lock the styles of a component or both its content and styles, and enable the Allow delete option.
* Identify locked and editable structures and components with the Navigation tree, and, when using a template with locked content, toggle on the Highlight editable areas option to identify all editable areas.

**Glossary:**

* Content locking (mode) *(product-specific)*: Locking mode that locks specific sections of content within the template. By default, all structures and components become editable, and you can then selectively lock individual elements.
* Read only (mode) *(product-specific)*: Locking mode that locks the entire content of the template, preventing any modifications.
* Allow structure & content addition *(product-specific)*: With the Enable content addition option toggled on in the Content locking mode, users can add structures between existing ones and add content components or fragments within editable structures.
* Allow content addition only *(product-specific)*: With the Enable content addition option toggled on in the Content locking mode, users can add content components or fragments within editable structures but cannot add or duplicate structures.
* Locked structure: A structure set to Locked in the Lock type drop-down list. All content within the structure is also locked by default, no content components or fragments can be duplicated or added inside it, and individual content components within it can be set as editable.
* Editable structure: A structure that is not locked. Individual content components can be locked inside it.
* Locked (component lock type) *(product-specific)*: Fully locks both the content and styles of the component.
* Editable content only *(product-specific)*: Lock type that locks the component's styles but allows content editing.
* Editable *(product-specific)*: Lock type that allows users to edit a component, even within a locked structure.
* Navigation tree *(product-specific)*: Located in the left-hand side menu, it provides a visual overview of all template elements, highlighting locked items with a lock icon and editable items with a pencil icon.
* Highlight editable areas *(product-specific)*: Option to toggle on, when using a template with locked content, to quickly identify all editable areas within the template.

**Guardrails:**

* Content locking is an editor-level feature for authors and does not guarantee the content will remain unedited when imported or created through API.

**Prerequisites and permissions:**

* Users with permissions to create content templates can enable content locking.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Read only — variants: read-only

**FAQ:**

* **Does content locking guarantee that the template content remains unedited?** No. Content locking is an editor-level feature for authors and does not guarantee the content will remain unedited when imported or created through API.
* **Who can enable content locking?** Users with permissions to create content templates can enable content locking.
* **How do you make a component editable within a locked structure?** Select the component, toggle on the Use specific locking option, and choose Editable in the Lock type drop-down list. To allow content editing while locking styles, select Editable content only.
* **Can you change the Governance settings after enabling them?** Yes. You can adjust the Governance settings at any time when designing your template by selecting the template body, using the Body link in the navigation rail located at the top of the right-hand side pane.
* **How do you identify locked structures and components in a template?** Use the Navigation tree in the left-hand side menu, which highlights locked items with a lock icon and editable items with a pencil icon.

**Examples:**

* In the Navigation tree example of the page, governance is enabled for the template body: Structure 2 is locked with Component 1 editable, while Structure 3 is entirely locked.
* In the Highlight editable areas example of the page, all areas of the template are editable except for the top image, which has been locked, meaning that you cannot edit or remove it.
* The page shows email editions for these content locking configurations: a read-only content template; full content that is editable but where users cannot add any structure or component; a locked structure that cannot be deleted; a component with locked styles that cannot be deleted, where users can only modify the content; an editable component within a locked structure.

**Personas:**

* **marketer:** Can enable content locking for a new or existing email template by toggling on the Governance option in the Body pane of the Email Designer. Can select the Content locking mode or the Read only mode from the Mode drop-down list. Can toggle on the Enable content addition option in the Content locking mode and choose Allow structure & content addition or Allow content addition only. Can lock a structure by choosing Locked in the Lock type drop-down list. Can make a component editable within a locked structure by toggling on the Use specific locking option and choosing Editable in the Lock type drop-down list. Can lock a component by enabling the Use specific locking option and selecting Editable content only or Locked from the Lock type drop-down list. Can enable the Allow delete option so that users can delete locked structures or locked components. Can identify locked items by a lock icon and editable items by a pencil icon in the Navigation tree. Can toggle on the Highlight editable areas option, when using a template with locked content, to quickly identify all editable areas. The page states that content locking is an editor-level feature for authors and does not guarantee the content will remain unedited when imported or created through API. Where: "Lock an email template".

**Onboarding:**

* **Level:** Beginner, Intermediate
* **First minimal step:** Open or create an email template and access the content editing screen in the Email Designer.
* **Success check:** When using a template with locked content, a message displays in the right pane.

+++

<!-- ai-section-version: 1 | source-hash: 2969dac1 -->
