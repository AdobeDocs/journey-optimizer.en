---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Custom metadata lets you define your own business fields in Adobe Experience Platform schemas, choose which ones appear in the properties of journeys, Action campaigns and Orchestrated campaigns, and use the recorded values for reporting, data export and audience creation.

**Intents:**

* Define custom metadata fields in a custom field group of the custom metadata schema of an entity type
* Select, order and mark as required the fields displayed in the properties of journeys and campaigns, from the **[!UICONTROL Metadata]** configuration screen
* Fill in metadata values in the **[!UICONTROL Metadata fields]** section of a journey, Action campaign or Orchestrated campaign
* Reuse the same field group across entity types so the same metadata fields are tracked everywhere
* Use the metadata datasets for downstream reporting, to export data, or to build audiences from the profiles who received a given journey or campaign

**Glossary:**

* **Custom metadata**: Your own business fields, such as line of business, promotional region, product line, cost center, or project ID, displayed in the properties of your journeys, Action campaigns and Orchestrated campaigns *(product-specific)*
* **Custom metadata schema**: A record-based schema that [!DNL Journey Optimizer] automatically provisions for each of three entities, based on the **AJO Entity Class**: **AJO Campaign Custom Metadata Schema**, **AJO Journey Custom Metadata Schema** and **AJO Orchestrated Campaign Custom Metadata Schema** *(product-specific)*
* **Custom metadata dataset**: The dataset that receives the metadata values when a journey, Action campaign or Orchestrated campaign is activated: **AJO Campaign Custom Metadata Dataset**, **AJO Journey Custom Metadata Dataset** or **AJO Orchestrated Campaign Custom Metadata Dataset** *(product-specific)*
* **Field group**: A custom field group, for example **AJO Custom Metadata**, to which you add the custom metadata fields in the schema of an entity type
* **[!UICONTROL Metadata] configuration screen**: The screen reached from **[!UICONTROL Administration]** > **[!UICONTROL Configurations]** > **[!UICONTROL Manage]** in the **[!UICONTROL Metadata]** card, with one tab per entity type: **[!UICONTROL Journeys]**, **[!UICONTROL Campaigns]** and **[!UICONTROL Orchestrated Campaigns]** *(product-specific)*
* **Required field**: A field marked as **required** in the **[!UICONTROL Metadata]** configuration screen; it is displayed with an asterisk in the campaign or journey properties *(product-specific)*

**Guardrails:**

* The capability is available in Limited Availability; submit the request form or contact your Adobe representative to gain access
* You need the **[!DNL Manage schemas]** permission to edit the custom metadata schemas
* Do not edit the name of the custom metadata schemas
* Set the field type to **[!UICONTROL String]**; fields of any other type are not available for selection in the **[!UICONTROL Metadata]** configuration screen
* Do not mark fields as required in the schema, as this can cause issues when data is inserted; make fields required in the **[!UICONTROL Metadata]** configuration screen instead
* You can select up to 10 fields per entity type; if your schema contains more fields, select the 10 you want to display
* Field names must be unique in a sandbox; if a field with the same name already exists elsewhere in the sandbox, you might not be able to add it to your schema
* If a required field is not filled in, you cannot activate or publish the journey or campaign
* It can take a few minutes for schema changes to be displayed in the **[!UICONTROL Metadata]** configuration screen
* The configuration is independent for each entity type: you can select different fields, in a different order, for journeys, Action campaigns and Orchestrated campaigns

**Terminology:**

* Canonical name: Custom metadata — variants: custom metadata fields, metadata fields
* Canonical name: Orchestrated campaign — variants: Orchestrated campaigns
* Do not confuse: "Custom metadata" (your own business fields recorded in the entity datasets) ≠ "tags" and descriptions (the page states custom metadata tracks information that goes beyond what tags and descriptions can capture)

**FAQ:**

* **Q: Which entities support custom metadata?** — Journeys, Action campaigns and Orchestrated campaigns.
* **Q: Which field type can I use for custom metadata fields?** — **[!UICONTROL String]**. Fields of any other type are not available for selection in the **[!UICONTROL Metadata]** configuration screen. To provide a list of values, define the field as an enum.
* **Q: How many fields can I display per entity type?** — Up to 10 fields per entity type.
* **Q: How do I make a custom metadata field required?** — Mark it as **required** in the **[!UICONTROL Metadata]** configuration screen, not in the schema. A required field is displayed with an asterisk, and if it is not filled in you cannot activate or publish the journey or campaign.
* **Q: Where are the metadata values recorded?** — When a journey, Action campaign or Orchestrated campaign is activated, its metadata values are sent to the corresponding custom metadata dataset.
* **Q: Can I use the same fields for journeys and campaigns?** — Yes. Add the same field group to the schemas of the other entity types.

**Personas:**

* **admin:** Can define custom metadata fields in a custom field group of the AJO Campaign, AJO Journey or AJO Orchestrated Campaign Custom Metadata Schema. Can set the field type to String and define a field as an enum to provide a list of values. Can select up to 10 fields per entity type in the Metadata configuration screen, reorder them and mark them as required. The page states that you need the Manage schemas permission, and that you do not mark fields as required in the schema. Where: "Guardrails".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** In Adobe Experience Platform, browse to Data Management > Schemas, then open one of the custom metadata schemas from the Browse tab.
* **Success check:** The fields you selected appear in the Metadata fields section of the properties of each entity, in the order you specified.
* **Next:** To find where to fill in the metadata fields for an Action campaign: Action campaign properties (campaigns/campaign-properties.md); To find where to fill in the metadata fields for a journey: Journey properties (building-journeys/journey-properties.md)

+++

<!-- ai-section-version: 1 | source-hash: ff0994e0 -->
