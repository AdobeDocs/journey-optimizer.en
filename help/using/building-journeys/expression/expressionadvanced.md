---
solution: Journey Optimizer
product: journey optimizer
title: Work with the advanced expression editor
description: Learn how to build advanced expressions
feature: Journeys
role: Developer
level: Experienced
keywords: expression editor, data, journey
exl-id: 9ea6cc3a-6a1b-4e8f-82ff-f8b1812617d7
version: Journey Orchestration
TQID: https://experienceleague.adobe.com/8RsF-CRRrsLiCzwsaqfJQnWcyy6frmKkdSJBKnIhGgE
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: b3538224-471e-4c63-a444-9b19d89ae29c
    internal-label: Activities
  - id: d998adac-2f81-400b-a669-d07bb196e4eb
    internal-label: Journeys
  - id: fda7be7c-b81e-42c0-95a9-616e5b893c03
    internal-label: Build expressions
subfeature_v2:
  - id: ac5d9310-7772-40fb-9d78-864562e1bfd6
    internal-label: Operators
  - id: e51e8901-97d9-4f7d-a835-503025a90e32
    internal-label: Advanced expression editor
  - id: fa683eda-48de-4558-af32-2673edcd44fe
    internal-label: Events
role_v2:
  - id: ff6a42d2-313e-452e-93a6-792e4fad9ff8
    internal-label: Developer
topic_v2:
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
---
# Work with the advanced expression editor {#about-the-advanced-expression-editor}

>[!CONTEXTUALHELP]
>id="ajo_journey_expression_advanced"
>title="About the advanced expression editor"
>abstract="The advanced expression editor builds advanced expressions in various screens of the interface. For example, you can build expressions when configuring and using journeys, and when defining a data source condition."

Use the Journey advanced expression editor to build advanced expressions in various screens of the interface. For example, you can build expressions when configuring and using journeys, and when defining a data source condition.

It is also available every time you need to define action parameters that require specific data manipulations. You can leverage data coming from the events or additional information retrieved from the data source. In a journey, the displayed list of event fields is contextual and varies according to the event(s) added in the journey.

![Advanced expression editor with a sample condition](../assets/journey65.png)


The advanced expression editor offers a set of built-in functions and operators to let you manipulate values and define an expression that fits specifically your needs. The advanced expression editor also allows you to define the values of the external data source parameter, manipulate map fields and collections.

>[!NOTE]
>
>The functions and capabilities available in the Journey advanced expression editor differ from the ones available in the [personalization editor](../../personalization/functions/functions.md).  

## Access the advanced expression editor {#accessing-the-advanced-expression-editor}

The advanced expression editor can be used to:

* create [advanced conditions](../conditions.md#data_source_condition) on data sources and event information
* define custom [wait activities](../wait-activity.md#custom)
* define action parameters mapping

When possible, you can switch between the two modes using the **[!UICONTROL Advanced mode]** / **[!UICONTROL Simple mode]** button. The simple mode is described [here](../conditions.md#about_condition).

>[!NOTE]
>
>* Conditions can be defined in the simple or advanced expression editor. They always return a boolean type.  
>
>* Actions parameters can be defined by selecting fields or via the advanced expression editor. They return a specific data type according to their expression.  

You can access the advanced expression editor in different ways:

* When you create a data source condition, you can access the advanced editor by clicking on **[!UICONTROL Advanced mode]**.

    ![Advanced mode button at the bottom of the simple expression editor](../assets/journeyuc2_33.png)

* When you create a custom timer, the advanced editor will be directly displayed.
* When you map action parameter, click on **[!UICONTROL Advanced mode]**.

>[!NOTE]
>
>To generate Journey expressions using natural language prompts, use **[Generate expressions with AI](generate-expression.md)** (**public beta**) via the AI control inside the advanced editor.

## Discover the interface {#discovering-the-interface}

This screen allows you to manually write your expression.

![Advanced expression editor for writing an expression manually](../assets/journey70.png)

On the left part of the screen are displayed available fields and functions:

* **[!UICONTROL Events]**: choose one of the fields received from the inbound event. The displayed list of event fields is contextual and varies according to the event(s) added in the journey. [Read more](../../event/about-events.md)

    >[!CAUTION]
    >
    >Creating expressions using experience events is not supported. Alternative approaches and best practices for creating expressions/logic with experience events are referenced [here](../../building-journeys/exp-event-lookup.md)    

* **[!UICONTROL Audiences]**: if you have dropped an **[!UICONTROL Audience qualification]** event, choose the audience you want to use in your expression. [Read more](../conditions.md#using-a-segment)
* **[!UICONTROL Data Sources]**: choose from the list of fields available from your data sources' field groups. [Read more](../../datasource/about-data-sources.md)
* **[!UICONTROL Journey properties]**: this section regroups the technical fields related to the journey for a given profile. [Read more](journey-properties.md)
* **[!UICONTROL Functions]**: choose from the a list of built-in functions that allow to carry out complex filtering. Functions are organized by categories. [Read more](functions.md)

![Advanced expression editor with a sample condition](../assets/journey65.png)

An autocompletion mechanism displays contextual suggestions.

![Autocompletion suggestions in the advanced expression editor](../assets/journey68.png)

A syntax validation mechanism checks the integrity of your code. Errors are displayed on top of the editor.

![Syntax error message at the top of the advanced expression editor](../assets/journey69.png)


>[!TIP]
>
>When creating conditions in the advanced expression editor, ensure that your expressions do not contain hidden or non-printable characters. Additionally, use single-line expressions to avoid parsing errors.


**Need for parameters when building conditions with the advanced expression editor**

If you select a field from an external data source requiring a parameter to be called (see [this page](../../datasource/external-data-sources.md)), a new tab appears on the right to let you specify this parameter. The parameter value can come from the events positioned in the journey or the Experience Platform data source (and not from other external data sources). For example, in a weather-related data source, a frequently used parameter will be "city". As a result, you must select where you want to get this city parameter. Functions can also be applied to parameters to perform format changes or concatenations.

![Parameter tab on the right side of the advanced expression editor](../assets/journeyuc2_19.png)

For more complex use cases, if you want to include the parameters of the data source in the main expression, you can define their values using the "params" keyword. See [this page](../expression/field-references.md).

{{$include /help/_includes/do-not-localize/building-journeys/ai-augmented-expression-expressionadvanced.md}}
