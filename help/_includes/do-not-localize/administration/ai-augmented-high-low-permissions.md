---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page lists, for each Journey Optimizer resource, the high-level permissions that can be assigned to a role and the low-level permissions each one includes.

**Intents:**

* Understand the difference between a high-level permission and the low-level permissions it encompasses.
* Find which low-level permissions a given high-level permission includes (for example **Manage journeys** or **Manage messages presets**).
* Choose between the Manage, View and, for journeys, campaigns and orchestrated campaigns, Publish permissions of a resource (journeys, campaigns, orchestrated campaigns, decisions, channel configurations).
* Identify which permission allows users to export, view or manage the suppression list.
* Identify which permission gives access to the Generate content menu in Journey Optimizer.

**Glossary:**

* **High-level permission** *(product-specific)*: a permission that can be assigned to a role, such as **Publish journeys** and **Manage subdomains delegation**. High-level permissions encompass low-level permissions.
* **Low-level permission** *(product-specific)*: a permission that comes from a high-level permission, written as an identifier such as `journeys.read` or `journeys.write`.
* **Role**: a set of permissions allowing users to access the different features.
* **Resource**: the group under which the page lists related high-level permissions: Journey, Journey Optimizer rules, Campaign, Decision management, Channel configurations, AI assistance and Orchestrated campaign.
* **Journey Optimizer specific / Adobe Experience Platform specific / Decision management specific / Data Collection specific**: the groups under which the page lists the low-level permissions of a high-level permission.

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform.
* Canonical name: Channel configurations resource — the page lists under it the permissions for file routing, IP pools, key registry, landing page settings, messages general settings, messages presets, PTR records, seed lists, SMS subdomains, subdomains delegations and suppression.
* Do not confuse: **Manage messages presets** (read, create, edit, and delete channel configurations across channels at the sandbox level) ≠ **View messages presets** (view messages presets).
* Do not confuse: **Manage orchestrated campaigns** (create new and edit/delete Orchestrated campaigns) ≠ **Manage orchestrated campaigns admin** (create new and edit/delete links and reconciliations between Adobe Experience Platform Profiles and Relational store entities).
* Do not confuse: **Export suppression list** (download the suppression list as a CSV file) ≠ **View suppression list** (view the suppression list content and settings) ≠ **Manage suppression** (define the number of bounces before an email address is added to the suppression list, and add and delete entries to/from the suppression list).
* Do not confuse: **View decisions** (use an existing Activity and related business objects to make the decisions) ≠ **Manage decisions** (create new and edit/delete existing Activity entities, and manage the objects used in those activities).

**FAQ:**

* **What does the Journey administrator role receive from the Manage journeys permission?** The low-level permissions that allow the Journey administrator to write, read and delete journeys.
* **Does Manage journeys allow users to publish journeys?** The page lists `journeys.publish` only under **Publish journeys**, which allows users to publish journeys.
* **Which permission allows users to use events and data in the journey flow?** **View journeys events, data sources and actions**.
* **Which permission allows users to download the suppression list as a CSV file?** **Export suppression list**, listed under the Campaign resource.
* **Which permission gives access to the Generate content menu?** **Generate content**, which includes the low-level permission `ai-assistant-generated-content.generate`.
* **Does Coworker respect these permissions?** Yes. Coworker administrators decide who can use Coworker, and Coworker respects the permissions listed on this page.

**Examples:**

* Journey resource: the **Journey administrator** role is assigned the **Manage journeys** permission, which results in the low-level permissions `journeys.read`, `journeys.write`, `journeys.delete` and `messages.read` (Journey Optimizer specific), and `segments.read`, `profiles.read`, `datasets.read` and `schemas.read` (Adobe Experience Platform specific).

**Personas:**

* **admin:** Can assign high-level permissions such as Publish journeys and Manage subdomains delegation to a role, each one encompassing low-level permissions. Can choose between permissions of a resource, for example Manage journeys, View journeys and Publish journeys for the Journey resource. Where: "Permission levels".
* **developer:** Can find the low-level permission identifiers of each high-level permission, such as journeys.read, journeys.write, journeys.delete and messages.read under Manage journeys. Can see that View journeys report includes datasets.read, queries.read, queries.write and queries.delete. The page states that journeys.publish is listed only under Publish journeys. Where: "Journey resource".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Assign a high-level permission, such as Manage journeys, to a role.
* **Success check:** The Journey administrator role assigned Manage journeys gets the low-level permissions that allow it to write, read and delete journeys.

+++

<!-- ai-section-version: 1 | source-hash: a7a56d8e -->
