---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Custom metadata lets you create your own business fields in the Adobe Experience Platform schemas, display them in the properties of your journeys, Action campaigns and Orchestrated campaigns, and use the recorded values for reporting, data export and audience creation.

**Intents:**

* Define custom metadata fields in a custom field group of the AJO Campaign Custom Metadata Schema, the AJO Journey Custom Metadata Schema or the AJO Orchestrated Campaign Custom Metadata Schema.
* Reuse the same field group across the schemas of the three entity types to track the same metadata fields across all orchestration types.
* Choose which custom metadata fields appear in the properties of journeys and campaigns, and in which order, from the Metadata configuration screen.
* Mark custom metadata fields as required in the Metadata configuration screen.
* Fill in custom metadata values in the Metadata fields section of a journey, Action campaign or Orchestrated campaign.
* Use the custom metadata datasets to export data for downstream reporting or to build audiences based on the metadata of the journeys and campaigns that profiles received.

**Glossary:**

* **Custom metadata** *(product-specific)*: Business fields you create and display in the properties of your journeys, Action campaigns and Orchestrated campaigns, to track information that goes beyond what tags and descriptions can capture.
* **AJO Entity Class** *(product-specific)*: A record-based Journey Optimizer class on which the custom metadata schemas are based.
* **AJO Campaign Custom Metadata Schema, AJO Journey Custom Metadata Schema, AJO Orchestrated Campaign Custom Metadata Schema** *(product-specific)*: The record-based schemas that Journey Optimizer automatically provisions, one for Action campaigns, one for journeys and one for Orchestrated campaigns.
* **Custom field group**: The field group you create in a custom metadata schema (for example with the display name AJO Custom Metadata) to hold your custom metadata fields.
* **Metadata configuration screen** *(product-specific)*: The screen opened from the Metadata card in Administration > Configurations, with one tab per entity type (Journeys, Campaigns and Orchestrated Campaigns), where you choose which custom metadata fields appear in the properties and in which order.
* **Metadata fields section** *(product-specific)*: The section of the properties of a journey, Action campaign or Orchestrated campaign where the selected custom metadata fields appear.
* **AJO Campaign Custom Metadata Dataset, AJO Journey Custom Metadata Dataset, AJO Orchestrated Campaign Custom Metadata Dataset** *(product-specific)*: The datasets to which the metadata values of an Action campaign, a journey or an Orchestrated campaign are sent when it is activated.

**Guardrails:**

* You can select up to 10 fields per entity type in the Metadata configuration screen. If your schema contains more fields, select the 10 you want to display.
* Set the custom metadata field type to String. Fields of any other type are not available for selection in the Metadata configuration screen.
* Do not edit the name of the custom metadata schemas.
* Do not mark custom metadata fields as required in the schema, as this can cause issues when data is inserted.
* Field names must be unique in a sandbox. If a field with the same name already exists elsewhere in the sandbox, you might not be able to add it to your custom metadata schema.
* If a required custom metadata field is not filled in, you cannot activate or publish the journey or campaign.

**Prerequisites and permissions:**

* Access to the custom metadata capability, which is available in Limited Availability: submit the request form or contact your Adobe representative to gain access.
* The Manage schemas permission, to edit the custom metadata schemas.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* The Campaigns tab of the Metadata configuration screen is the tab for Action campaigns; Orchestrated campaigns have their own Orchestrated Campaigns tab.

**FAQ:**

* **Where do I define custom metadata fields?** Add them to a custom field group in the schema of the entity type (Action campaigns, journeys, or Orchestrated campaigns) where you want to use them, in Adobe Experience Platform under Data Management > Schemas.
* **Can I use the same custom metadata fields for journeys and campaigns?** Yes. Add the same field group to the schemas of the other entity types; reusing the same field group ensures that the same metadata fields are tracked across all your orchestration types.
* **How do I make a custom metadata field required?** Mark the field as required in the Metadata configuration screen, not in the schema. Required fields are displayed with an asterisk in the campaign or journey properties.
* **Can journeys, Action campaigns and Orchestrated campaigns display different custom metadata fields?** Yes. The configuration is independent for each entity type: you can select different fields, in a different order, for each one.
* **When do schema changes appear in the Metadata configuration screen?** Each tab is synchronized with the corresponding schema. It can take a few minutes for schema changes to be displayed.
* **When are custom metadata values recorded?** When a journey, Action campaign or Orchestrated campaign is activated, its metadata values are sent to the corresponding dataset.

**Examples:**

* Business information to track with custom metadata: line of business, promotional region, product line, cost center, or project ID.
* Field group reuse: fields defined for campaigns with the AJO Custom Metadata field group in the AJO Campaign Custom Metadata Schema can be reused in the AJO Journey Custom Metadata Schema and in the AJO Orchestrated Campaign Custom Metadata Schema.

**Related pages:**

* For tags: [tags](/help/using/start/search-filter-categorize.md)
* For the Adobe Experience Platform schemas in which custom metadata fields are defined: [schemas](/help/using/data/get-started-schemas.md)
* For permissions: [Learn more about permissions](/help/using/administration/ootb-permissions.md)
* For where to fill in custom metadata fields in an Action campaign: [Action campaign properties](/help/using/campaigns/campaign-properties.md)
* For where to fill in custom metadata fields in a journey: [Journey properties](/help/using/building-journeys/journey-properties.md)
* For where to fill in custom metadata fields in an Orchestrated campaign: [Orchestrated campaign properties](/help/using/orchestrated/create-orchestrated-campaign.md)
* For datasets: [Get Started with datasets](/help/using/data/get-started-datasets.md)

**Personas:**

* **admin:** Can select up to 10 fields per entity type in the Metadata configuration screen, reorder them and mark them as required. Can select different fields, in a different order, for journeys, Action campaigns and Orchestrated campaigns. The page states that the journey or campaign cannot be activated or published if a required field is not filled in. Where: "Select the fields to display".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** In Adobe Experience Platform, browse to Data Management > Schemas and, from the Browse tab, open one of the custom metadata schemas.
* **Success check:** The defined and selected fields appear in the Metadata fields section of the properties of each entity.
* **Previous:** For the Manage schemas permission needed to edit the custom metadata schemas: [Learn more about permissions](/help/using/administration/ootb-permissions.md)
* **Next:** For where to fill in the custom metadata fields in an Action campaign: [Action campaign properties](/help/using/campaigns/campaign-properties.md); For where to fill in the custom metadata fields in a journey: [Journey properties](/help/using/building-journeys/journey-properties.md)

+++

<!-- ai-section-version: 1 | source-hash: eb381c92 -->
