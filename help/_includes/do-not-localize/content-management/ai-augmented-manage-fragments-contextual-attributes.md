---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The page explains how to add contextual attributes to already-published fragments using the code editor, and the guardrails and limitations to keep in mind.

**Intents:**

* Open a draft version of a published fragment in the fragment content editor, from Content Management > Fragments.
* Add a contextual attribute to a published fragment by typing or copy-pasting it in the Code editor or Advanced mode of the personalization editor.
* Save the changes to the draft version and select Publish to make them live.
* Understand the guardrails and limitations of adding contextual attributes to published fragments.

**Glossary:**

* **Published fragment** *(product-specific)*: A fragment whose set of profile or contextual attributes is, by default, locked for all campaigns and journeys once it is published.
* **Draft version** *(product-specific)*: The version of a published fragment that is created when you select the published fragment and select Modify.

**Guardrails:**

* Adding contextual attributes to published fragments involves significant risks.
* Make sure all journeys and campaigns that currently use the fragment can handle the new contextual attributes.
* Only proceed if you fully understand the impacts on journeys and campaigns referencing the fragment.
* Profile attributes cannot be added to published fragments. Only contextual attributes are supported.
* Contextual attributes must be manually entered into the code editor. They cannot be selected from the personalization editor UI.
* When adding personalization attributes to a published fragment, the validation process is less stringent and errors may not be detected. This could cause unintended breakages across journeys and campaigns using that fragment at scale.
* Once published, any errors immediately impact all communications using that fragment.
* Double-check the attribute path for accuracy. Errors may not be detected and could disrupt journey or campaign communications at scale.

**Prerequisites and permissions:**

* Adding contextual attributes to published fragments is only available for select customers. Confirm with your Adobe representative that this capability is enabled for your organization.

**Terminology:**

* Canonical name: Published fragment — variants: live fragment

**FAQ:**

* **Is adding new personalization attributes to a published fragment supported?** By default, it is not supported. For select customers, it is possible to add only contextual attributes to published fragments.
* **Can profile attributes be added to a published fragment?** No. Profile attributes cannot be added to published fragments; only contextual attributes are supported.
* **Can contextual attributes be selected from the personalization editor UI?** No. Contextual attributes must be manually entered into the code editor.
* **Are errors detected when adding personalization attributes to a published fragment?** The validation process is less stringent and errors may not be detected, which could cause unintended breakages across journeys and campaigns using that fragment at scale.
* **How can I avoid unintended breakages across journeys and campaigns?** You can test the contextual attribute paths in a non-production environment.

**Examples:**

* For a `promotionCode` attribute, the contextual attribute is written `{{context.promotionCode}}`.

**Related pages:**

* For personalization attributes: personalization attributes (personalization/personalization-build-expressions.md)
* To manage fragments: Manage fragments (content-management/manage-fragments.md)
* To edit a fragment: Edit a fragment (content-management/manage-fragments.md)
* For API-triggered campaigns: API-triggered campaigns (campaigns/api-triggered-campaigns.md)
* For the personalization syntax: Personalization syntax (personalization/personalization-syntax.md)

**Personas:**

* **marketer:** Can select a published fragment in Content Management > Fragments and select Modify to create a draft version. Can select Edit to open the fragment content editor and switch to Code editor or Advanced mode in the personalization editor. Can manually type or copy-paste a contextual attribute using the `{{context.attribute_name}}` syntax, for example `{{context.promotionCode}}`. Can save the changes and select Publish to make them live. The page states that this capability is only available for select customers and involves significant risks. Where: "Add contextual attributes".

**Onboarding:**

* **Level:** Intermediate, Experienced
* **First minimal step:** Navigate to Content Management > Fragments.

+++

<!-- ai-section-version: 1 | source-hash: 9129348b -->
