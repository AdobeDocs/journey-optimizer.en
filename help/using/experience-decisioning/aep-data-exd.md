---
solution: Journey Optimizer
product: journey optimizer
title: Use Adobe Experience Platform data for decisioning
description: Learn how to use Adobe Experience Platform data for decisioning.
badge: label="Limited Availability" type="Informative"
feature: Personalization, Rules, Decisioning
topic: Personalization
role: Developer
level: Intermediate
keywords: expression, editor
exl-id: 46d868b3-01d2-49fa-852b-8c2e2f54292f
version: Journey Orchestration
TQID: 'https://experienceleague.adobe.com/PpKizv9cq9CzZkYL1CpTXgYJk8T3o4HRWLlncAmgqg8'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: a4cb03e1-327e-499d-9de8-e0c0db8a63a2
    internal-label: Decision capabilities
  - id: a984631b-2bae-4860-9b15-69c41a799dcb
    internal-label: APIs and SDKs
  - id: e27fbada-1278-56f5-ac8f-e77b392cb15b
    internal-label: Personalization
  - id: 736fce34-6237-51e6-acd3-371abb174feb
    internal-label: Rules
subfeature_v2:
  - id: a7a194a0-75e2-4913-8a83-14714fbf68e6
    internal-label: Decisioning API
  - id: eb547372-2a95-4d13-b0fd-f720c9895880
    internal-label: Edge Decisioning
role_v2:
  - id: ff6a42d2-313e-452e-93a6-792e4fad9ff8
    internal-label: Developer
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
topic_v2:
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
---
# Use Adobe Experience Platform data for Decisioning {#aep-data}

>[!BEGINSHADEBOX]

**On this page:** Use Adobe Experience Platform dataset attributes in your decision rules, ranking formulas, and capping rules so you can enrich decision logic with dynamic, external data that changes frequently, such as inventory or pricing.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_exd_catalogs_dataset"
>title="Dataset lookup"
>abstract="In order to use attributes from Adobe Experience Platform for decisioning, you need to create a mapping to define how the Adobe Experience Platform dataset joins with data in [!DNL Journey Optimizer]."

>[!CONTEXTUALHELP]
>id="ajo_exd_catalogs_dataset_create"
>title="Dataset lookup"
>abstract="Select the dataset with the attributes you need among all Adobe Experience Platform datasets that have been enabled for lookup, then select a mapping key (e.g., flight number or customer ID) that exists in both the decision item attributes and the dataset."

>[!CONTEXTUALHELP]
>id="ajo_exd_rules_dataset_lookup"
>title="Dataset Lookup"
>abstract="Select the Adobe Experience Platform dataset with the attributes you need. If the dataset does not display in the list, make sure you have enabled it for lookup and you have created a dataset lookup mapping."

>[!CONTEXTUALHELP]
>id="ajo_exd_formula_dataset_lookup"
>title="Dataset Lookup"
>abstract="Use [!DNL Adobe Experience Platform] datasets attributes to dynamically adjust the ranking logic to reflect real-world conditions. Click **[!UICONTROL Add dataset]** to select the Adobe Experience Platform dataset with the attributes you need. If the dataset does not display in the list, make sure you have enabled it for lookup and you have created a dataset lookup mapping."

>[!CONTEXTUALHELP]
>id="ajo_exd_item_capping_dataset"
>title="Add dataset"
>abstract="Use [!DNL Adobe Experience Platform] datasets attributes to define capping criteria based on dynamic, external attributes. Click **[!UICONTROL Add dataset]** to select the dataset with the attributes you need. If the dataset does not display in the list, make sure you have enabled it for lookup and you have created a dataset lookup mapping."

[!DNL Journey Optimizer] allows you to leverage data from [!DNL Adobe Experience Platform] for Decisioning. This allows you to extend the definition of your decision attributes to additional data in datasets for bulk updates that change periodically without having to manually update the attributes one at a time. For example, availability, wait times, etc.

>[!AVAILABILITY]
>
>This feature is currently available to all customers as a limited availability release.

## Guardrails & limitations {#guardrails}

* **Supported channels** - Dataset lookup with Decisioning works for all channels where Decisioning is available: code-based experience (inbound), Email, Push, Mobile message, and the content decision node in journeys.
* **Attribute usage** - The dataset lookup functionality for decisioning extends decision item definitions with additional attributes — it does not extend attributes to profiles.
* **Lookup limits**: [!DNL Journey Optimizer] supports up to 1,000 lookups per single decision policy.

## Prerequisites

### Enable datasets for lookup

Before starting, datasets needed for decisioning must first be enabled for lookup. Follow the steps detailed in this section: [Use Adobe Experience Platform data](../data/lookup-aep-data.md).

### Create mappings

In order to use attributes from Adobe Experience Platform for decisioning, you need to create a mapping to define how the Adobe Experience Platform dataset joins with data in [!DNL Journey Optimizer]. To do so, follow these steps: 

1. Navigate to **[!UICONTROL Catalogs]** / **[!UICONTROL Dataset lookup]** then click **[!UICONTROL Create]**.

    ![Dataset lookup page under Catalogs with a Create button and a list of mappings showing Name, Map Key, Start date and Modified columns.](assets/exd-lookup-mapping.png)

1. Configure the mapping: 

    1. Click **[!UICONTROL Select dataset]** to display all Adobe Experience Platform datasets that have been enabled for lookup. Select the dataset with the attributes you need.

    1. Click **[!UICONTROL Select key]** to choose a joining key (e.g., flight number or customer ID) that exists in both the decision item attributes and the dataset.

    ![Create dataset lookup page with a Dataset field and Select dataset button, a Mapping key field and Select key button, and Cancel and Save buttons.](assets/exd-lookup-mapping-create.png)

1. Click **[!UICONTROL Save]**.

## Leverage Adobe Experience Platform data {#leverage-aep-data}

Once a dataset is enabled for lookup and mappings have been created, you can use the data to enrich your decision logic with external data. This is especially useful for attributes that frequently change, such as product availability, or real-time pricing.

Attributes from Adobe Experience Platform datasets can be used in two parts of decision logic:

* **Decision rules**: Define whether a decision item is eligible to be shown.
* **Ranking formulas**: Prioritize decision items based on external data.
* **Capping rules**: Use external data to calculate the threshold for capping rules.

The next sections explain how to use Adobe Experience Platform data in these contexts.

### Decision rules {#rules}

Using Adobe Experience Platform data in decision rules allows you to define eligibility criteria based on dynamic, external attributes, ensuring decision items are only shown when relevant.

For example, let us say an online retailer wants to promote product recommendations based on local store inventory. A product should only be eligible for recommendation if it is in stock at the nearest location. A dataset containing daily inventory updates is uploaded to Adobe Experience Platform. The rule logic checks if the `inventory_count` for a given product is greater than 0 for the customer's preferred store. If so, the decision item is eligible.

To use Adobe Experience Platform data in decision rules, follow these steps:

1. Go to **[!UICONTROL Strategy setup]** / **[!UICONTROL Decision rules]** menu and select **[!UICONTROL Create rule with dataset]**.

    ![Decision rules page under Strategy setup with the cursor on the Create rule with dataset button, next to the blue Create rule button.](assets/exd-lookup-rule.png)

1. Click **[!UICONTROL Add dataset]** then select the dataset with the attributes you need.
    
    ![Create rule dialog with a dataset selected in the Dataset drop-down, an Add dataset button, and Cancel and Continue buttons.](assets/exd-lookup-select-dataset.png)

1. Click **[!UICONTROL Continue]**. You can now access the dataset attributes in the **[!UICONTROL Dataset Lookup]** menu and use them in your rule conditions. [Learn how to create a decision rule](../experience-decisioning/rules.md#create)

    ![Create rule page with the Dataset Lookup folder highlighted in the Browse attributes list, below XDM Individual Profile and Decision Items.](assets/exd-lookup-menu.png)

### Ranking formulas {#ranking-formulas}

Ranking formulas define the priority of decision items. By using [!DNL Adobe Experience Platform] dataset attributes, you can dynamically adjust the ranking logic to reflect real-world conditions.

For example, let us say an airline uses a ranking formula to prioritize upgrade offers. If a customer has a high loyalty tier and current seat availability is low (based on a dataset updated hourly), they are given higher priority. The dataset includes fields like `flight_number`, `available_seats`, and `loyalty_score`.

To use Adobe Experience Platform data in ranking formulas, follow these steps:

1. Create or edit a ranking formula.

1. In the **[!UICONTROL Dataset lookup]** section, click **[!UICONTROL Add dataset]**. 

1. Select the appropriate dataset.

    ![Ranking formula details page with the Dataset lookup section highlighted, showing a selected dataset in the Dataset drop-down and an Add dataset button.](assets/exd-lookup-formula-dataset.png)

    >[!NOTE]
    >
    >If the dataset you are looking for does not display in the list, make sure you have enabled it for lookup and you have created a dataset lookup mapping. For more details, refer to the [Prerequisites](#prerequisites) section.

1. Use the dataset fields to build your ranking formula as usual. [Learn how to create a ranking formula](ranking/ranking-formulas.md#create-ranking-formula)

    ![Select an attribute dialog with a dataset selected next to Decision attribute, listing its fields item_id, inventory and price.](assets/exd-lookup-formula-criteria.png)

### Capping rules {#capping-rules}

Capping rules are used as constraints to define the maximum number of times a decision item can be presented. Using Adobe Experience Platform data in capping rules allows you to define capping criteria based on dynamic, external attributes. This is done by using an expression in your capping rule to calculate the desired capping threshold.

For example, a retailer may want to cap an offer based on real-time product inventory. Instead of setting a fixed threshold of 500, they use an expression referencing the `inventory_count` field from an Adobe Experience Platform dataset. If the dataset shows that 275 items remain in stock, the offer will only be delivered up to that number.

>[!NOTE]
>
>Capping rule **expressions** are currently available as a Limited Availability capability to all users, and are supported only for the **[!UICONTROL In total]** capping type.

To use Adobe Experience Platform data in capping rules expressions, follow these steps:

1. Create or edit a decision item.

1. When defining the item eligibility, click **[!UICONTROL Add dataset]** and select the appropriate dataset.

    ![Capping section of a decision item with a dataset selected in the Dataset drop-down and an Add dataset button below it.](assets/exd-lookup-capping.png)

    >[!NOTE]
    >
    >If the dataset you are looking for does not display in the list, make sure you have enabled it for lookup and you have created a dataset lookup mapping. For more details, refer to the [Prerequisites](#prerequisites) section.

1. Select the **[!UICONTROL In total]** capping type then enable the **[!UICONTROL Expression]** option.

    ![Capping rule form with In total selected and the Expression toggle highlighted, showing an empty expression field with an edit pencil.](assets/exd-lookup-capping-expression.png)

    >[!NOTE]
    >
    >If the dataset you are looking for does not display in the list, make sure you have enabled it for lookup and you have created a dataset lookup mapping. For more details, refer to the [Prerequisites](#prerequisites) section.

1. Edit the expression and use the dataset fields to build your expression.

    ![Select an attribute dialog over the Capping section, with a dataset selected next to Decision attribute and its fields item_id, inventory and price.](assets/exd-lookup-capping-attribute.png)

1. Complete the configuration of your capping and rule decision item as usual. [Learn how to set capping rules](../experience-decisioning/items.md#capping)

{{$include /help/_includes/do-not-localize/experience-decisioning/ai-augmented-aep-data-exd.md}}
