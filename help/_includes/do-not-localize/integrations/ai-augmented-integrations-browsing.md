---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Configure a Browsing integration and link it to a Standard integration parameter so marketers can search, browse, and select items returned by an external API during authoring.

**Intents:**

* Configure the items path, search query parameter, and pagination for a Browsing integration.
* Choose how items are displayed to marketers.
* Preview search and pagination behavior with **Test browsing**.
* Link a Browsing integration to a Standard integration parameter.
* Select an item during authoring and insert its **Reference path** value into the integration parameter.

**Glossary:**

* **Browsing integration**: An integration that lets marketers search, browse, and paginate through items returned by an external API, then select a specific item directly in the authoring experience. *(product-specific)*
* **Items path**: The path where the list of items is located. *(product-specific)*
* **Offset parameter**: The request parameter that indicates the number of items to skip. *(product-specific)*
* **Page parameter**: The request parameter that indicates the page number. *(product-specific)*
* **Cursor parameter**: The request parameter that carries the cursor value. *(product-specific)*
* **Reference path**: The value corresponding to the selected entity that is automatically inserted into the integration parameter. *(product-specific)*
* **Test browsing**: A preview of search and pagination behavior with the configured settings. *(product-specific)*

**Guardrails:**

* Browsing integrations are created by an administrator from the **Browsing** tab of the **Integrations** configuration.
* When a parameter is linked to a **Browsing** integration, marketers can pick its value from a selector in the message or journey editor, rather than typing it manually.
* In Page pagination, **First page is** selects whether the first page is numbered 0 or 1; **Total pages path** is optional if the total count path is provided.

**Terminology:**

* Canonical name: Browsing integration.
* Do not confuse: **Offset parameter** indicates the number of items to skip; **Page parameter** indicates the page number; **Cursor parameter** carries the cursor value.
* Do not confuse: **Page size** sets the number of items to request per page; **Page size parameter** specifies the request parameter that indicates the number of items per page in Page pagination.

**FAQ:**

* **Q: Which pagination types can I choose?** Offset, Page, or Cursor.
* **Q: How can items be displayed to marketers?** The **Render** menu provides Table, List, and Avatar.
* **Q: What does Test browsing preview?** **Test browsing** previews the search and pagination behavior with the configured settings.
* **Q: How does a Browsing integration let marketers select a Standard integration parameter value?** Link the Browsing integration to the parameter on the Standard integration so marketers can select values through the Browsing selector instead of entering them manually.
* **Q: What value is inserted after an entity is selected and the selection is confirmed?** The corresponding **Reference path** value is automatically inserted into the integration parameter.

**Personas:**

* **marketer:** Can search, browse, and select items from an external API during authoring, instead of entering values manually. Can select Add personalization, open integrations, select an integration, then search, browse, and select an entity to confirm. The page states that the corresponding Reference path value is then automatically inserted into the integration parameter. Where: "Select items during authoring".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Access your campaign content and select Add personalization from your Text or HTML Components.
* **Success check:** The corresponding Reference path value is then automatically inserted into the integration parameter.
* **Previous:** Link a Browsing integration to a parameter on a Standard integration: [Create Standard integrations](/help/using/integrations/integrations-create.md)
* **Next:** Learn more about the Text or HTML components used for personalization: [Use Email Designer content components](/help/using/email/content-components.md); Troubleshoot issues with Browsing or Standard integrations: [Frequently asked questions about Integrations](/help/using/integrations/vendor-integration-faq.md)

+++

<!-- ai-section-version: 1 | source-hash: 76fdf9e9 -->