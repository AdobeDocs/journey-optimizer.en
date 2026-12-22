---
solution: Journey Optimizer
product: journey optimizer
title: Work with predefined filters
description: Learn how to save, apply, and manage predefined filters in orchestrated campaigns
version: Campaign Orchestration
exl-id: fc508eb7-5b7a-4736-967b-523639eeb096
TQID: https://experienceleague.adobe.com/6awSMB2-cIw-gbUxluLDuCdOLkLKho7QGSR7QHtOshA
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: b423a773-0a58-4a77-b65d-3dd4ae6ef841
    internal-label: Campaign Orchestration
  - id: b3538224-471e-4c63-a444-9b19d89ae29c
    internal-label: Activities
subfeature_v2:
  - id: b5e335a9-0e5f-4dda-8845-c4ac5dca2be4
    internal-label: Orchestration activities
---
# Work with predefined filters {#predefined-filters}

>[!BEGINSHADEBOX]

**On this page:** Learn how to create, apply, share, and manage predefined filters to reuse saved queries in the rule builder for Orchestrated campaigns.

>[!ENDSHADEBOX]

Predefined filters are saved rules that you can reuse in the rule builder. Use them to avoid rebuilding common queries and to standardize targeting logic across orchestrated campaigns.

You can mark predefined filters as favorites, share them with other users, and add parameters so selected fields can be edited when the filter is applied.

## Create a predefined filter {#create}

Save a custom filter from the rule builder to make it available for future use. Follow these steps:

1. Open the rule builder and define your filtering conditions. [Learn how to build a rule](../orchestrated/build-query.md)

1. Optional: To make certain fields editable when using the filter, select the field and toggle on **[!UICONTROL Set as parameter]**. When you apply the filter, only these fields can be edited.

    ![Set as parameter toggle in the Custom condition pane of the rule builder](assets/predefined-filter-parameter-enable.png)

1. To save the filter, click **[!UICONTROL Select or save filter]**, and select **[!UICONTROL Save as filter]**.

    ![Save as filter option in the Select or save filter menu](assets/predefined-filter-save.png)

1. Enter a label and a description for the filter, then click **[!UICONTROL Save]**.

    * To save the filter as a favorite, toggle on the **[!UICONTROL Favorite filter]** option. Learn more in [this section](#fav-filter).
    * To make the filter accessible to other users, enable the **[!UICONTROL Shared filter]** option. Learn more in [this section](#share-filter).

    ![Save filter dialog to create a new predefined filter](assets/predefined-filter-save-name.png)

Your custom filter is now available in the **Predefined Filters** list.

## Use a predefined filter in a rule {#apply}

Predefined filters are available when defining queries in the rule builder.

1. In the **[!UICONTROL Rule properties]** pane, click **[!UICONTROL Select or save filter]**.

1. Choose **[!UICONTROL Select predefined filter]** and select a filter. You can also directly select a predefined filter from the list if it has been added to favorites.

    ![Select or save filter menu with the Favorite filters list in the rule builder](assets/predefined-filter-apply.png)

    >[!IMPORTANT]
    >
    >Selecting a predefined filter replaces the rule that has been built in the canvas with the selected filter.

1. The filter opens in the canvas. Continue editing the condition as needed.

    ![Conditions of the selected predefined filter opened in the rule builder canvas](assets/predefined-filter-added.png)

    If the filter you selected includes parameters, only the fields marked as parameters can be edited. They display in the pane next to the **[!UICONTROL Rule properties]** pane.

    ![Parameter pane of a predefined filter next to the Rule properties pane](assets/predefined-filter-parameter-apply.png)

    To edit the predefined filter itself, click the ![ellipsis button](assets/do-not-localize/rule-builder-icon-more.svg) button and select **[!UICONTROL Switch to rule edition]**. All changes apply only to the current rule you are building. The predefined filter is not modified.

    ![Switch to rule edition option in the more actions menu of a predefined filter](assets/predefined-filter-parameter-edit.png)

## Save a filter as a favorite {#fav-filter}

When creating a predefined filter, enable the **[!UICONTROL Favorite filter]** option to see this predefined filter in your favorites.

When a filter is saved as a favorite, it appears in the **[!UICONTROL Favorite filters]** section of the filter list, as shown below:

![Favorite filters section](assets/predefined-filter-favorites.png)

## Share a predefined filter {#share-filter}

By default, predefined filters you create are private and visible only to you. To make a filter accessible to other operators in your organization, enable the **[!UICONTROL Shared filter]** option.

![Shared filter option](assets/predefined-filter-shared.png)

Shared filters appear in the predefined filter list for all users, allowing them to use these filters in their own rules.

## Manage predefined filters {#manage-predefined-filter}

To edit or delete predefined filters, follow these steps:

1. Open the predefined filter list using the **[!UICONTROL Select or save filter]** button in the rule build.

1. Select the ![ellipsis button](assets/do-not-localize/rule-builder-icon-more.svg) button next to a filter and choose the desired action.

![Actions menu of a filter in the Select predefined filter dialog](assets/predefined-filters-edit.png)

{{$include /help/_includes/do-not-localize/orchestrated/ai-augmented-predefined-filters.md}}
