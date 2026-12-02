---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

- **TL;DR:** This page walks product and system administrators through the three role management tasks in the Permissions product: assigning an existing role to a user, editing a role's permissions, and creating a new custom role with specific permissions and sandboxes.

**Intents:**

- Assign a built-in or custom role to a user in Journey Optimizer
- Edit the permissions of an existing role (adding or removing rights)
- Create a new custom role with specific permissions and sandbox assignments
- Understand who has the authority to perform role and permission management

**Glossary:**

- **Role**: A collection of users sharing the same permissions and sandboxes, used to manage access within an organization *(product-specific)*
- **Permissions product**: The [!DNL Permissions] product, where you navigate to the Roles tab to assign, edit, or create a Role *(product-specific)*
- **Built-in role**: A pre-existing (out-of-the-box) Role with varying levels of permissions that you can assign to your users; the page links to the Built-in roles section for the list *(product-specific)*

**Guardrails:**

- Only Product or System administrators can assign, edit, or create roles (as stated in the Important note on the page: the steps can only be carried out by a Product or System administrator)
- Changes made to a built-in or custom role affect all users assigned to that role (as stated in the Important note on the page)

**Terminology:**

- Canonical name: Permissions product
- Do not confuse: "Assign a role" (adding a user to an existing role) ≠ "Create a role" (creating a new role with specific permissions and sandboxes to assign to users)
- Do not confuse: "Edit an existing role" (add or delete permissions on a built-in or custom role; changes affect all users assigned to that role) ≠ "Create a new role" (a new role with specific permissions that you then need to assign to users)

**FAQ:**

- **Q: Who can assign roles to users in Journey Optimizer?** — Only Product or System administrators.
- **Q: What happens if I edit a built-in role's permissions?** — Changes made to a built-in or custom role affect all users assigned to that role.
- **Q: Where do I go in the product to manage roles?** — In the Permissions product, navigate to the Roles tab.
- **Q: After a role is assigned, does the user receive a notification?** — The page states that the user receives an email redirecting them to your instance.

**Personas:**

* **admin:** Can assign, edit, and create roles in the Permissions product. Can add or delete permissions on a built-in or custom role, and assign sandboxes and permissions when creating a new role. The page states that only Product or System administrators can carry out these steps. Where: "Guardrails".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Navigate to the Roles tab in the Permissions product and select the desired role.
* **Success check:** The user receives an email redirecting them to your instance.
* **Previous:** Choosing which built-in role to assign before completing the assignment: [Journey Optimizer built-in Roles](/help/using/administration/ootb-product-profiles.md)
* **Next:** Assigning sandboxes to a newly created role: [Use and assign sandboxes](/help/using/administration/sandboxes.md)

+++
<!-- ai-accordion-version: 1 | source-hash: 783bd0b0 -->
