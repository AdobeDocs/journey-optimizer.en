---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to configure a data source in Journey Optimizer and define field groups so that journeys retrieve only the specific data they need.

**Intents:**

* Display the list of data sources by selecting Configurations in the ADMINISTRATION menu section, then Manage in the Data Sources section.
* Add field groups to the built-in data source, or create a new external data source and its associated field groups.
* Define several field groups for each data source and give each field group a name.
* Check the number of journeys that use a field group and display the list of these journeys with View journeys.
* Add new fields to a field group that is used in one or more draft or live journeys.
* Delete a field from a field group that is used in one or more journeys, by duplicating the field group.

**Glossary:**

* Field group *(product-specific)*: A set of fields that you can retrieve from a data source and use in a journey. You can define several field groups for each data source.
* Used in *(product-specific)*: The field that displays the number of journeys that use a field group.

**Guardrails:**

* The data source configuration is always performed by a technical user.
* A field group that has no field is not displayed in the expression editor.
* You can add or remove fields from a field group that is not used in any draft or live journey.
* If a field group is used in one or more draft or live journeys, you can incrementally add new fields from the selected schema, but you cannot deselect, remove or modify fields that have already been selected.
* Updates to a field group are not permitted if existing fields of schema already in use by draft or live journeys are modified, for example changing the data type of a field. This avoids breaking journeys.

**FAQ:**

* **Who performs the data source configuration?** The data source configuration is always performed by a technical user.
* **What does the system retrieve when a data source field is used in a journey?** The system retrieves all the fields defined for that field group.
* **Can I add fields to a field group that is used in a draft or live journey?** Yes. You can incrementally add new fields from the selected schema, but you cannot deselect, remove or modify fields that have already been selected.
* **How do I delete a field from a field group that is used in one or more journeys?** Duplicate the field group with the Duplicate icon, remove the fields you no longer want in the duplicate, create new versions of the journeys that use the original field group and select the duplicate in their activities, stop the old versions, then remove the original field group.
* **Is a field group with no field displayed in the expression editor?** No. If a field group has no field, it is not displayed in the expression editor.
* **Where can I see which journeys use a field group?** The number of journeys is displayed in the Used in field, and View journeys displays the list of journeys using the field group.

**Examples:**

* Field group: you can create a field group with the telephone number, the email, the first name and the address of the profile, then use this data in your journey to create conditions.
* Condition in a journey: you can decide to send a push notification only if the customer has installed the mobile application.

**Best practices:**

* Recommendation: give a name to your field group, even though a default name is automatically added. The field group name is visible to other users in Journey Optimizer, and giving a relevant name to field groups is a best practice.
* Best practice: select only the fields that you need for your journeys. This reduces the request latency in your journeys and increases performance. You can add more fields in field groups later.

**Related pages:**

* For more information on the interface: [Navigate the interface](/help/using/start/user-interface.md)
* To add field groups to the built-in data source: [Adobe Experience Platform data source](/help/using/datasource/adobe-experience-platform-data-source.md)
* To create a new external data source: [External data sources](/help/using/datasource/external-data-sources.md)

**Personas:**

* **developer:** Can define several field groups for each data source, each a set of fields that you can retrieve from a data source and use in a journey. Can select only the fields needed for journeys to reduce the request latency and add more fields later. The page states that when a data source field is used in a journey, the system will retrieve all the fields defined for that field group. Where: "Define field groups".
* **admin:** Can display the list of data sources by selecting Configurations in the ADMINISTRATION menu section, then Manage in the Data Sources section. Can add field groups to the built-in data source or create a new external data source and associated field groups. The page states that the data source configuration is always performed by a technical user. Where: "Configure a data source".

**Onboarding:**

* **Level:** Intermediate, Experienced
* **First minimal step:** In the ADMINISTRATION menu section, select Configurations, then select Manage in the Data Sources section.
* **Success check:** After you select Save, the data source is now configured and ready to be used in your journeys.

+++

<!-- ai-section-version: 1 | source-hash: cf1e1103 -->
