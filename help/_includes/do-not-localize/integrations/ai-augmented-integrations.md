---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The Integrations feature links Adobe Journey Optimizer to third-party systems so that data and composable content managed elsewhere can be used during authoring and at send time to personalize content.

**Intents:**

* Understand what the Integrations feature does and what external data it can bring into Journey Optimizer.
* Assign the Integrations related permissions to a role in the Permissions product.
* Choose between a Standard integration and a Browsing integration for a use case.
* Follow the overall setup: an administrator creates a Standard integration and optionally links it to a Browsing integration, then a marketer applies the configured integrations to personalize Email, Mobile message, and Push content.

**Glossary:**

* **Integrations:** *(product-specific)* The Journey Optimizer feature that links Adobe Journey Optimizer to third-party systems whose data and composable content you already manage elsewhere, and surfaces that material during authoring and at send time.
* **Standard integration:** *(product-specific)* An integration that connects Journey Optimizer directly to a third-party API to pull data or content for personalization at authoring or send time. Its parameter values are either fixed constants or resolved from variables you map in your campaign or journey.
* **Browsing integration:** *(product-specific)* An integration that lets marketers search, browse, and paginate through a list of items returned by an external API, then select a specific item directly in the authoring experience instead of typing a value. A Browsing integration is linked to a Standard integration's parameter so the value marketers select is automatically passed to the API call.
* **AJO Integration Configuration:** *(product-specific)* The resource added to a role in the Permissions product to select the Integrations permissions from the drop-down menu.

**Prerequisites and permissions:**

* To start using Integrations, users need to be granted the Manage AJO integration configuration and View AJO integration configuration permissions.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Integrations

**FAQ:**

* **Which permissions are needed to start using Integrations?** Users need to be granted the Manage AJO integration configuration and View AJO integration configuration permissions.
* **How do I assign the Integrations related permissions?** In the Permissions product, go to the Roles tab, select the desired Role, select Edit, add the AJO Integration Configuration resource, select the appropriate Integrations permissions from the drop-down menu, and select Save.
* **What happens to users already assigned to a role when its Integrations permissions are saved?** Any users already assigned to this role have their permissions automatically updated.
* **How do I give the role to new users?** Navigate to the Users tab within the Roles dashboard, select Add User, enter the user's name, email address, or choose from the list, then select Save.
* **What are the two tabs of the Integrations menu?** Standard and Browsing.
* **Who sets up and uses an integration?** As an administrator, you create a Standard integration and optionally link it to a Browsing integration. As a marketer, you apply your configured integrations to personalize Email, Mobile message, and Push content.

**Examples:**

* With the Integrations feature, you can access external data and pull content from third-party tools such as Rewards Points from loyalty systems, Price Information for products, Product Recommendations from recommendation engines, and Logistics Updates like delivery status.

**Related pages:**

* For details on the Integrations permissions: [Learn more on permissions](/help/using/administration/permissions.md)
* To create a Standard integration: [Create Standard integrations](/help/using/integrations/integrations-create.md)
* To create a Browsing integration: [Create Browsing integrations](/help/using/integrations/integrations-browsing.md)
* To apply configured integrations to personalize Email, Mobile message, and Push content: [Use External integrations for personalization](/help/using/integrations/integrations-personalization.md)

**Personas:**

* **marketer:** Can apply configured integrations to personalize Email, Mobile message, and Push content. Can search, browse, and paginate through a list of items returned by an external API through a Browsing integration. Can then select a specific item directly in the authoring experience instead of typing a value. Where: "Step-by-step".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Make sure you have the Manage AJO integration configuration and View AJO integration configuration permissions before you start.
* **Next:** As an administrator, create a Standard integration: [Create Standard integrations](/help/using/integrations/integrations-create.md); As a marketer, apply your configured integrations to personalize Email, Mobile message, and Push content: [Use External integrations for personalization](/help/using/integrations/integrations-personalization.md)

+++

<!-- ai-section-version: 1 | source-hash: 0920a9d8 -->
