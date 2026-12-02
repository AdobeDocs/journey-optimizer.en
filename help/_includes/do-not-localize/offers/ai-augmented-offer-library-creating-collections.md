---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** In the legacy Decision Management capability, collections let you organize your offers by regrouping them into categories of your choice, as dynamic collections based on collection qualifiers or as static collections of manually selected offers.

**Intents:**

* Find the list of offer collections in the Offers menu.
* Create a collection from the Collections tab with Create collection, specifying its name and type.
* Create a dynamic collection by selecting, in the left pane, the collection qualifier of the offers to add, then selecting Save.
* Create a static collection by filtering the list of offers in the left pane (status, collection qualifier, date, channel, content type) and selecting the offers to add.
* Assign custom or core data usage labels to a static collection with Manage access.
* Select a created collection in the list to edit or delete it.

**Glossary:**

* **Collection** *(product-specific)*: A way to organize offers by regrouping them into categories of your choice, for example a "sport" collection that contains sport-related offers only.
* **Dynamic collection** *(product-specific)*: A collection of offers based on collection qualifiers. Dynamic collections are updated automatically: for example, if a new offer is created with the selected collection qualifier, it is automatically added to the collection.
* **Static collection** *(product-specific)*: A collection built by manually selecting individual offers to include in the collection. A static collection is not updated automatically and can only be updated by manually adding more offers to it.
* **Collection qualifier** *(product-specific)*: The criterion that a dynamic collection is based on. All the offers with the selected collection qualifier are saved in the dynamic collection.

**Guardrails:**

* The use of OLAC is not available for dynamic collections; it has to be managed at the offer level.
* Because OLAC is managed at the offer level, it is possible that you do not see any offers in a dynamic collection if you do not have access to any of these offers.

**Terminology:**

* Canonical name: Collection qualifier — variants: tags (previous name)
* Canonical name: Object level access control — Acronym: OLAC — variants: Object Level Access Control
* Do not confuse: "Decision Management" (the legacy capability this page covers) ≠ "Decisioning" (the new capability, with its own Collections page)
* Do not confuse: "Dynamic collection" ≠ "Static collection"

**FAQ:**

* **Where is the list of offer collections?** The list of offer collections is accessible in the Offers menu.
* **What types of collections can I create?** You can create dynamic collections, based on collection qualifiers, and static collections, built by manually selecting individual offers.
* **How do I add offers to a static collection?** Static collections are not updated automatically. To add offers to a static collection, edit it and add them manually.
* **Are new offers added to a dynamic collection automatically?** Yes. If a new offer is created with the selected collection qualifier, it is automatically added to the collection.
* **Can I assign data usage labels to a dynamic collection?** No. The use of OLAC is not available for dynamic collections; it has to be managed at the offer level. You can assign custom or core data usage labels to a static collection with Manage access.
* **Why do I not see any offers in a dynamic collection?** It is possible that you do not see any offers in a dynamic collection if you do not have access to any of these offers, because access is managed at the offer level.

**Related pages:**

* For collections in the new Decisioning capability: [Collections](/help/using/experience-decisioning/collections.md)
* To find out which capability you are using: [Learn about Decisioning](/help/using/experience-decisioning/gs-experience-decisioning.md)
* For more on collection qualifiers creation: [Create collection qualifiers](/help/using/offers/offer-library/creating-tags.md)
* To assign custom or core data usage labels to a static collection: [Learn more about Object Level Access Control (OLAC)](/help/using/administration/object-based-access.md)

**Personas:**

* **marketer:** Can create a collection from the Collections tab with Create collection, specifying its name and type. Can create a dynamic collection by selecting, in the left pane, the collection qualifier of the offers to add, then selecting Save. Can create a static collection by filtering the list of offers in the left pane by status, collection qualifier, date, channel or content type, then selecting the offers to add. Can assign custom or core data usage labels to a static collection with Manage access. Can select a created collection in the list to edit or delete it. The page states that static collections are not updated automatically, so offers have to be added to them manually. Where: "Create collections".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Go to the Collections tab, then select Create collection.
* **Success check:** Once the collection is created, it displays in the list.

+++

<!-- ai-section-version: 1 | source-hash: 27bdd107 -->
