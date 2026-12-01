---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** In Adobe Journey Optimizer, you can save all or part of your content as a fragment for future reuse, either as a visual fragment from the Email Designer or as an expression fragment from the personalization editor.

**Intents:**

* Save content from the Email Designer as a visual fragment, selecting the elements to include, including personalization fields and dynamic content.
* Save an expression built in the personalization editor as an expression fragment, with a name and a description that help users find it.
* When saving a visual fragment, assign custom or core data usage labels to the fragment with the Manage access button.
* When saving a visual fragment, select or create Adobe Experience Platform tags from the Tags field for improved search.
* Make a saved fragment, which is added to the fragment list with the Draft status, live so that it can be used in journeys and campaigns.

**Glossary:**

* **Visual fragment** *(product-specific)*: Content from the Email Designer saved as a fragment for future reuse.
* **Expression fragment** *(product-specific)*: Content saved as a fragment from the personalization editor.

**Guardrails:**

* Visual fragments cannot exceed 100KB (hard limit).
* In the personalization editor, expressions cannot exceed 200KB (hard limit).
* Contextual attributes are not supported in fragments.
* Content that contains a decision policy cannot be saved as a fragment. Remove the decision policy first.
* When saving content from the Email Designer as a fragment, you can only select sections that are adjacent to each other. You cannot select an empty structure or another fragment.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Object level access control — Acronym: OLAC — variants: Object Level Access Control
* Canonical name: Personalization editor — variants: expression editor

**FAQ:**

* **Can content that contains a decision policy be saved as a fragment?** No. Remove the decision policy first.
* **Are links in a saved fragment tracked?** When tracking is enabled in a journey or a campaign, if links are present in a saved fragment and this fragment is used in a message, these links are tracked like all other links included in the message.
* **Is a change to a visual fragment saved from the Email Designer propagated to the email or template it comes from?** No. Any change to that new fragment is not propagated to the email or template it comes from. Similarly, when the original content is edited within that email or template, the new fragment is not modified.
* **What is the status of a newly saved fragment?** The fragment is added to the fragment list with the Draft status. To be able to use it in your journeys and campaigns, you need to make it live.
* **What can be selected when saving content from the Email Designer as a fragment?** The elements you want to include in the fragment, including personalization fields and dynamic content. You can only select sections that are adjacent to each other, and you cannot select an empty structure or another fragment.

**Related pages:**

* For contextual attributes: Contextual attributes (personalization/personalization-build-expressions.md)
* To build an expression to save as an expression fragment: personalization editor (personalization/personalization-build-expressions.md)
* For links and tracking in messages: Learn more on links and tracking (email/message-tracking.md)
* To open the content to save as a visual fragment: Email Designer (email/get-started-email-design.md)
* To assign custom or core data usage labels to a fragment: Learn more about Object Level Access Control (OLAC) (administration/object-based-access.md)
* For Adobe Experience Platform tags: Search, filter, organize (start/search-filter-categorize.md)
* To make a saved fragment live: Learn how to preview and publish a fragment (content-management/create-fragments.md)

**Personas:**

* **marketer:** Can save all or part of the content as a visual fragment from the Email Designer, selecting elements including personalization fields and dynamic content. Can save an expression built in the personalization editor as an expression fragment, with a name and a description. Can make a saved fragment live to be able to use it in journeys and campaigns. The page states that visual fragments cannot exceed 100KB, and expressions cannot exceed 200KB. Where: "Save content as fragment".

**Onboarding:**

* **Level:** Beginner, Intermediate
* **First minimal step:** In the Email Designer, select the ellipsis on the top right of the screen, then select Save as fragment from the drop-down menu.
* **Success check:** The fragment is added to the fragment list with the Draft status.
* **Next:** To make the saved fragment live so that it can be used in journeys and campaigns: Learn how to preview and publish a fragment (content-management/create-fragments.md)

+++

<!-- ai-section-version: 1 | source-hash: 4125bc9a -->
