---
solution: Journey Optimizer
product: journey optimizer
title: Build your first rule
description: Learn how to create rules for your Orchestrated campaigns
exl-id: 5e956a6a-0b89-4d78-8f16-fe9fceb25674
version: Campaign Orchestration
mini-toc-levels: 1
TQID: https://experienceleague.adobe.com/0uQ81kuezTaU4m83ZP6OiKFpM66ngzHqVKaGQqiFzNE
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: b423a773-0a58-4a77-b65d-3dd4ae6ef841
    internal-label: Campaign Orchestration
  - id: b3538224-471e-4c63-a444-9b19d89ae29c
    internal-label: Activities
topic_v2:
  - id: cc72dcf1-72e1-48cc-b434-e7c27d62d67c
    internal-label: Accessibility
subfeature_v2:
  - id: b5e335a9-0e5f-4dda-8845-c4ac5dca2be4
    internal-label: Orchestration activities
---
# Build your first rule {#build-query}

>[!BEGINSHADEBOX]

**On this page:** Learn how to use the rule builder to create targeted queries for your Orchestrated campaigns by adding conditions from database attributes and expressions, combining them with logical operators, and validating the results.

>[!ENDSHADEBOX]

The main steps to build rules for your Orchestrated campaigns are as follows:

1. **Add conditions** - Create custom conditions to filter your query by building your own condition with attributes from the database and advanced expressions.
1. **Combine conditions** - Arrange the conditions in the canvas using groups and logical operators.
1. **Check and validate the rule** - Check the resulting data of your rule before saving it.

## Add a condition {#conditions}

>[!CONTEXTUALHELP]
>id="ajo_orchestration_querymodeler_customcondition"
>title="Custom condition"
>abstract="Custom conditions are filtering components that allow you to filter your query by building your own condition with attributes from the database and advanced expressions."

To add conditions in your query, follow these steps:

1. Access the rule builder from a **[!UICONTROL Build audience]** activity.

1. Click the **Add condition** button to create a first condition for your query.

    You can also start your query using a predefined filter. To do so, click the **[!UICONTROL Select or save filter]** button and choose **[!UICONTROL Select predefined filter]**. For more details, see [Work with predefined filters](predefined-filters.md).

    ![Add condition button in the rule builder of the Edit audience screen](assets/rule-builder-add.png)

1. Identify the attribute from the dabatase to use as criteria for your condition. The "i" icon next to an attribute provides information on the table where it is store and its data type.

    ![Select attribute dialog with the attributes of the Recipients table](assets/rule-builder-select-attribute.png)

    >[!NOTE]
    >
    >The **Edit expression** button allows you to use the expression editor to manually define an expression using fields from the database and helper functions. [Learn how to edit expressions](../orchestrated/edit-expressions.md)

1. Click the ![More actions](assets/do-not-localize/rule-builder-icon-more.svg) button next to an attribute to access these addititional options:

    +++ Distribution of values

    Distribution of values allows you to identify how values are used within the database. It is helpful for understanding the available values, their counts, and percentages. It also helps avoid issues such as inconsistent capitalization or spelling when building queries or creating expressions.

    For attributes with a large number of values, the tool displays only the first twenty. In such cases, a **[!UICONTROL Partial load]** notification appears to indicate this limitation. You can apply advanced filters to refine the displayed results and focus on specific values or subsets of data.

    To build your condition faster, select a value and click **[!UICONTROL Select attribute and value]** to populate the attribute and value in the current condition.

    You can also copy a value on your clipboard using the ![Copy value](assets/do-not-localize/activity-copy.svg) icon, for example to paste it into the expression editor.

    ![Distribution of values dialog for the Product attribute](assets/rule-builder-distribution-values.png)

    +++

    +++ Add to favorites

    Adding attributes to your favorites menu provides quick access to your most frequency used attributes. You can add up to 20 attributes to favorites. Favorite and recent attributes are associated with each user within an organization, ensuring accessibility across different machines and providing a seamless experience across devices.

    To access attributes you have favorited, use the **[!UICONTROL Favorites and recents]** menu. Favorite attributes appear first, followed by recently used ones, making it easy to locate the required attributes. To remove an attribute from favorites, select the star icon again.

    ![Favorites and recents list in the Select attribute dialog](assets/rule-builder-favorites.png)

    +++

1. Click **[!UICONTROL Confirm]** to add the selected attribute to your condition.

1. A properties pane displays, where you can configure the desired value for the attribute.

    ![Custom condition properties pane in the rule builder](assets/rule-builder-condition.png)

1. Select the **[!UICONTROL Operator]** to apply from the drop-down list. Various operators are available for use. Operators available in the drop-down list depend on the attribute's data type.

   +++List of available operators

    |Operator|Purpose|Example|
    |---|---|---|
    |Equal to|Returns a result identical to the data entered in the second Value column.|Last name (@lastName) equal to 'Jones' will return only recipients whose last name is Jones.|
    |Not equal to|Returns all values not identical to the value entered.|Language (@language) not equal to 'English'.|
    |Greater than|Returns a value greater than the value entered.|Age (@age) greater than 50 will return all values greater than '50', such as '51', '52'.|
    |Less than|Returns a value smaller than the value entered.|Creation date (@created) before 'DaysAgo(100)' will return all recipients created less than 100 days ago.|
    |Greater than or equal to|Returns all values equal to or greater than the value entered.|Age (@age) greater than or equal to '30' will return all recipients aged 30 or more.|
    |Less than or equal to|Returns all values equal to or lower than the value entered.|Age (@age) less than or equal to '60' will return all recipients aged 60 or less.|
    |Included in|Returns results included in the values indicated. These values must be separated by a comma.|Birth date (@birthDate) is included in '12/10/1979,12/10/1984' will return the recipients born between these dates.|
    |Not in|Works like the Is included in operator. Here, recipients are excluded based on the values entered.|Birth date (@birthDate) is not included in '12/10/1979,12/10/1984'. Recipients born within these dates will not be returned.|
    |Is empty|Returns results matching an empty value in the second Value column.|Mobile (@mobilePhone) is empty returns all recipients who do not have a mobile number.|
    |Is not empty|Works in reverse to the Is empty operator. It is not necessary to enter data in the second Value column.|Email (@email) is not empty.|
    |Starts with|Returns results starting with the value entered.|Account # (@account) starts with '32010'.|
    |Does not start with|Returns results not starting with the value entered.|Account # (@account) does not start with '20'.|
    |Contains|Returns results containing at least the value entered.|Email domain (@domain) contains 'mail' will return all domain names that contain 'mail', such as 'gmail.com'.|
    |Does not contain|Returns results not containing the value entered.|Email domain (@domain) does not contain 'vo'. Domain names containing 'vo', such as 'voila.fr', will not appear in the results.|
    |Like|Similar to the Contains operator, it lets you insert a % wildcard character in the value.|Last name (@lastName) like 'Jon%s'. The wildcard character acts as a "joker" to find names like "Jones".|
    |Not like|Similar to the Contains operator, it lets you insert a % wildcard character in the value.|Last name (@lastName) not like 'Smi%h'. Recipients whose last name is 'Smith' will not be returned.|

    +++

1. In the **Value** field, define the expected value. You can also use the expression editor to manually define an expression using fields from the database and helper functions. To do this, click the ![Expression editor](assets/do-not-localize/rule-builder-icon-editor.svg) icon. [Learn how to edit expressions](../orchestrated/edit-expressions.md)

    For date-type attributes, predefined values are available using the **[!UICONTROL Presets]** option.

    +++See example
    
    ![Presets option for a date attribute in the Custom condition pane](assets/rule-builder-attribute-preset.png) 

    +++

## Custom conditions on linked tables (1-1 and 1-N links){#links}

Custom conditions allows you to query tables linked to the table currently used by your rule. This includes tables with a 1-1 cardinality link, or collection tables (1-N link).

### 1-1 link

For a **1-1 link**, navigate to the linked table, select the desired attribute and define the expected value.

You can also directly select a table link in the **Value** picker and confirm. In that case, values available for the selected table need to be selected using a dedicated picker, as shown in the example below.

+++Query example

Here, the query is targeting brands whose label is "running". 

1. Navigate inside the **Brand** table and select the **Label** attribute.

    ![Label attribute of the Brand table in the Select attribute dialog](assets/rule-builder-1-1-attribute.png)

1. Define the expected value for the attribute.

    ![Value field in the Custom condition pane for the label attribute](assets/rule-builder-1-1-attribute-value.png)

Here is a query sample where a table link has been selected directly. Available values for this table must be selected from a dedicated picker.

![Value picker button for the Brand table link in the Custom condition pane](assets/rule-builder-1-1-attribute-table.png)

+++ 

### 1-N link

For a **1-N link**, you can define conditions in two ways:

* **Select the collection itself**, such as **[!UICONTROL Purchases]**. This creates an **[!UICONTROL exists such as]** condition where you can add sub-conditions.

    +++Query example

    Here, the query is targeting recipients who made purchases related to the Brewmsaster product, for more than 100$.

    1. Select the **Purchases** table and confirm.

    1. Clic **[!UICONTROL Add condition]** to define the sub-conditions to apply to the selected table.

        ![Purchases table condition with the Exist such as operator](assets/rule-builder-1-n-purchase.png)

    1. Add sub-conditions to suit your needs.

        ![Sub-conditions added to the Purchases table condition](assets/rule-builder-1-n-collection.png)

    +++

* **Select an attribute from the collection** - Browse into the collection and select an attribute, such as **[!UICONTROL Price]**.

    Journey Optimizer provides three options for defining the condition.

    ![Collection condition options in the Custom condition pane](assets/rule-builder-collection.png)

    * **Default**: The recommended option for most use cases. It automatically creates an `exists such as` condition for the collection. This is equivalent to selecting the collection directly with the method described above and produces the same result. For example, selecting the **[!UICONTROL Price]** attribute from **[!UICONTROL Purchases]** creates a **[!UICONTROL Purchases exists such as]** condition. You can then set the operator and value, such as **[!UICONTROL equal to]** `0`.

    * **Aggregate**: Applies an aggregate function to the selected collection attribute. For example, select **[!UICONTROL Count]** to create a condition such as **[!UICONTROL Count(Price) equal to 0]**. You can use the additional condition to refine the records included in the aggregation.

    * **Advanced**: Uses a direct join to the collection element. The selected attribute is evaluated directly, for example **[!UICONTROL Price (purchases/@price)]**. Use this option for a single condition on the collection element.

    The **Default** option is selected by default. Use **Aggregate** when you need to count or aggregate collection records, or **Advanced** when you need a direct join to one collection attribute.

## Combine conditions using operators {#operators}

Each time you add a new condition in your rule, it is automatically linked to the existing condition by an **AND** operator. This means that results from the two conditions are combined.

To change the operator between conditions, click on it, and select the desired operator.

![Example of a query](assets/rule-builder-change-operator.png)

Available operators are:

* **AND (Intersection)**: Combines results matching all the filtering components in the outbound transitions. 
* **OR (Union)**: Includes results matching at least one of the filtering components in the outbound transitions.
* **EXCEPT (Exclusion)**: Excludes results matching all the filtering components in the outbound transition. 

## Manipulate conditions {#manipulate}

The rule buidler canvas toolbar provides options to easily manipulate the conditions within your rule:

| Toolbar icon | Description |
|--- |--- |
|![Move up selection icon](assets/do-not-localize/rule-builder-icon-up.svg) | Move the component up a row. |
|![Move down selection icon](assets/do-not-localize/rule-builder-icon-down.svg) | Move the component down a row. |
|![Group selection icon](assets/do-not-localize/rule-builder-icon-group.svg) | Put two components in a group. |
|![Ungroup selection icon](assets/do-not-localize/rule-builder-icon-ungroup.svg) | Separate the components of a single group. |
|![Expand all icon](assets/do-not-localize/rule-builder-icon-expand.svg) | Expand all the groups. |
|![Collapse all icon](assets/do-not-localize/rule-builder-icon-collapse.svg) | Collapse all the groups. |
|![Remove all icon](assets/do-not-localize/rule-builder-icon-delete.svg) | Remove all groups and components. |

Depending on your needs, you may need to create intermediate groups of components by grouping components into a same group and linking them together. 

* To group two existing conditions, select one of the two conditions and click the ![Move up selection icon](assets/do-not-localize/rule-builder-icon-up.svg) or ![Move down selection icon](assets/do-not-localize/rule-builder-icon-down.svg) button to group it with the condition above or below.

* To group an existing condition with a new one, select the condition, click the ![More actions](assets/do-not-localize/rule-builder-icon-more.svg) button and select **[!UICONTROL Add group]**. Select the new attribute to add to the group then confirm.

    ![More actions menu with the Add group option in the rule builder](assets/rule-builder-edit-groups.png)

In the example below, we have created an intermediate group to target customers who purchased either the BrewMaster or VanillaVelvet product.

![Rule builder with an intermediate group targeting either of two products](assets/rule-builder-groups.png)

## Check and validate your query

>[!CONTEXTUALHELP]
>id="ajo_orchestration_querymodeler_ruleproperties"
>title="Rule properties"
>abstract="Once you've built your query in the canvas, you can check it using the **Rule properties** pane located on the right hand side.<br/>This pane allows you to display the resulting data, to retrieve an SQL code version of the query, and check the number of targeted records.<br/>Use the **Select or save filter** button to save your query as a predefined filter, or replace the canvas content with an existing filter."

Once you've built your query in the canvas, you can check it using the **Rule properties** pane. Available operations are:

* **View results:** Displays the data resulting from your query.
* **Code view**: Displays a code-based version of the query in SQL.
* **Calculate**: Updates and displays the number of records targeted by your rule.
* **Select or save filter**: Choose an existing predefined filter to use in the canvas, or save your query as a predefined filter for future reuse. If the filter includes parameters, provide values before applying it. For details, see [Work with predefined filters](predefined-filters.md).

<br/>

When your rule is ready, click the **[!UICONTROL Confirm]** button in the to save it.

>[!IMPORTANT]
>
>Selecting a predefined filter from the Rule properties pane replaces the rule that has been built in the canvas with the selected filter.

{{$include /help/_includes/do-not-localize/orchestrated/ai-augmented-build-query.md}}
