---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Object level access control (OLAC) lets you limit the access to Journey Optimizer objects based on access labels, to protect sensitive digital assets from unauthorized users and ensure further protection of personal data.

**Intents:**

* Create labels in the Permissions product.
* Create labels directly in Journey Optimizer from the Manage access window of an object, such as a newly created Campaign.
* Assign custom or core data usage labels to a Journey Optimizer object from its Manage access window, and select Save to apply the label restriction.
* Modify a label created in Journey Optimizer in the Permissions product.
* Limit the access to an object so that only users with the specific Label included in their Roles can access it.

**Glossary:**

* **Object level access control (OLAC)** *(product-specific)*: The capability that allows you to define authorizations to manage data access for a selection of objects: Journey, Campaign, Template, Fragment, Landing page, Offer, Static offer collection, Offer decision, Channel configuration and IP warmup plan.
* **Labels**: Labels allow you to categorize datasets and fields according to usage policies that apply to that data. Labels can be applied at any time. Use labels to provide access to users, and enforce data governance and consent policies. These governance labels can affect downstream consumption.
* **Manage access** *(product-specific)*: The button of a Journey Optimizer object that opens the Manage access window, where you create labels (Create label) and select the custom or core data usage labels that manage access to the object.

**Guardrails:**

* When you configure a label in Journey Optimizer, you must specify the Name, the Friendly name and the Description.
* To access a labeled object, users must have the specific Label included in their Roles. For example, a user with the C1 label will only have access to C1-labeled or unlabeled objects.

**Prerequisites and permissions:**

* To create labels, you must belong to a role with the Manage usage labels permission.
* To assign labels, you must belong to a role with a Manage permission, that is Manage journeys, Manage Campaigns, or Manage decisions. Without this permission, the Manage access button is greyed out.
* To assign labels to journeys, your role must also include either the Manage segments or the Manage schemas permission.

**Terminology:**

* Canonical name: Object level access control — Acronym: OLAC

**FAQ:**

* **Which objects can I restrict with object level access control?** Journey, Campaign, Template, Fragment, Landing page, Offer, Static offer collection, Offer decision, Channel configuration and IP warmup plan.
* **Where can I create labels?** In the Permissions product, or directly in Journey Optimizer from the Manage access window of an object, with Create label.
* **What happens if my role does not have a Manage permission such as Manage journeys, Manage Campaigns, or Manage decisions?** The Manage access button is greyed out.
* **Which permission do I need in addition to assign labels to journeys?** Your role must include either the Manage segments or the Manage schemas permission.
* **Who can access an object after I assign a label to it?** Users who have the specific Label included in their Roles. For example, a user with the C1 label will only have access to C1-labeled or unlabeled objects.
* **Can I modify a label that I created in Journey Optimizer?** Yes. If needed, you can modify it in the Permissions product.

**Related pages:**

* To learn more about permissions: [Manage users & roles](/help/using/administration/permissions.md)

**Personas:**

* **admin:** Can create labels with a role that has the Manage usage labels permission. Can assign labels with a role that has a Manage permission, that is Manage journeys, Manage Campaigns, or Manage decisions. The page states that without this permission, the Manage access button is greyed out. Where: "Prerequisites".
* **developer:** Can assign custom or core data usage labels to a Journey Optimizer object from its Manage access window to manage access to this object. The page states that to access this object, users must have the specific Label included in their Roles. Where: "Assign labels".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** From a Journey Optimizer object, such as a newly created Campaign, select Manage access.
* **Success check:** Your newly created Label is now available in the list.

+++

<!-- ai-section-version: 1 | source-hash: a6e28b3e -->
