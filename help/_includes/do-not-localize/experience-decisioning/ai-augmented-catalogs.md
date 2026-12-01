---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Explains how catalogs organize decision items, how to access and edit the catalog's schema to add custom attributes, and which guardrails and limitations Decisioning enforces.

**Intents:**

* Understand the role of a catalog in organizing decision items.
* Access the catalog's schema and add a custom attribute to it.
* Distinguish standard attributes from custom attributes in the catalog schema.
* Make a custom attribute available for personalization.
* Check the guardrails and limitations that Decisioning enforces: supported data types, custom attribute limit, nesting restrictions, and field naming and data types.

**Glossary:**

* **Catalog** *(product-specific)*: In Decisioning, a central container for organizing decision items.
* **"Offers" catalog** *(product-specific)*: For now, the single catalog within which all created decision items are consolidated; it is accessible via the **Catalogs** menu.
* **Catalog schema** *(product-specific)*: The Adobe Experience Platform schema to which each catalog is linked. It encompasses all the attributes assignable to a decision item, and it is where the attributes of decision items are stored.
* **Standard attributes (`_experience` node)** *(product-specific)*: The decision item attributes included in the `_experience` node of the catalog schema, such as name, start and end date, and description.
* **Custom attributes (`_<imsOrg>` node)** *(product-specific)*: The decision item attributes housed in the `_<imsOrg>` node of the catalog schema, where `<imsOrg>` is replaced by your organization's name. By default, no custom attributes are configured. Once the schema is saved, a new custom attribute is available in the decision item creation screen, alongside the standard attributes, within the **Custom attributes** section.
* **Decisioning Content** *(product-specific)*: The data type to select to make a field, or a custom attribute, available for personalization. It allows you to define the attribute value at delivery time using profile, context, journey, and audience data.
* **Decisioning Asset** *(product-specific)*: One of the supported data types. The value input on a decisioning asset attribute is a public URL; most of the time, it would point to an image.

**Guardrails:**

* **Supported data types:** For now, Decisioning exclusively supports String, Integer, Boolean, Date, DateTime, Decisioning Asset, Decisioning Content, and Object. Any field falling outside these data types will not be available for use when authoring a decision item or a catalog.
* **Custom attribute limit:** Each decision item can include up to 100 custom attributes.
* **Nesting restrictions:** A maximum of four levels of nesting is supported (hard limit). Images are not supported at the last level.
* **Field naming and data types:** Field names and data types must be consistent across field groups in the catalog schema. You cannot define the same field with different capitalization or a different data type in another field group. If you need to use a different data type, create the field at a different path.

**Terminology:**

* Canonical name: Item catalog — variants: catalog (short form used in the page text)
* Canonical name: Catalog schema — variants: the catalog's schema, schema
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Experience Data Model — Acronym: XDM — used on the page in the link text "XDM System documentation"
* Synonyms: "decision item creation screen" = "item creation screen"
* **Do not confuse:** "standard attributes" ≠ "custom attributes"

**FAQ:**

* **How do I access the catalog's schema?** From the items list, click the **Edit schema** button located next to the **Create item** button. The catalog's schema opens in a new tab.
* **Where are the new custom attributes available once I save the schema?** The new field is available in the decision item creation screen, within the **Custom attributes** section.
* **Which data types does Decisioning support?** For now, Decisioning exclusively supports String, Integer, Boolean, Date, DateTime, Decisioning Asset, Decisioning Content, and Object. Any field falling outside these data types will not be available for use when authoring a decision item or a catalog.
* **What are the custom attribute limit and the nesting restrictions?** Each decision item can include up to 100 custom attributes. A maximum of four levels of nesting is supported (hard limit), and images are not supported at the last level.
* **How do I make a custom attribute available for personalization?** Select the **Decisioning Content** type. This allows you to define the attribute value at delivery time using profile, context, journey, and audience data.
* **Can I define the same field with a different data type in another field group?** No. Field names and data types must be consistent across field groups in the catalog schema. You cannot define the same field with different capitalization or a different data type in another field group. If you need to use a different data type, create the field at a different path.

**Examples:**

* `_luma` is the organization's node (`_<imsOrg>`) for the Luma company.

**Related pages:**

* To find the new custom attributes in the decision item creation screen once the schema is saved: [decision item creation](/help/using/experience-decisioning/items.md)

**Personas:**

* **marketer:** Can add custom attributes in the `_<imsOrg>` node of the catalog schema and select the Decisioning Content type to make them available for personalization. The page states that each decision item can include up to 100 custom attributes. Where: "Access and edit the catalog's schema".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** From the items list, select the Edit schema button located next to the Create item button.
* **Success check:** After you save the schema, the new field is available in the decision item creation screen, within the Custom attributes section.
* **Next:** To find the new custom attribute in the decision item creation screen once the schema is saved: [decision item creation](/help/using/experience-decisioning/items.md)

+++

<!-- ai-section-version: 1 | source-hash: dc533d34 -->
