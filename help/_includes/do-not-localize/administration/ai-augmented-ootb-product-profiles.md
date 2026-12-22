---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Journey Optimizer ships with built-in roles — from Campaign Administrator to Orchestrated Campaign Viewer — each listing the permissions it includes, so administrators can grant users access to certain functionalities or objects in the interface.

**Intents:**

* Identify which built-in role best fits a user's job responsibilities
* Understand what each built-in role can and cannot do (including publish rights)
* Compare roles across journey, campaign, and orchestrated campaign domains
* Find a built-in role that grants a ready-made level of access matching a user's responsibilities
* Understand which roles include the Enable AI Assistant permission

**Glossary:**

* **Built-in role**: A set of unitary rights which allows users access to certain functionalities or objects in the interface *(product-specific)*
* **Journey Administrator**: Built-in role enabling management and publication of Journeys and Decision management, including channel configuration and data governance permissions *(product-specific)*
* **Campaign Administrator**: Built-in role enabling management and publication of Campaigns and Decision management, including channel configurations *(product-specific)*
* **Decisioning manager**: Built-in role providing access exclusively to the Decision management menu; can manage, view, and publish decisions *(product-specific)*
* **Content Library Manager**: Built-in role providing access only to the Content templates menu; cannot access journeys or campaigns *(product-specific)*
* **Test mode**: Named in the journey permissions: Manage journeys includes stop (live, test mode and dry run) and Publish journeys includes start test mode *(product-specific)*
* **Dry run**: Named in the journey permissions: Manage journeys includes stop (live, test mode and dry run) and Publish journeys includes start dry run *(product-specific)*

**Terminology:**

* Canonical name: Built-in roles
* Do not confuse: "Campaign Approver" (allows users to approve deliveries and publish them) ≠ "Campaign Manager" (allows users to create and edit Campaigns but will not be able to publish them)
* Do not confuse: "Journey Approver" (allows users to approve deliveries and publish them) ≠ "Journey Manager" (allows users to create and edit Journeys but will not be able to publish them)
* Do not confuse: "Journey Viewer" (read-only access to journeys and decision management) ≠ "Campaign Viewer" (read-only access to campaigns and decision management)
* Do not confuse: "Orchestrated Campaign Administrator" (allows the administration menus with the possibility to manage and publish Orchestrated campaigns) ≠ "Campaign Administrator" (allows the administration menus with the possibility to manage and publish Campaigns and Decision management)

**FAQ:**

* **Q: Which built-in roles can publish journeys?** — Journey Administrator and Journey Approver can publish journeys.
* **Q: Can a Journey Manager publish journeys?** — No; the page states the Journey Manager role will not be able to publish journeys, and its Journeys permissions are Manage journeys, View journeys events, and View journeys report.
* **Q: Which role grants access only to the Decision management menu?** — Decisioning manager.
* **Q: Which role provides access only to content templates?** — Content Library Manager.
* **Q: Which built-in roles include the Enable AI Assistant permission?** — Orchestrated Campaign Administrator, Orchestrated Campaign Approver, Orchestrated Campaign Manager, and Orchestrated Campaign Viewer.

**Personas:**

* **admin:** Can assign a built-in role, such as Journey Administrator or Decisioning manager, to grant a user a ready-made level of access. The page states that Journey Administrator includes permissions to manage merge policies, manage profiles, manage segments, and grant access to sandboxes. Where: "Journey Administrator".
* **marketer:** Can create and edit journeys with the Journey Manager role, or campaigns with the Campaign Manager role. The page states that Journey Manager and Campaign Manager will not be able to publish them. Where: "Journey Manager".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Explore the built-in roles and the permissions each one includes.
* **Next:** Building a custom role from individual permissions: [Built-in Roles](/help/using/administration/ootb-permissions.md)

+++
<!-- ai-accordion-version: 1 | source-hash: b07363a6 -->
