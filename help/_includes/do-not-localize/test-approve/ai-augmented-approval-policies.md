---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to create approval policies, set the conditions that determine whether a journey or campaign requires approval and who validates the approval request, and then activate and manage those policies.

**Intents:**

* Create an approval policy from the Administration menu in Journey Optimizer, under Permissions then Policies, with a Name and Description.
* Enable Block self-approval on an approval policy.
* Under the If menu, add conditions with a Category, Matching Rule, and Options to define which object or user will trigger an approval request.
* Under the Then, send approval request to menu, select a User Group or an individual User that can accept the approval request.
* Connect several conditions of an approval policy with And or Or.
* Activate an approval policy, and Edit, Deactivate, or Duplicate it from the advanced options of the Policy menu.

**Glossary:**

* **Approval policy** *(product-specific)*: A policy that lets administrators establish a validation process for journeys and campaigns, by outlining specific conditions that determine whether a journey or campaign requires approval.
* **Block self-approval** *(product-specific)*: A setting of an approval policy that, when enabled, prevents Journey/Campaign creators from approving their own objects.
* **If** *(product-specific)*: The menu of an approval policy where conditions define which object or user will trigger an approval request.
* **Then, send approval request to** *(product-specific)*: The menu of an approval policy where conditions define which user can accept the approval request. The selected user or user group is responsible for validating the approval request.
* **Campaign type** *(product-specific)*: A category of the If conditions, with the options Scheduled (Marketing), API-triggered (Marketing), and API-triggered (Transactional).
* **Action** *(product-specific)*: A category of the If conditions, with the options In-app, Push notification, Mobile messages, Email, Direct mail, Web, Code-based, and Content card.
* **Requestor username** *(product-specific)*: A category of the If conditions whose option is the name and email address of the designated requestor.
* **Requestor user group** *(product-specific)*: A category of the If conditions whose option is the name of the user group of designated requestors.

**Guardrails:**

* To apply an approval policy, you must activate it.
* Once activated, approval policies cannot be edited. To modify conditions, deactivate the policy first.

**Prerequisites and permissions:**

* To create approval policies, you must have system or product administrator privileges in Adobe Experience Platform.

**Applicability:**

* Applies to: Journeys or Campaigns, as selected for each approval policy when it is created.

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Mobile message — variants: Mobile messages, SMS

**FAQ:**

* **What privileges do I need to create approval policies?** You must have system or product administrator privileges in Adobe Experience Platform.
* **Can I edit an approval policy after activating it?** No. Once activated, policies cannot be edited. To modify conditions, deactivate the policy first.
* **How do I prevent creators from approving their own journeys or campaigns?** Enable Block self-approval to prevent Journey/Campaign creators from approving their own objects.
* **How are several conditions of an approval policy connected?** When you add more criteria with Add condition, select either And or Or to specify how the conditions are connected.
* **Who validates the approval request?** The user or user group selected under the Then, send approval request to menu is responsible for validating the approval request.
* **What criteria can approval policies target?** Approval policies can be based on various criteria, including campaign/journey names, tags, channel types, campaign types, and requestors.

**Examples:**

* An approval policy can require all campaigns to be reviewed by a particular user or team, or establish criteria based on who created the campaign.
* An approval policy can require approval for all objects tagged with "high-risk", or for any campaign matching a specific naming pattern.
* If conditions can read, for example, "if Action matches any Direct Mail" or "If Requestor Username matches John Doe."

**Related pages:**

* To set different rules by campaign type: [Action vs. API-triggered campaigns](/help/using/campaigns/get-started-with-campaigns.md#campaign-types)

**Personas:**

* **marketer:** Can create an approval policy for Journeys or Campaigns from the Administration menu, under Permissions then Policies, with a Name and Description. Can enable Block self-approval to prevent Journey/Campaign creators from approving their own objects. Can add conditions under the If menu with a Category, Matching Rule, and Options to define which object or user will trigger an approval request. Can select, under the Then, send approval request to menu, the User Group or individual User responsible for validating the approval request. Can activate the policy, then Edit, Deactivate, or Duplicate it from the advanced options of the Policy menu. The page states that once activated, policies cannot be edited. Where: "Create approval policies".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** From the Administration menu in Journey Optimizer, access Permissions then Policies.

+++

<!-- ai-section-version: 1 | source-hash: da650d57 -->
