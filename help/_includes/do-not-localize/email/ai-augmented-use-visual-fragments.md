---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to insert visual fragments into email content in the Email Designer, customize their editable fields, manage conditional content in fragments, and break or keep their inheritance with the original fragment.

**Intents:**

* Insert a visual fragment into an email or template content by selecting the Fragments icon from the left rail of the Email Designer and dragging the fragment into the content.
* Search, sort, change the display (cards or list view) and refresh the list of visual fragments created on the current sandbox.
* Delete or duplicate a fragment in the content from the right pane or from the contextual menu on top of the fragment.
* From the Settings tab of a fragment, choose the devices the fragment is displayed on, open the fragment in a new tab to edit it, or explore references.
* Override the default value of the editable fields of a customizable fragment inline on the central Email Designer canvas.
* Break the inheritance with the original fragment using the unlock icon of the contextual toolbar, then customize the fragment as any other component.

**Glossary:**

* **Fragment** *(product-specific)*: A reusable component that can be referenced in one or more emails across Journey Optimizer campaigns, journeys or content templates.
* **Break inheritance** *(product-specific)*: The content of the fragment is copied into the current design, the changes are not synchronized anymore, and the fragment becomes a standalone element that is not linked anymore to the original fragment.
* **Locked fragment** *(product-specific)*: A fragment locked by its author. Locked fragments remain synchronized everywhere they appear, preventing local edits that could break brand standards or compliance requirements.
* **Editable fields** *(product-specific)*: Portions of a fragment that have been made editable. You can override their default value after adding the fragment into your content.
* **Implicit variables** *(product-specific)*: Fragments can use input variables and create output variables usable in campaign and journey content.

**Guardrails:**

* You can add up to 60 unique fragments per variant.
* In a multilingual message, you can add up to 120 distinct fragments across all variants.
* Fragments can only be nested up to 1 level.
* You cannot activate a journey or campaign if a fragment with the Draft status is being used in it. At journey or campaign publication, draft fragments show an error and you need to approve them to be able to publish.
* Nesting fragments with conditional content is not supported: you cannot place a fragment containing conditional content inside an unlocked fragment that also contains conditional content. This configuration can cause loss of conditional content variant mappings, compatibility mode warnings in the Email Designer and inconsistent email rendering.
* You can select editable fields from the right-hand pane to locate them, but you can only edit these fields in the central canvas.
* When both the label and URL of a button component are made editable in a fragment, tracking reports show the URL instead of the button label.
* If the fragment was locked by its author, the unlock icon is greyed out and cannot be used to break inheritance.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Visual fragment — variants: fragment

**FAQ:**

* **Can I add a Draft fragment to my email?** Yes. You can add any Draft or Live fragment to your content, but you cannot activate your journey or campaign if a fragment with the Draft status is being used in it.
* **What happens to my email when the original fragment is edited?** When added to an email or a content template, fragments are synchronized by default: the changes are automatically propagated to all draft or live journeys/campaigns and content templates containing that fragment. After you break the inheritance, the changes are not synchronized anymore.
* **Why can I not break the inheritance of a fragment?** The fragment was locked by its author. The fragment author can change the setting later for future usages by resetting its behavior to Allow inheritance to be broken in the fragment settings.
* **Why are rich-text formatting options not available for the editable fields of a fragment?** Fragments created before the rich-text editing capability was introduced have editable fields set to text-only mode by default. To enable full formatting options, go to the fragment editor using the Open fragment button, select Enable to unlock rich-text mode and Save the fragment.
* **Which components offer rich-text formatting for editable fields?** For Text, Button, and Html components, the Email Designer toolbar gives access to rich-text formatting options, such as bold, italic and hyperlinks.
* **How can I see how the editable content and styling render?** Select Simulate content.

**Troubleshooting:**

* **Lost conditional content variant mappings or compatibility mode warnings:** Check your email structure for nested fragments containing conditional content, restructure by moving each fragment with conditional content into its own structure block at the email level, then save and verify that conditional content variants are properly restored.
* **Fragment appears blank when added to an email in the Email Designer:** If a fragment uses dynamic content and its default state is empty, the fragment may appear blank. This is expected behavior: the system uses the default variant as a fallback to ensure consistency. To preview the actual content, simulate your email using a profile that meets the conditions defined in the dynamic content rules of the fragment.

**Best practices:**

* When using multiple fragments with conditional content, add each fragment directly into its own structure block at the email level.
* Before adding fragments to your email, identify which ones contain conditional content and plan your layout accordingly.
* When creating fragments that will include conditional content, consider how they will be used. If a fragment needs to be nested within other fragments, avoid adding conditional content to both the parent and child fragments.

**Related pages:**

* To create and manage fragments: [Learn how to create and manage fragments](/help/using/content-management/fragments.md)
* To open email or template content: [Email Designer](/help/using/email/get-started-email-design.md)
* To edit a fragment opened in a new tab: [Manage fragments](/help/using/content-management/manage-fragments.md)
* For dynamic content: [Learn more about dynamic content](/help/using/personalization/dynamic-content.md)
* To preview the actual content of a fragment that uses dynamic content: [simulate your email](/help/using/content-management/preview-test.md)
* To use implicit variables: [Use expression fragments](/help/using/personalization/use-expression-fragments.md)
* To make a fragment customizable: [Learn how to make a fragment customizable](/help/using/content-management/customizable-fragments.md)
* For tracking: [Learn more about tracking](/help/using/email/message-tracking.md)
* To edit a fragment with broken inheritance as any other content component: [Use Email Designer content components](/help/using/email/content-components.md)
* To lock a fragment: [Create a fragment](/help/using/content-management/create-fragments.md)
* To compare fragments, templates, and themes: [Choose between fragments, templates, and themes](/help/using/email/fragments-templates-themes.md)

**Personas:**

* **marketer:** Can insert a visual fragment into email or template content by selecting the Fragments icon from the left rail and dragging it into the content. Can override the default value of the editable fields of a customizable fragment inline on the central Email Designer canvas. Can break the inheritance with the original fragment using the unlock icon of the contextual toolbar. The page states that a journey or campaign cannot be activated if a fragment with the Draft status is being used in it. Where: "Add visual fragments to your emails".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Open any email or template content using the Email Designer.

+++

<!-- ai-section-version: 2 | source-hash: be7ede04 -->
