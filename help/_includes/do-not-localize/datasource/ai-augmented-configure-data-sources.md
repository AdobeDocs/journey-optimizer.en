---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to configure a data source and define field groups so that journeys retrieve only the specific data they need.

**Intents:**

* Open the list of data sources from Configurations > Data Sources > Manage in the ADMINISTRATION menu section.
* Add field groups to the built-in data source, or create a new external data source and its field groups.
* Define several field groups for one data source and use their data in journey conditions.
* Check how many journeys use a field group and display the list of those journeys.
* Delete a field from a field group that is used in one or more journeys.

**Glossary:**

* **Data source** *(product-specific)*: The source from which you retrieve the fields of your field groups to use them in a journey. Once configured and saved, it is ready to be used in your journeys.
* **Built-in data source** *(product-specific)*: The data source to which you can add field groups.
* **External data source** *(product-specific)*: A data source that you create, with its associated field groups.
* **Field group** *(product-specific)*: A set of fields that you can retrieve from a data source and use in a journey.
* **Used in** *(product-specific)*: The field that displays the number of journeys that use a field group.
* **View journeys** *(product-specific)*: The button that displays the list of journeys using a field group.

**Guardrails:**

* You can add or remove fields from a field group that is not used in any draft or live journey.
* If the field group is used in one or more draft or live journeys, you can incrementally add new fields from the selected schema, but cannot deselect, remove or modify fields that have already been selected.
* Updates to a field group are not permitted if existing fields of schema already in use by draft or live journeys are modified (for example, changing the data type of a field). This avoids breaking journeys.
* If a field group has no field, it is not displayed in the expression editor.

**Prerequisites and permissions:**

* The data source configuration is always performed by a technical user.

**Terminology:**

* Canonical name: data source.
* Canonical name: field group.
* Do not confuse: "built-in data source" (to which you add field groups) ≠ "external data source" (which you create, with its associated field groups).

**FAQ:**

* **Who configures a data source?** The data source configuration is always performed by a technical user.
* **Can I define more than one field group for a data source?** Yes. For each data source, you can define several field groups.
* **What does the system retrieve when a data source field is used in a journey?** It retrieves all the fields defined for that field group.
* **Can I add fields to a field group that is used in a live journey?** Yes, you can incrementally add new fields from the selected schema, but you cannot deselect, remove or modify fields that have already been selected.
* **How do I delete a field from a field group used in one or more journeys?** Duplicate the field group, remove the fields you no longer want in the duplicate, create new versions of the journeys that use the original field group and select the duplicate in their activities, stop the old versions, then remove the original field group.
* **Why does my field group not appear in the expression editor?** If a field group has no field, it is not displayed in the expression editor.

**Examples:**

* Field group: a field group with the telephone number, the email, the first name and the address of the profile. You can then use this data in your journey to create conditions, for example to send a push notification only if the customer has installed the mobile application, and to send an email if it is empty.
* Field deletion: with a field group named "Field Group A" used in journeys, you duplicate it as "Field Group B", remove the unwanted fields from "Field Group B", switch the activities of new journey versions to "Field Group B", stop the old versions, then remove "Field Group A" as it is not used anymore.

**Best practices:**

* Give a relevant name to your field group (recommended), even though a default name is automatically added: the field group name is visible to other users in Journey Optimizer.
* Select only the fields that you need for your journeys (best practice): this reduces the request latency in your journeys, thus increasing performance. You can easily add more fields in field groups later.

**Personas:**

* **developer:** Can define several field groups for each data source, for example with the telephone number, the email, the first name and the address of the profile. The page states that when a data source field is used in a journey, the system retrieves all the fields defined for that field group. Where: "Define field groups".
* **admin:** Can add or remove fields from a field group that is not used in any draft or live journey. Can delete a field from a field group used in journeys by duplicating it with the Duplicate icon. The page states that fields already selected in a field group used in draft or live journeys cannot be deselected, removed or modified. Where: "Field group lifecycle".

**Onboarding:**

* **Level:** Intermediate, Experienced
* **First minimal step:** In the ADMINISTRATION menu section, select Configurations, then select Manage in the Data Sources section.
* **Success check:** The data source is now configured and ready to be used in your journeys.
* **Next:** To add field groups to the built-in data source: [Adobe Experience Platform data source](/help/using/datasource/adobe-experience-platform-data-source.md); To create a new external data source and its associated field groups: [External data sources](/help/using/datasource/external-data-sources.md)

+++

<!-- ai-section-version: 1 | source-hash: 94ea0058 -->
