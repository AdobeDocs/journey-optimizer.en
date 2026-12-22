---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to create, design, lock, preview, and publish visual and expression fragments so you can reuse content across Adobe Journey Optimizer campaigns and journeys.

**Intents:**

* Create a fragment from the Content Management > Fragments left menu with Create fragment: fill in its name and description (if needed), select or create tags in the Tags field, and select the fragment type (Visual fragment or Expression fragment).
* Select the type of code of an expression fragment: HTML, JSON or Text.
* Assign custom or core data usage labels to a fragment with the Manage access button in the upper section of the screen.
* Apply a theme to a visual fragment to apply a specific styling that fits your brand and design.
* Lock a visual fragment by selecting Prevent inheritance from being broken in the Settings tab of the fragment content edition screen.
* Preview a fragment and publish it to make it available in your journeys and campaigns.

**Glossary:**

* **Visual fragment** *(product-specific)*: A fragment type whose content you edit in the Email Designer, the same way you would do for any email inside a journey or a campaign.
* **Expression fragment** *(product-specific)*: A fragment type whose content you build in the Journey Optimizer personalization editor, with all its personalization and authoring capabilities.
* **Locked visual fragment** *(product-specific)*: A visual fragment that editors cannot modify or detach from the original fragment when it is used in emails. New updates to the original locked fragment are automatically propagated to all emails using it. By default, a visual fragment is unlocked.
* **Draft** *(product-specific)*: The status with which a fragment is added to the fragment list once it is created and saved.
* **Live** *(product-specific)*: A fragment is Live once it is published. A Live fragment becomes available when building any content within the Journey Optimizer Email Designer or personalization editor.

**Guardrails:**

* Visual fragments cannot exceed 100KB (hard limit).
* Expression fragments cannot exceed 200KB (hard limit).
* Currently, visual fragments are available for the Email channel only.
* Contextual attributes are not supported within fragments.
* Fragments are not cross-compatible between the Use Themes and Manual Styling modes. When using a fragment in email content, make sure you are applying a theme that you have defined for this fragment.
* The lock setting of a visual fragment can be updated at any time, but changes to this setting apply to future usages only. Existing emails using this fragment are not modified by a change of this setting.
* Once it has been published, you cannot add new personalized attributes to a live fragment. To add personalization attributes, you must duplicate the fragment.

**Prerequisites and permissions:**

* To publish a fragment, you must have the Publish Fragment user permission.
* Before you publish a fragment, publish the fragments that it references.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Object level access control — Acronym: OLAC — variants: Object Level Access Control
* Canonical name: Adobe Experience Manager — Acronym: AEM

**FAQ:**

* **Where can I create a fragment?** From scratch, from the Fragments left menu. You can also save a portion of existing content as a fragment when designing content.
* **Which editor opens to design the fragment content?** The Email Designer or the personalization editor opens, depending on the type of fragment you are creating.
* **Are links added to a fragment tracked?** When tracking is enabled in a journey or a campaign, if you add links to a fragment and this fragment is used in a message, these links are tracked like all other links included in the message.
* **How are JSON-type expression fragments validated?** JSON-type expression fragments are syntactically validated upon saving, with any errors shown as warning alerts.
* **What happens when I publish a fragment that is used in a live journey or campaign?** A message opens to inform you, and the See more link gives access to the list of journeys and/or campaigns where it is referenced. Selecting Confirm publishes the fragment and updates it in the live journeys/campaigns that are using it.

**Related pages:**

* To save a portion of existing content as a fragment when designing content: [Save content as fragment](/help/using/content-management/save-fragments.md)
* To learn more about the fragment types: [Get started with fragments](/help/using/content-management/fragments.md)
* To use visual fragments, including locked fragments, in emails: [Add visual fragments](/help/using/email/use-visual-fragments.md)
* To use expression fragments: [Leverage expression fragments](/help/using/personalization/use-expression-fragments.md)
* To view synced fragments, references, tags, and manual sync on the AEM Fragments tab: [Manage your Adobe Experience Manager content fragments](/help/using/integrations/aem-fragments-manage.md)
* To work with tags: [Learn how to work with Unified Tags](/help/using/start/search-filter-categorize.md)
* To assign data usage labels to a fragment: [Learn more about Object Level Access Control (OLAC)](/help/using/administration/object-based-access.md)
* To build expression fragment content with the personalization editor: [Add personalization](/help/using/personalization/personalization-build-expressions.md)
* For links and tracking in messages that use a fragment: [Learn more on links and tracking](/help/using/email/message-tracking.md)
* To edit visual fragment content the same way as an email: [Design emails](/help/using/email/get-started-email-design.md)
* To apply a theme to a visual fragment and use themes with fragments: [Apply themes to your email content](/help/using/email/apply-email-themes.md)
* For the permission required to publish a fragment: [Publish Fragment](/help/using/administration/ootb-product-profiles.md)
* To edit a fragment or duplicate it to add personalization attributes: [Manage fragments](/help/using/content-management/manage-fragments.md)
* To create and publish fragments with the Content Management skill: [Coworker for content management](/help/using/content-management/content-management-coworker-skills.md)

**Personas:**

* **marketer:** Can create a fragment from the Content Management > Fragments left menu with Create fragment, and select Visual fragment or Expression fragment. Can lock a visual fragment by selecting Prevent inheritance from being broken in the Settings tab. Can preview a fragment and, with the Publish Fragment user permission, publish it to make it available in journeys and campaigns. Where: "Intents".

**Onboarding:**

* **Level:** Beginner, Intermediate
* **First minimal step:** Access the fragment list through the Content Management > Fragments left menu and select Create fragment.
* **Success check:** The fragment is now Live, and becomes available when building any content within the Journey Optimizer Email Designer or personalization editor.
* **Previous:** To publish a fragment, you must have the Publish Fragment user permission: [Publish Fragment](/help/using/administration/ootb-product-profiles.md)

+++

<!-- ai-section-version: 1 | source-hash: 88412cd6 -->
