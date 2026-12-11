---
title: Ranking formulas
description: Learn how to create formulas to rank offers
feature: Ranking, Decisioning
topic: Integrations
role: User
level: Intermediate
exl-id: 35d7488b-e7d8-402f-b337-28a0c869bff0
version: Journey Orchestration
TQID: 'https://experienceleague.adobe.com/WycI0aO1o4KFH1gNieayuhpyNZuoVxL6zhGJBNOht8g'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: a4cb03e1-327e-499d-9de8-e0c0db8a63a2
    internal-label: Decision capabilities
  - id: a984631b-2bae-4860-9b15-69c41a799dcb
    internal-label: APIs and SDKs
  - id: 69102627-e6ba-56f5-ae85-9cc5357f529e
    internal-label: Offers
subfeature_v2:
  - id: a7a194a0-75e2-4913-8a83-14714fbf68e6
    internal-label: Decisioning API
  - id: eb547372-2a95-4d13-b0fd-f720c9895880
    internal-label: Edge Decisioning
  - id: 687cafea-8a14-5656-a74f-20be1c58b419
    internal-label: Ranking
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
topic_v2:
  - id: aa2f3246-cb95-4b30-8899-fdf7d73550cc
    internal-label: Reporting
  - id: cdd65e7e-8839-44a2-bc21-0e03623b5dd1
    internal-label: Optimization
---
# Create ranking formulas {#create-ranking-formulas}

>[!BEGINSHADEBOX]

**On this page:** Create ranking formulas with the AI formula builder that combine AI model scores, offer priorities, profile attributes, and contextual signals, so you can control which offer is presented first and align decisioning with both your business goals and your customers' needs.

>[!ENDSHADEBOX]

**Ranking formulas** allow you to define rules that determine which offer should be presented first, rather than taking into account the priority scores.

To create these rules, the AI formula builder in **[!UICONTROL Adobe Journey Optimizer]** provides greater flexibility and control in how offers are ranked. Instead of relying only on a static offer priority, you can now define custom ranking formulas that combine AI model scores, offer priorities, profile attributes, offer attributes, and contextual signals through a guided interface.

This approach allows you to dynamically adjust offer ranking based on any combination of AI-driven propensity, business value, and real-time context, making it easier to align decisioning with both marketing goals and customer needs. The AI formula builder supports simple or advanced formulas depending on how much control you want to apply.

>[!BEGINSHADEBOX]

![Coworker icon](../../start/assets/coworker-icon.png){width="20"} **Ask Coworker** - If you have access to Coworker, you can also create, explain, simulate, and optimize ranking formulas conversationally using the **Decisioning Rule Workflow** skill.

Try this prompt: *What does this ranking formula actually do?*

[Explore Coworker skills for Decisioning](../experience-decisioning-coworker-skills.md#rules-ranking)

>[!ENDSHADEBOX]

Once a ranking formula has been created, you can assign it to a [selection strategy](../selection-strategies.md). If multiple offers are eligible to be presented when using this selection strategy, the decisioning engine will use the selected formula to calculate which offer to deliver first.

➡️ [Discover this feature in video](#video)

## Guardrails and limitations {#ranking-guardrails}

Before creating ranking formulas, keep the following constraints in mind:

* The AI formula builder does not support [personalized optimization models](personalized-optimization-model.md) that use continuous metrics.
* When an AI model is used in a ranking formula, data are not reflected in the [Conversion rate for Holdout and Model Driven traffic](../../reports/campaign-global-report-cja-code.md#conversion-rate) report.
* The nesting depth in a ranking formula is limited to 30 levels, measured by counting `)` in the PQL string.
* A ranking formula string can be up to 8KB for UTF-8 encoded characters (8,000 ASCII characters or 2,000-4,000 non-ASCII characters).
* Lookback periods are not supported in ranking formulas (for example, experience events from the last month). Attempts to save such formulas trigger an error.
* [AI-powered formula optimization](#optimize) applies only to ranking formulas whose code-based PQL expression is larger than **2 KB** in UTF-8 encoded size; smaller formulas are not analyzed.
* If a formula references a decision item attribute that has no value on an item, the reference resolves to null. A null in an arithmetic expression makes the whole result null, and the item gets a score of zero. Populate the attribute on every item, or handle missing values in the formula, as in the propensity example in [Define criteria using the code editor](#ranking-code-editor).

## Create the ranking formula and set properties {#create-ranking-formula}

>[!CONTEXTUALHELP]
>id="ajo_exd_config_formulas"
>title="Create ranking formulas"
>abstract="Formulas allow you to define rules that will determine which decision item should be presented first, rather than taking into account the items' priority scores. Once a ranking formula has been created, you can assign it to a selection strategy."

To create a ranking formula, follow the steps below.

1. Access the **[!UICONTROL Strategy setup]** menu, then select **[!UICONTROL Ranking formulas]** tab. The list of previously created formulas is displayed.

    ![Ranking formulas page with a search field, a list of formulas showing Name, Description and Modified columns, and the Create formula button at the top right.](../assets/ranking-formulas-list.png)

1. Click **[!UICONTROL Create formula]**.

1. Specify the formula name, and add a description if desired.

    ![Create formula page with the Details section: Name and Description fields, Catalog set to Offers, a Select AI model button, and Switch to code editor, Cancel and Create buttons at the top.](../assets/create-formula.png){width="80%"}

1. Optionally, click **[!UICONTROL Select AI model]** to set the model that will be used as a reference to build your ranking formula.

    Every time you refer to a model score when defining your formula below, the AI model that you selected will be used.

1. Define the conditions that will determine the ranking score for the matching decision items. You can:

    * Fill in the **[!UICONTROL Criteria]** section using the [formula builder](#ranking-select-criteria), and/or
    * Click **[!UICONTROL Switch to code editor]** to define or refine ranking logic with [PQL in the code editor](#ranking-code-editor).

## Use Adobe Experience Platform data {#aep-data}

In the **[!UICONTROL Dataset lookup]** section, you can use data from Adobe Experience Platform to dynamically adjust the ranking logic to reflect real-world conditions.

This is especially useful for attributes that frequently change, such as product availability or real-time pricing. [Learn how to use Adobe Experience Platform data for decisioning](../aep-data-exd.md)

![Dataset lookup section with a dataset chosen in a drop-down list and an Add dataset button below it, followed by the start of the Criteria section with a code editor icon.](../assets/ranking-formula-dataset.png)

## Define criteria

### Define criteria using the formula builder {#ranking-select-criteria}

Define the **criteria** that will determine the ranking score for the matching decision items.

With an intuitive interface, you can fine-tune decisioning by adjusting AI scores (propensity), offer value (priority), contextual levers, and external profile propensities — individually or in combination — to optimize every interaction. <!--Whether you are maximizing revenue, promoting strategic offers, or balancing business goals with real-time context, the formula builder gives you total control in defining ranking strategies.-->

<!--![](../assets/ranking-formula-criteria.png){width="80%"}-->

1. If needed, click **[!UICONTROL Switch to code editor]** to add an expression that uses **PQL syntax** alongside the formula builder. This option complements the user interface fields in the steps below, so you can combine both approaches in the same ranking formula. For more on how to use PQL syntax, refer to the [dedicated documentation](https://experienceleague.adobe.com/docs/experience-platform/segmentation/pql/overview.html). Syntax for decision item attributes and copy-paste examples are provided in the [Use the code editor](#ranking-code-editor) section.

    ![Criteria section of a ranking formula with the cursor on the code editor icon at the top right, above Criterion 1 and its Specify decision items area.](../assets/ranking-formula-code-editor-button.png)

    >[!NOTE]
    >
    >Switching to the code editor adds expression-based input to your criteria and does not remove the other user interface fields.

1. In the **[!UICONTROL Criterion 1]** section, specify the decision items that you want to apply a ranking score to by doing the following:
    * select a [decision item attribute](../items.md#attributes)
    * select a logical operator
    * add a matching condition - you can either type a value, or select a profile attribute or [context data](../context-data.md)

    ![Criterion 1 in the formula builder, with the Specify decision items area highlighted: Select attribute and Select operator drop-downs and an empty value field.](../assets/ranking-formula-criterion-1.png){width="70%"}

1. Optionally, you can specify additional elements to refine the matching conditions for your criteria to be true.

    ![Criterion 1 with an item matching condition on Offer name and the Specify additional conditions (optional) area highlighted, with the cursor on an empty condition row.](../assets/ranking-formula-addtional-conditions.png){width="80%"}

    For example, you defined Criterion 1 such as the *Weather* custom attribute *Equals* the *warm* condition. Additionally, you can add another condition such as if the first condition is met and if the temperature exceeds 75 degrees at the time of the request, then Criterion 1 is true.<!--Add a screenshot with the example-->

1. Create an expression that will assign a ranking score to the decision items that meet the condition defined above. You can reference any of the following:

    * the score that came out of the AI model that you optionally selected in the **[!UICONTROL Details]** section [above](#create-ranking-formula);
    * the decision item's priority, which is a value manually assigned when [creating a decision item](../items.md#attributes); <!--If a profile qualifies for multiple decision items, a higher priority grants the item precedence over others.-->
    * any attribute that might live on the profile, such as any externally derived propensity score;
    * a static value that you can assign in a free format;
    * any combination of all the above.

    ![Create expression to assign a ranking score area highlighted, with the variables menu open next to the field and listing Offer priority score and AI model score.](../assets/ranking-formula-expression.png){width="70%"}

    >[!NOTE]
    >
    >Click the icon next to the field to add predefined variables.

1. Click **[!UICONTROL Add criterion]** to add one or more criteria as many times as needed. The logic is as follows:
    * If the first criterion is true for a given decision item, it takes precedence over the next ones.
    * If not true, the decisioning engine moves on to the second criterion, and so on.

1. In the last field, you can build an expression that will be assigned to all decision items that do not meet the above criteria.

    ![Criteria section with Criterion 1 filled in and the field to create an expression for items that don't meet any of the criteria highlighted at the bottom.](../assets/ranking-formula-criteria-not-met.png){width="70%"}

    +++Ranking formula example

    ![Criterion 1 with the condition Offer region Equals orgUnit.label and the ranking score expression Offer priority + ai model score + 5.](../assets/ranking-formula-example.png){width="80%"}

    If the decision item's region (custom attribute) equals the profile's geographical label (profile attribute), the ranking score expressed here (which is a combination of the decision item priority, the AI model score and a static value) will be applied to all decision items meeting that condition.

    +++

1. When your formula is ready, click **[!UICONTROL Create]**.

You can now access the ranking formula from the list to view its details, and edit or delete it. It is ready to be used in a [selection strategy](../selection-strategies.md) to rank eligible decision items.

### Define criteria using the code editor {#ranking-code-editor}

Use **[!UICONTROL Switch to code editor]** when you want to write or edit ranking logic as a **PQL** expression.

![Create formula page with the cursor on the Switch to code editor button at the top, next to Cancel and the disabled Create button, above the Name and Description fields.](../assets/ranking-formula-switch.png)

>[!NOTE]
>
>This action will prevent you from reverting back to the default builder view for this formula.

You can leverage profile attributes, [context data](../context-data.md), and [decision item attributes](../items.md#attributes).

For example, you want to boost the priority of all offers with the "hot" attribute if the actual weather is hot. To do this, the **contextData.weather=hot** was passed in the decisioning call.

![Formula in code editor mode with Name and Description filled in, Catalog set to Offers, a Select AI model button, and a Code editor section whose Formula field holds a PQL expression using weather context data.](../assets/ranking-formula-code-editor.png){width="80%"}

To leverage attributes related to your decision items in formulas, make sure you follow the correct syntax in your ranking formula's code. Expand each section for more information:

+++Leverage decision items standard attributes

![Diagram of the standard attribute syntax offer._experience.decisioning.decisionitem.offerDisplayName with each part labeled, and a schema tree of Personalized Offer Items - Experience Decisioning on the right.](../assets/formula-attribute.png)

+++

+++Leverage decision items custom attributes

![Diagram of the custom attribute syntax, made of offer, the tenant namespace and the custom attribute name, with an example reference to a Category attribute and the matching schema tree on the right.](../assets/formula-attribute-custom.png)

+++

You can create many different code-based ranking formulas according to your needs. Below are some examples.

+++Boost offers with certain offer attribute based on profile attribute

If the profile lives in the city corresponding to the offer, then double the priority for all offers in that city.

**Ranking formula:**

```
if( offer.characteristics.get("city") = homeAddress.city, offer.rank.priority * 2, offer.rank.priority)
```

+++

+++Boost offers where the end date is less than 24 hours from now

**Ranking formula:**

```
if( offer.selectionConstraint.endDate occurs <= 24 hours after now, offer.rank.priority * 3, offer.rank.priority)
```

+++

+++Boost offers based on the customers propensity to purchase the product being offered

You can boost the score for an offer based on a customer propensity score.

In this example, the instance tenant is *_salesvelocity* and the profile schema contains a range of scores stored in an array:

![Schema tree with an individualScoring array of objects containing a core field group, whose fields are category (String) and propensityScore (Double).](../assets/ranking-example-schema.png)

Given this, for a profile such as:

```
{"_salesvelocity": {"individualScoring": [
                    {"core": {
                            "category":"insurance",
                            "propensityScore": 96.9
                        }},
                    {"core": {
                            "category":"personalLoan",
                            "propensityScore": 45.3
                        }},
                    {"core": {
                            "category":"creditCard",
                            "propensityScore": 78.1
                        }}
                    ]}
}
```

The decision items would contain a custom attribute, *propensityType*, that matches the category from the scores.

Your ranking formula can then set the score of each decision item to equal the customer's *propensityScore* for that *propensityType*. If no score is found, use the static priority set on the decision item.

**Ranking formula:**

```
let score = (select _Individual_Scoring1 from _salesvelocity.individualScoring
             where _Individual_Scoring1.core.category.equals(offer.characteristics.get("propensityType"), false)).head().core.propensityScore
in if(score.isNotNull(), score, offer.rank.priority)
```

+++

+++Boost offers based on a profile's ZIP code and annual income

In this example, the system always tries to show a ZIP-matching offer first, and falls back to a general offer if no match is found, avoiding showing offers meant for other ZIP codes.

``` pql

if( offer._luma.offerDetails.zipCode = _luma.zipCode,luma.annualIncome / 1000 + 10000, if( not offer.luma.offerDetails.zipCode,_luma.annualIncome / 1000, -9999) )

```

What the formula does:

*   If the offer has the same ZIP code as the user, give it a very high score so it gets picked first.
*   If the offer doesn't have a ZIP code at all (it's a general offer), give it a normal score based on the user's income.
*   If the offer has a different ZIP code than the user, give it a very low score so it's not selected.

+++

+++Boost offers based on context data

[!DNL Journey Optimizer] allows you to boost certain offers based on the context data being passed in the call. For example, if the `contextData.weather=hot` is passed, the priority of all offers with `attribute=hot` must be boosted.

>[!NOTE]
>
>For detailed information on how to pass context data<!-- using the **Edge Decisioning** and **Decisioning** APIs-->, refer to [this section](../context-data.md).

Note that when using the **Decisioning** API, the context data is added to the profile element in the request body, such as in the example below:

```
"xdm:profiles": [
{
    "xdm:identityMap": {
        "crmid": [
            {
            "xdm:id": "CRMID1"
            }
        ]
    },
    "xdm:contextData": [
        {
            "@type":"_xdm.context.additionalParameters;version=1",
            "xdm:data":{
                "xdm:weather":"hot"
            }
        }
    ]
    
}],
```

+++

## Simulate your ranking formula {#simulate-ranking-formula}

Before applying a ranking formula to your selection strategy, you can test it with sample or generated data to validate the ranking results and ensure it delivers the expected behavior.

### Access the simulation workspace

1. Open an existing formula or [create a new one](#create-ranking-formula) then click the **[!UICONTROL Simulate formula]** button.

    ![Edit formula page with the cursor on the Simulate formula button at the top, next to Switch to code editor, View usage, Cancel and Save buttons.](../assets/ranking-formula-simulate-button.png)

1. The simulation screen opens with several sections:

    ![Simulate screen with no test variants yet: Generate and Create sample buttons on the left, and the Ranking expression and a Simulation result with no variant selected on the right.](../assets/ranking-formula-simulate-new.png)

    * **Test Variants**: Where you generate or create manual test variants
    * **Ranking expression**: Displays the formula expression for reference
    * **Simulation result**: Shows ranked offers when a variant is selected

### Add test variants

1. Add test variants using one of the following methods:

    * To create a manual sample, select the **[!UICONTROL Create sample]** button then select the offer items you want to use for testing. 
    * To generate test variants using AI, click the **[!UICONTROL Generate]** button.

    >[!NOTE]
    >
    >AI-based test variant generation is available to organizations with access to Adobe AI capabilities.

The Test variants section is automatically populated with the selected items or generated samples. Each variant includes  attributes used in your expression. You can edit the field values directly to simulate different scenarios.

### Populate variants with Adobe Experience Platform test profiles

Once you have created or generated a variant, you can use attributes from existing [Adobe Experience Platform test profile](../../audience/creating-test-profiles.md) to populate its attributes.

1. Select **[!UICONTROL Edit]** on a variant then click the **[!UICONTROL Select AEP profile]** button.

    ![Test variant in edit mode with the cursor on the Select AEP profile button in the Profile attributes section, above the Offer items list, with the Ranking expression and ranked results on the right.](../assets/ranking-formula-simulate-aep.png)

1. Select an identity namespace, enter the corresponding identity value.

    The **Recents** area lists profiles that you have successfully applied. Recent profiles are stored in the browser per organization and sandbox, are ordered with the newest first, and are limited to 10 entries.

    ![Select AEP profile screen with Identity namespace and Identity value fields, a disabled Select profile button, and an empty Recents table reading No recent profiles.](../assets/ranking-formula-simulate-aep-recents.png)

1. Click the  **[!UICONTROL Select profile]** button. The test profile's attributes are added to the selected variant.

### View the simulation results

To view the ranking result of your simulation, select a test variant from the list. The Simulation result area displays the ranked offers with their scores, showing how your formula ranks the items based on the variant data.

For each selected variant, the simulation returns an ordered result:

* The top-ranked offers are those with the highest computed scores for that variant.
* Lower-ranked offers remain eligible but are ordered after higher-scoring offers.

![Simulate screen with a selected AI generated test variant and its offer items on the left, and the Ranking expression and the Ranked offers with their scores on the right.](../assets/ranking-formula-simulate-result.png)

## AI-powered formula optimization {#optimize}

[!DNL Journey Optimizer] can automatically analyze ranking formulas and suggest simplifications that preserve the original logic. Only formulas whose PQL expression is larger than **2 KB** (UTF-8 encoded) are eligible, smaller expressions are not analyzed. When a simplification is found, a red indicator appears next to the formula name in the list.

![Ranking formulas list with the cursor on a red information indicator next to one formula name, while the other rows show a grey indicator; columns include Name, Description, Modified, Created and Created by.](../assets/ranking-formula-ai.png)

>[!NOTE]
>
>AI-powered formula optimization relies on the same generative AI capabilities as **Generate Content**, and uses the same access controls. Users must be granted the **[!UICONTROL Generate Content]** permission on the **[!UICONTROL AI Assistant]** resource. For details, refer to [Access Generate Content](../../content-management/gs-generative.md#generative-access).

To optimize a ranking formula:

1. In the ranking formulas list, click the red indicator icon next to the formula name.

1. The **[!UICONTROL Optimize]** window opens, displaying the original PQL expression alongside the AI-suggested version.

    ![Optimize window over the Ranking formulas list, showing a performance message, the Original and Optimized PQL expressions, and the Cancel, Download Optimization Analysis (TSV) and Apply buttons.](../assets/ranking-formula-ai-details.png)

1. To validate that both expressions produce identical ranking results, click **[!UICONTROL Download Optimisation Analysis (TSV)]** to download a file showing how simulated profiles are evaluated against each version.

1. Once satisfied, click **[!UICONTROL Apply]** to replace the original expression with the optimized one.

## How-to video {#video}

Learn how to use the AI Formula Builder in Adobe Journey Optimizer to create custom offer ranking strategies.

>[!VIDEO](https://video.tv.adobe.com/v/3464446/?learn=on&enablevpops)

{{$include /help/_includes/do-not-localize/experience-decisioning/ai-augmented-ranking-ranking-formulas.md}}
