---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Access control for Journey Optimizer is provided through Permissions in Adobe CX Enterprise, and user management is based on five key concepts: roles, permissions, sandboxes, object-based access control, and attribute-based access control.

**Intents:**

* Understand the five core access control concepts: roles, permissions, sandboxes, object-based access control, and attribute-based access control
* Know who can configure access control (system or product administrator)
* Navigate to the right documentation section for each access control topic
* Plan how to grant users the right access by learning the core access control concepts

**Glossary:**

* **Roles**: A collection of users who share the same permissions and sandboxes; with Journey Optimizer, you can choose from a range of pre-existing Roles, each with varying levels of permissions *(product-specific)*
* **Permissions**: Unitary rights defining the authorizations assigned to Roles, grouped under resources such as Journey or Offers *(product-specific)*
* **Sandboxes**: Virtual sandboxes partition instances into separate, isolated virtual environments; Sandboxes are assigned through roles in Permissions *(product-specific)*
* **Object-based access control**: Labels to limit the access to an object; this approach protects sensitive digital assets from unauthorized users and ensures further protection of personal data *(product-specific)*
* **Attribute-based access control**: Authorizations to manage data access for specific teams or groups of users; it enables administrators to control access to specific objects and/or capabilities based on attributes, which can be metadata added to an object, such as a label added to a schema field or segment *(product-specific)*

**Guardrails:**

* Configuring access control requires system or product administrator privileges (prerequisite); system administrators have no restrictions
* The minimum role that can grant or withdraw permissions is a product administrator (as stated on the page)
* Coworker administrators decide which users and user groups can use Coworker; Coworker then applies each user's Journey Optimizer permissions

**Terminology:**

* Canonical name: Attribute-based access control — Acronym: ABAC — variants: Attribute-based access management (link text on the page)
* Canonical name: Object-based access control — Acronym: OLAC (Object level access control, the name used on the related object-based access page) — variants: Object-based access management (link text on the page)
* Do not confuse: "Object-based access control" (labels to limit the access to an object) ≠ "Attribute-based access control" (access based on attributes, which can be metadata added to an object, such as a label added to a schema field or segment)
* Do not confuse: "Roles" (a collection of users with shared permissions and sandboxes) ≠ "Permissions" (the unitary rights grouped under resources that are assigned to roles)

**FAQ:**

* **Q: Who can configure access control in Journey Optimizer?** — Users with system administrator or product administrator privileges.
* **Q: What is the minimum administrator level required to grant or withdraw permissions?** — Product administrator.
* **Q: Are sandboxes managed independently of roles?** — The page states that Sandboxes are assigned through roles in Permissions.
* **Q: Where is access control for Journey Optimizer managed?** — Through Permissions in Adobe CX Enterprise; this functionality leverages roles and policies, which link users with permissions and sandboxes.
* **Q: Who decides which users can use Coworker?** — Coworker administrators decide which users and user groups can use Coworker. Coworker then applies each user's Journey Optimizer permissions.

**Personas:**

* **admin:** Can configure access control for Journey Optimizer with system or product administrator privileges. The page states that system administrators have no restrictions. The minimum role that can grant or withdraw permissions is a product administrator. Where: "Guardrails".
* **developer:** Can have access to specific objects controlled through attribute-based access control, using attributes that are metadata added to an object. The page states that an example is a label added to a schema field or segment. Where: "Get started with access control".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Learn more about the available built-in roles on this page.
* **Next:** Learn more about the available built-in roles: [Journey Optimizer built-in Roles](/help/using/administration/ootb-product-profiles.md); Learn more about permission levels: [Permission levels](/help/using/administration/high-low-permissions.md)

+++
<!-- ai-accordion-version: 1 | source-hash: d4984095 | related: administration/object-based-access.md -->
