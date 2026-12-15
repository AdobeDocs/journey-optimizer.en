---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page introduces personalization in Adobe Journey Optimizer: how the personalization editor and the Handlebars-based syntax work, which profile data you can use, the personalization playground, Generate Content and inline editing of profile attributes.

**Intents:**

* Understand how Journey Optimizer replaces a personalization expression with data from the Experience Platform dataset when processing a message.
* Personalize messages across multiple fields, including email subject lines, message bodies, push notifications, or URLs.
* Personalize content with profile data from the XDM Individual Profile schema, with computed attributes, or with data from Adobe Experience Platform datasets enabled for lookup personalization.
* Learn and experiment with personalization code in the personalization playground, using sample data.
* Generate new expressions from natural language, explain what existing code does, and fix issues in a selection with Generate Content.
* Insert profile attribute expressions directly while editing content in the Email Designer or the Push channel editor, without opening the full personalization editor.

**Glossary:**

* **Personalization editor** *(product-specific)*: The tool you use to select, arrange, customize and validate data to create a customized personalization for your content, with tools such as helper functions or predefined expressions.
* **Inline personalization syntax** *(product-specific)*: The Journey Optimizer syntax based on Handlebars, which lets you create expressions with contents enclosed by double curly braces `{{}}`.
* **XDM Individual Profile schema**: The schema defined in Adobe Experience Platform that manages the profile data personalization is based on.
* **Computed attributes**: Attributes that summarize individual behavioral events into computed profile attributes available on Adobe Experience Platform.
* **Personalization playground** *(product-specific)*: An interactive tool that provides a simulated environment to write and test personalization code using sample data, without requiring live datasets. You can use predefined code samples, edit dummy profile payloads, and preview the output of your personalization code in real-time.
* **Generate Content** *(product-specific)*: A capability available in the Personalization Editor or from the Email Designer toolbar (Add expression) that helps you generate new expressions from natural language, explain what existing code does, and fix issues in a selection.
* **Inline autocomplete dropdown**: The dropdown that opens at the cursor position when you type `{{` in a text field of the Email Designer or the Push channel editor, and that lists the available profile attributes.

**Guardrails:**

* The XDM Individual Profile schema is the only schema you can use to personalize content in Journey Optimizer.
* Using data from Adobe Experience Platform datasets in the personalization editor is currently available in beta.

**Prerequisites and permissions:**

* Datasets needed for lookup personalization must first be enabled through an API call before you can use their data to personalize your content.

**Terminology:**

* Canonical name: Experience Data Model — Acronym: XDM — variants: Adobe Experience Platform Data Model
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Experience Platform
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Personalization editor — variants: Personalization Editor
* Canonical name: Generate Content — variants: Generate content

**FAQ:**

* **Which schema can I use to personalize content in Journey Optimizer?** The XDM Individual Profile schema is the only schema you can use to personalize content in Journey Optimizer.
* **What happens to a personalization expression when the message is processed?** Journey Optimizer replaces the expression with the data contained in the Experience Platform dataset. For example, `Hello {{profile.person.name.firstName}} {{profile.person.name.lastName}}` dynamically becomes `Hello John Doe`.
* **Can I test personalization code without live datasets?** Yes. The personalization playground lets you write and test personalization code using sample data, without requiring live datasets.
* **How do I insert a profile attribute without opening the full personalization editor?** In the Email Designer or the Push channel editor, type `{{` in any text field, start typing to filter available profile attributes, and select the attribute you need. It is inserted as a personalization token at the cursor position.
* **What must be done before I can use Adobe Experience Platform data in the personalization editor?** Datasets needed for lookup personalization must first be enabled through an API call. This feature is currently available in beta.

**Examples:**

* Inline personalization syntax: `Hello {{profile.person.name.firstName}} {{profile.person.name.lastName}}` dynamically becomes `Hello John Doe`.

**Related pages:**

* To work with computed attributes: [Learn how to work with computed attributes](/help/using/audience/computed-attributes.md)
* To use Adobe Experience Platform data for lookup personalization: [Use Adobe Experience Platform data for personalization](/help/using/personalization/aep-data-perso.md)
* To work with Generate content for personalization expressions: [Learn how to work with Generate content for personalization expressions](/help/using/content-management/generative-personalization-expressions.md)
* To start adding personalization: [Add personalization](/help/using/personalization/personalization-build-expressions.md)
* For the personalization syntax: [Personalization syntax](/help/using/personalization/personalization-syntax.md)
* For the list of helper functions: [Helper functions list](/help/using/personalization/functions/functions.md)
* For personalization recipes: [Personalization recipes](/help/using/personalization/personalization-recipes.md)
* For personalization use cases: [Personalization use cases](/help/using/personalization/personalization-use-case.md)

**Personas:**

* **developer:** Can write expressions with the inline personalization syntax based on Handlebars, with contents enclosed by double curly braces `{{}}`. Can personalize content with profile data managed by the XDM Individual Profile schema, for example `{{profile.person.name.firstName}}`. Can leverage computed attributes to personalize content. Can use data from Adobe Experience Platform datasets once the datasets needed for lookup personalization are enabled through an API call. The page states that the XDM Individual Profile schema is the only schema you can use to personalize content in Journey Optimizer. The page states that this lookup personalization feature is currently available in beta. Where: "Data used for personalization".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Type `{{` in any text field of the Email Designer or the Push channel editor.
* **Success check:** An inline autocomplete dropdown opens at the cursor position, and the attribute you select is inserted as a personalization token at the cursor position.
* **Next:** After this overview, to dive deeper and start working with the feature: [Add personalization](/help/using/personalization/personalization-build-expressions.md); After this overview, to dive deeper into the personalization syntax: [Personalization syntax](/help/using/personalization/personalization-syntax.md)

+++

<!-- ai-section-version: 1 | source-hash: 67e4f400 -->
