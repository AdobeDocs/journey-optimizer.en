---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page introduces the core access control concepts in Journey Optimizer (roles, permissions, sandboxes, and object- and attribute-based access control) so you can plan how to grant users the right access.

**Intents:**

* Understand how access control for Journey Optimizer is provided through Permissions in Adobe CX Enterprise.
* Check which administrator role is needed to configure access control and grant or withdraw permissions.
* Learn how roles, permissions and sandboxes relate to each other.
* Tell object-based access control apart from attribute-based access control.
* Find the pages to grant access, review built-in permissions, manage sandboxes and set up attribute-based access control.

**Glossary:**

* **Permissions**: A set of rights and restrictions that authorize or deny access to in-product features and capabilities. Permissions are unitary rights which allow you to define the authorizations assigned to roles.
* **Resource** *(product-specific)*: The grouping under which each permission is gathered, for example Journey or Offers, representing the different functionalities or objects in Journey Optimizer.
* **Roles**: A collection of users who share the same permissions and sandboxes. A role comes with a set of unitary rights (permissions) which allows users access to certain functionalities or objects in the interface.
* **Built-in roles** *(product-specific)*: The range of pre-existing roles that Journey Optimizer offers, each with varying levels of permissions, to assign to your users.
* **Policies**: Used with roles by Permissions to link users with permissions and sandboxes. In attribute-based access control, an administrator defines access policies that include attributes to manage user access permissions.
* **Sandboxes**: Virtual sandboxes partition instances into separate, isolated virtual environments. Sandboxes are assigned through roles in Permissions.
* **Object-based access control**: Labels to limit the access to an object. This approach protects sensitive digital assets from unauthorized users and ensures further protection of personal data.
* **Attribute-based access control**: Authorizations to manage data access for specific teams or groups of users. It enables administrators to control access to specific objects and/or capabilities based on attributes.
* **Attribute**: Attributes can be metadata added to an object, such as a label added to a schema field or segment.

**Prerequisites and permissions:**

* To configure access control for Journey Optimizer, you must have system or product administrator privileges for your organization.
* The minimum role that can grant or withdraw permissions is a product administrator. System administrators can also manage permissions (no restrictions).

**Terminology:**

* Canonical name: Journey Optimizer — Acronym: AJO (Adobe Journey Optimizer)
* Canonical name: Attribute-based access control — Acronym: ABAC — variants: Attribute-based access management
* Canonical name: Object-based access control — variants: Object-based access management
* Do not confuse: "Permissions" (the unitary rights assigned to roles) ≠ "Permissions" in Adobe CX Enterprise (the functionality through which access control for Journey Optimizer is provided).
* Do not confuse: "Roles" ≠ "Permissions": users are grouped in roles, and permissions are the rights assigned to those roles.

**FAQ:**

* **Who can configure access control for Journey Optimizer?** Users with system or product administrator privileges for the organization. The minimum role that can grant or withdraw permissions is a product administrator.
* **Where is access control for Journey Optimizer provided?** Through Permissions in Adobe CX Enterprise, which leverages roles and policies to link users with permissions and sandboxes.
* **Does Journey Optimizer offer pre-existing roles?** Yes. Journey Optimizer offers a range of pre-existing roles, each with varying levels of permissions, to assign to your users.
* **How are sandboxes assigned to users?** Sandboxes are assigned through roles in Permissions.
* **How does Coworker handle Journey Optimizer permissions?** Coworker administrators decide which users and user groups can use Coworker. Coworker then applies each user's Journey Optimizer permissions.
* **What can attribute-based access control be based on?** Attributes, which can be metadata added to an object, such as a label added to a schema field or segment, included in access policies that an administrator defines.

**Related pages:**

* To learn about the available built-in roles: [Built-in roles](/help/using/administration/ootb-product-profiles.md)
* To learn more about permissions: [Permission levels](/help/using/administration/high-low-permissions.md)
* To use and manage sandboxes: [using sandboxes](/help/using/administration/sandboxes.md)
* To restrict access to objects with labels: [Object-based access management](/help/using/administration/object-based-access.md)
* To control access based on attributes: [Attribute-based access management](/help/using/administration/attribute-based-access.md)
* To start configuring permissions and grant access: [Grant access](/help/using/administration/permissions.md)
* To review the built-in permissions: [Built-in permissions](/help/using/administration/ootb-permissions.md)

**Personas:**

* **admin:** Can configure access control for Journey Optimizer through Permissions in Adobe CX Enterprise, assigning roles, permissions and sandboxes to users. The page states that the minimum role that can grant or withdraw permissions is a product administrator. Where: "Prerequisites and permissions".
* **developer:** Can manage data access with attribute-based access control, where attributes can be metadata such as a label added to a schema field or segment. Where: "Get started with access control".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Choose from the range of pre-existing roles, each with varying levels of permissions, to assign to your users.
* **Next:** To start configuring permissions: [Grant access](/help/using/administration/permissions.md); To manage data access based on attributes: [Attribute-based access control](/help/using/administration/attribute-based-access.md)

+++

<!-- ai-section-version: 1 | source-hash: db5d1da3 -->
