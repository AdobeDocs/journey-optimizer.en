---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Object level access control (OLAC) lets you limit access to Journey Optimizer objects with labels, so that only users whose roles include the label can access them.

**Intents:**

* Limit access to a journey, campaign, offer or other supported object based on access labels.
* Create a label directly in Journey Optimizer from the Manage access window.
* Assign custom or core data usage labels to a Journey Optimizer object.
* Check which permissions are needed to create labels and to assign labels.
* Understand which objects a user can access once labels are assigned.

**Glossary:**

* **Object level access control (OLAC)** *(product-specific)*: the capability that allows you to define authorizations to manage data access for a selection of objects: Journey, Campaign, Template, Fragment, Landing page, Offer, Static offer collection, Offer decision, Channel configuration and IP warmup plan.
* **Label**: allows you to categorize datasets and fields according to usage policies that apply to that data. Labels can be applied at any time and are used to provide access to users and enforce data governance and consent policies.
* **Manage access** *(product-specific)*: the button on a Journey Optimizer object, such as a newly created Campaign, that opens the Manage access window, where you create labels (Create label) and select the labels to apply to the object.
* **Custom or core data usage labels**: the labels you can select in the Manage access window to manage access to an object.
* **Permissions product**: the product where you can create labels, and where you can modify a label created in Journey Optimizer.

**Guardrails:**

* To access a labeled object, users must have the specific label included in their roles. For example, a user with the C1 label will only have access to C1-labeled or unlabeled objects.
* Governance labels can affect downstream consumption.

**Prerequisites and permissions:**

* To create labels: you must belong to a role with the Manage usage labels permission.
* To assign labels: you must belong to a role with a Manage permission, that is Manage journeys, Manage campaigns, or Manage decisions.
* To assign labels to journeys: in addition, your role must include either the Manage segments or the Manage schemas permission.

**Terminology:**

* Canonical name: Object level access control — Acronym: OLAC.
* Canonical name: Label — variants: access labels, governance labels, data usage labels.
* Do not confuse: "Create labels" (define a new label, in the Permissions product or in Journey Optimizer) ≠ "Assign labels" (select labels on an object to manage access to it).

**FAQ:**

* **Where can I create labels?** In the Permissions product, or directly in Journey Optimizer from the Manage access window of an object, with Create label.
* **What must I specify when I create a label in Journey Optimizer?** A Name, a Friendly name and a Description. Then select Create to save the label.
* **Can I modify a label after I create it in Journey Optimizer?** Yes. If needed, you can modify it in the Permissions product.
* **What permission do I need to assign labels to a journey?** A Manage permission, such as Manage journeys, and either the Manage segments or the Manage schemas permission.
* **Which objects can a user with the C1 label access?** Only C1-labeled or unlabeled objects.

**Troubleshooting:**

* **Manage access button is greyed out**: the page states that, without a Manage permission (Manage journeys, Manage campaigns, or Manage decisions), the Manage access button is greyed out. To assign labels, you must belong to a role with one of these permissions.

**Personas:**

* **admin:** Can create labels in the Permissions product or in Journey Optimizer from the Manage access window, with a Name, a Friendly name and a Description. The page states that creating labels requires a role with the Manage usage labels permission. Where: "Create labels".
* **developer:** Can assign custom or core data usage labels to objects such as journeys, campaigns and offers to manage data access to them. The page states that a user with the C1 label will only have access to C1-labeled or unlabeled objects. Where: "Assign labels".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** From a Journey Optimizer object, such as a newly created Campaign, select the Manage access button.
* **Success check:** Your newly created label is now available in the list.

+++

<!-- ai-section-version: 1 | source-hash: d8309256 -->
