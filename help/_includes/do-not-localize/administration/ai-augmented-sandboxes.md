---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to use sandboxes in Adobe Journey Optimizer, assign them to roles in Permissions, target them in API calls, and configure content access with shared folders.

**Intents:**

* Switch from one sandbox to another with the sandbox switcher.
* Assign different sandboxes to out-of-the-box or custom Roles in Permissions.
* Remove sandbox access from a Role with the X icon next to the sandbox.
* Use a development sandbox while you test Journey Optimizer API calls, and then move your objects to production with sandbox tooling.
* Configure content accessibility by assigning a content shared folder to each of your sandboxes.

**Glossary:**

* **Sandbox** *(product-specific)*: A virtual environment that partitions your Adobe Journey Optimizer instance into separate, isolated workspaces, for development, testing, or production. Journey Optimizer reflects the Adobe Experience Platform sandboxes created for a given organization.
* **Sandbox switcher** *(product-specific)*: The control at the top-right of your screen, next to your organization's name, used to switch from one sandbox to another.
* **`x-sandbox-name` header**: The header in which you send the sandbox name in each Journey Optimizer API call.
* **Content shared folder**: A shared folder assigned to a sandbox to configure content accessibility. Shared folders are created and configured in the Storage tab displayed in the Admin Console for administrators.

**Guardrails:**

* Each Journey Optimizer API call runs against one sandbox.
* For your content to sync with the correct sandbox, you must follow the same syntax as the sandbox for the shared folder. For example, if your sandbox is called "development", your shared folder should have the same name.

**Prerequisites and permissions:**

* Sandbox management can only be carried out by a Product or System administrator.
* For Journey Optimizer API calls, make sure the product profile linked to your integration has the required permissions on the sandbox.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform

**FAQ:**

* **Where can Adobe Experience Platform sandboxes be created or reset?** Adobe Experience Platform sandboxes can be created or reset from your Adobe Experience Platform instance.
* **Where is the sandbox switcher?** At the top-right of your screen, next to your organization's name.
* **Who can manage sandboxes?** Sandbox management can only be carried out by a Product or System administrator.
* **How does a Journey Optimizer API call know which sandbox to use?** Send the sandbox name in the `x-sandbox-name` header.
* **What can a system administrator do with shared folders?** If you have access to the Admin Console as a system administrator, you can create shared folders and add delegates with different access levels to your shared folders.

**Related pages:**

* To copy journeys and templates between sandboxes: [Export objects to another sandbox](/help/using/configuration/copy-objects-to-sandbox.md)
* To assign sandboxes through roles: [Learn how to assign sandboxes](/help/using/administration/permissions.md#create-product-profile)
* For a complete API request: [Make your first API call](/help/using/configuration/first-api-call.md)

**Personas:**

* **admin:** Can assign different sandboxes to out-of-the-box or custom Roles from the Roles tab in Permissions. Can remove sandbox access from a Role with the X icon next to the sandbox. The page states that sandbox management can only be carried out by a Product or System administrator. Where: "Assign sandboxes".
* **developer:** Can send the sandbox name in the `x-sandbox-name` header of each Journey Optimizer API call. Can use a development sandbox while testing, and then move objects to production with sandbox tooling. The page states that each Journey Optimizer API call runs against one sandbox. Where: "Sandboxes and API calls".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Select the currently active sandbox in the sandbox switcher and select another sandbox from the drop-down list.
* **Next:** After testing in a development sandbox, to move your objects to production: [Export objects to another sandbox](/help/using/configuration/copy-objects-to-sandbox.md)

+++

<!-- ai-section-version: 1 | source-hash: f0a0cd06 -->
