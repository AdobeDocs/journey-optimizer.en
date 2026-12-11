---
solution: Journey Optimizer, Experience Platform
product: Journey Optimizer
title: Create decisions
description: Learn how to create decisions
badge: label="Legacy" type="Informative"
feature: Decision Management
topic: Integrations
role: User
level: Intermediate
exl-id: 7a217c97-57e1-4f04-a92c-37632f8dfe91
version: Journey Orchestration
TQID: 'https://experienceleague.adobe.com/30rooSeteomQEDdTg97LiJDU6-YUiRA0Au3DJp-LQH0'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
  - id: edbd1a0e-46c8-49da-8c10-dba9ec80bba9
    internal-label: Experience Platform
feature_v2:
  - id: ad78185d-8f79-40ad-9bad-cbde74af74ee
    internal-label: Guardrails and limitations
  - id: a4cb03e1-327e-499d-9de8-e0c0db8a63a2
    internal-label: Decision capabilities
  - id: a984631b-2bae-4860-9b15-69c41a799dcb
    internal-label: APIs and SDKs
subfeature_v2:
  - id: a7a194a0-75e2-4913-8a83-14714fbf68e6
    internal-label: Decisioning API
  - id: eb547372-2a95-4d13-b0fd-f720c9895880
    internal-label: Edge Decisioning
  - id: b4e198c6-7f7a-437c-9abd-3255b73e0994
    internal-label: Decision management limitations
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
---
# Create decisions {#create-offer-activities}

>[!IMPORTANT]
>
>This page covers decisions for the legacy **Decision Management** capability. If you are using the new **Decisioning** capability, refer to [Create decision policies](../../experience-decisioning/create-decision-policy.md).
>
>Not sure which capability you are using? [Learn about Decisioning](../../experience-decisioning/gs-experience-decisioning.md).

Decisions are containers for your offers that will leverage the Offer Decision Engine in order to pick the best offer to deliver, depending on the target of the delivery.

➡️ [Learn how to create offer activities in this video](#video)

The list of decisions is accessible in the **[!UICONTROL Offers]** menu > **[!UICONTROL Decisions]** tab. Filters are available to help you retrieve decisions according to their status or start and end dates.

![Decisions tab of the Offers menu listing six live decisions, with Status and Date filters on the left and the Create activity button at the top right.](../assets/activities-list.png)

Before creating a decision, make sure that the components below have been created in the Offer Library:

* [Placements](../offer-library/creating-placements.md)
* [Collections](../offer-library/creating-collections.md)
* [Personalized offers](../offer-library/creating-personalized-offers.md)
* [Fallback offers](../offer-library/creating-fallback-offers.md)

## Create the decision {#create-activity}

>[!CONTEXTUALHELP]
>id="ajo_decisioning_decision_details"
>title="Offer decision details"
>abstract="Specify the decision's name and define a start and end date and time if needed. To assign custom or core data usage labels to the decision, select **[!UICONTROL Manage access]**."

1. Access the decision list, then click **[!UICONTROL Create decision]**.

1. Specify the decision's name.

1. Define a start and end date and time if needed, then click **[!UICONTROL Next]**.

    ![Details step of the Create new offer decision screen with the Name, Start date and time and End date and time fields filled in, and the Manage access and Next buttons at the top right.](../assets/activities-name.png)

1. To assign custom or core data usage labels to the decision, select **[!UICONTROL Manage access]**. [Learn more about Object Level Access Control (OLAC)](../../administration/object-based-access.md)

## Define decision scopes {#add-decision-scopes}

>[!CONTEXTUALHELP]
>id="ajo_decisioning_decision_scopes"
>title="Decision scopes"
>abstract="Configure one or multiple scopes for the offer decision to determine the offers to be shown. This is done by selecting a placement and an associated evaluation criteria for this placement."

>[!CONTEXTUALHELP]
>id="ajo_decisioning_decision_placement"
>title="Placement"
>abstract="Select a placement where offers would be delivered."

>[!CONTEXTUALHELP]
>id="ajo_decisioning_decision_evaluation"
>title="Evaluation criteria"
>abstract="Evaluation criteria consists in an offer collection associated with an eligibility constraint and a ranking method to determine the offers to be shown in the placement. The sequence of evaluation criteria determines which collection would be evaluated first. At least one evaluation criterion is required."

1. Select a placement from the drop-down list. It will be added to the first decision scope in your decision.

    ![Add decision scopes step with the Placement drop-down open, listing available placements with icons for their content type, and the cursor on one of them.](../assets/activities-placement.png)

1. Click **[!UICONTROL Add]** to select evaluation criteria for this placement.

    ![Decision scope 1 with a placement selected and the Evaluation criteria section below it, with the Add button highlighted by a red box.](../assets/activities-evaluation-criteria.png)

    Each criterion consists of an offer collection associated with an eligibility constraint and a ranking method to determine the offers to be shown in the placement.
    
    >[!NOTE]
    >
    >At least one evaluation criterion is required.

1. Select the offer collection that contains the offers to consider, then click **[!UICONTROL Add]**.

    ![Add offer collection dialog with the list of offer collections on the left, one selected, and its offers in a Collection preview on the right, plus the Open offer collections link and Add button.](../assets/activities-collection.png)

    >[!NOTE]
    >
    >You can click the **[!UICONTROL Open offer collections]** link to display the list of collections in a new tab, which enables you to browse the collections and the offers they contain.

    The selected collection is added to the criteria.

    ![Evaluation criteria section with criterion 1 showing the chosen offer collection, Eligibility set to None, Ranking method set to Offer priority, and an Add button below.](../assets/activities-collection-added.png)

1. Use the **[!UICONTROL Eligibility]** field to restrict the selection of offers for this placement.

    This constraint can be applied by using a **decision rule**, or one or several **Adobe Experience Platform audiences**. Both are detailed in [this section](../offer-library/add-constraints.md#segments-vs-decision-rules).

    * To restrict the selection of the offers to the members of an Experience Platform audience, select **[!UICONTROL Audiences]**, then click **[!UICONTROL Add audiences]**.

        ![Eligibility drop-down open with the options None, Audiences and Decision rule, and the cursor on Audiences.](../assets/activity_constraint_segment.png)
    
        Add one or several audiences from the left pane, and combine them using the **[!UICONTROL And]** / **[!UICONTROL Or]** logical operators.

        ![Select audiences dialog with the audience list on the left and, on the right, the Audience constraint panel combining two audiences with And, above a Total profile estimate and Refresh button.](../assets/activity_constraint_segment2.png)

        Learn how to work with audiences in [this section](../../audience/about-audiences.md).

    * If you want to add a selection constraint with a decision rule, use the **[!UICONTROL Decision rule]** option and select the rule of your choice.

        ![Eligibility field set to Decision rule, with the Add decision rule button displayed next to it and the cursor on that button.](../assets/activity_constraint_rule.png)

        Learn how to create a decision rule in [this section](../offer-library/creating-decision-rules.md).

1. When you select audiences or decision rules, you can see information on the estimated qualified profiles. Click **[!UICONTROL Refresh]** to update data.

    >[!NOTE]
    >
    >Profile estimates are unavailable when rule parameters include data not in the profile such as context data. For example, an eligibility rule that requires the current weather to be ≥80 degrees.

    ![Decision rule information pop-over with, highlighted by a red box, the Total profile estimate of estimated qualified profiles, a Refresh button and the last updated date.](../assets/activity_constraint-estimate.png)

1. Define the ranking method you want to use to select the best offer for each profile. [Learn more](../offer-activities/configure-offer-selection.md).

    ![Ranking method drop-down open and highlighted by a red box, listing the Offer priority and Ranking formula options, below an Eligibility field set to Decision rule.](../assets/activity_ranking-method.png)

    * By default, if multiple offers are eligible for this placement, the **[!UICONTROL Offer priority]** method uses the value defined in the offers: the offer with the highest priority score will be delivered to the user.

    * If you want to use a specific calculated score to choose which eligible offer to deliver, select **[!UICONTROL Formula]** or **[!UICONTROL AI model]**. [Learn more](../offer-activities/configure-offer-selection.md).

1. Click **[!UICONTROL Add]** to define more criteria for the same placement.

    ![Evaluation criteria section with criterion 1 configured with a decision rule and a ranking formula, and the cursor on the Add button below it to add another criterion.](../assets/activity_add-collection.png)

1. When you add several criteria, they will be evaluated in a specific order. The first collection that was added to the sequence will be evaluated first, and so on. [Learn more](#evaluation-criteria-order)
    
    To change the default sequence, you can drag and drop the collections to reorder them as wanted.

    ![Offer collection of the second criterion being dragged above the first one by its handle, with a dashed drop area shown at the top of the criteria list.](../assets/activity_reorder-collections.png)
    
1. You can also evaluate several criteria at the same time. To do so, drag and drop the collection on top of another.

    ![Offer collection being dragged on top of criterion 1, which is outlined by a dashed blue box, with a second criterion numbered 2 below.](../assets/activity_move-collection.png)

    They now have the same rank and thus will be evaluated at the same time. [Learn more](#evaluation-criteria-order)

    ![Two offer collections grouped under criterion 1 in a red box, each with its own Eligibility and Ranking method fields, so they share the same rank.](../assets/activity_same-rank-collections.png)

    >[!CAUTION]
    >
    >* If [AI model](../ranking/ai-models.md) is used in an evaluation criteria group, all the evaluation criteria in that group must use the AI ranking method and they must use the same specific AI model.
    >
    >* Only one evaluation criteria group can use AI model. Any other groups within a decision scope must use other ranking methods (priority or formula). [Learn more about ranking methods](../offer-activities/configure-offer-selection.md)

1. To add another placement for your offers as part of this decision, use the **[!UICONTROL New scope]** button. Repeat the steps above for each decision scope.

    ![Add decision scopes step with the cursor on the plus button next to Decision scopes, showing the New scope tooltip, above a card for Decision scope 1 with two offer collections.](../assets/activity_new-scope.png)

    >[!NOTE]
    >
    >When adding multiple decision scopes, the evaluation criteria order will be impacted. [Learn more](#multiple-scopes)

### Evaluation criteria order {#evaluation-criteria-order}

As described above, an evaluation criteria consists of a collection, eligibility constraints, and a ranking method. You can set the sequential order you want for the evaluation criteria to be evaluated, but you can also combine multiple evaluation criteria so they are evaluated together and not separately.

#### With one scope {#one-scope}

Inside a single decision scope, multiple criteria and their grouping determine the priority of the criteria and ranking of eligible offers. The first criteria has the highest priority and the criteria combined within the same 'group' have the same priority.

For example, you have two collections, one in evaluation criteria A and one in evaluation criteria B. The request is for two offers to be sent back. Let us say there are two eligible offers from evaluation criteria A and three eligible offers from evaluation criteria B.

* If the two evaluation criteria are **not combined** and/or in sequential order (1 and 2), the top two eligible offers from the evaluation criteria will be returned in the first row. If there are not two eligible offers for the first evaluation criteria, the decision engine will move on to the next evaluation criteria in sequence to find as many offers as are still needed, and ultimately will return a fallback if needed.

    ![Two evaluation criteria numbered 1 and 2 highlighted by a red box, each with its own offer collection, the first one showing its Eligibility and Ranking method fields.](../assets/activity_consecutive-rank-collections.png)

* If the two collections are **evaluated at the same time**, as there are two eligible offers from evaluation criteria A and three eligible offers from evaluation criteria B, the five offers will all be stack ranked together based on the value determined by the respective ranking methods. Two offers are requested, therefore the top two eligible offers from these five offers will be returned.

    ![Two offer collections grouped under criterion 1 in a red box, each with its own Eligibility and Ranking method fields, so they share the same rank.](../assets/activity_same-rank-collections.png)

+++ **Example with multiple criteria**

Now let us consider an example where you have multiple criteria for a single scope divided into different groups.

You defined three criteria. Criteria 1 and Criteria 2 are combined together in Group 1 and Criteria 3 is independent (Group 2).

The eligible offers for each criteria and their priority (used in the ranking function evaluation) are as follows:

* Group 1:
    * Criteria 1 - (Offer 1, Offer 2, Offer 3) - Priority 1
    * Criteria 2 - (Offer 3, Offer 4, Offer 5) - Priority 1

* Group 2:
    * Criteria 3 - (Offer 5, Offer 6) - Priority 0

The highest priority criteria offers are evaluated first and added to the ranked offers list.

**Iteration 1:**

Criteria 1 and Criteria 2 offers are evaluated together (Offer 1, Offer 2, Offer 3, Offer 4, Offer 5). Let us say the result is:

Offer 1 - 10
Offer 2 - 20
Offer 3 - 30 from Criteria 1, 45 from Criteria 2. The highest of both will be considered, so 45 is taken into account.
Offer 4 - 40
Offer 5 - 50

The ranked offers are now as follows: Offer 5, Offer 3, Offer 4, Offer 2, Offer 1.

**Iteration 2:**

Criteria 3 offers are evaluated (Offer 5, Offer 6). Let us say the result is:

* Offer 5 - Will not be evaluated since it already exists in the result above.
* Offer 6 - 60

The ranked offers are now as follows: Offer 5, Offer 3, Offer 4, Offer 2, Offer 1, Offer 6.

+++

#### With multiple scopes {#multiple-scopes}

**If duplication is off**

When you add several decision scopes to a decision, and if duplication is not allowed across placements, the eligible offers are selected sequentially in the order of the decision scopes in the request.

>[!NOTE]
>
>The **[!UICONTROL Allow Duplicates across placements]** parameter is set at the placement level. If duplication is set to false for any placement in a decisioning request, all placements in the request will inherit the false setting. [Learn more about duplication parameter](../offer-library/creating-placements.md)

Let us take an example where you added two decision scopes such as:

* Scope 1: There are four eligible offers (Offer 1, Offer 2, Offer 3, Offer 4) and the request is for two offers to be sent back.
* Scope 2: There are four eligible offers (Offer 1, Offer 2, Offer 3, Offer 4) and the request is for two offers to be sent back.

+++ **Example 1**

The selection is as follows:

1. The top two eligible offers from Scope 1 will be returned (Offer 1, Offer 2).
1. The remaining top two eligible offers from Scope 2 will be returned (Offer 3, Offer 4).

+++

+++ **Example 2**

In this example, Offer 1 reached its frequency cap limit. [Learn more about frequency capping](../offer-library/add-constraints.md#capping)

The selection is as follows:

1. The remaining top two eligible offers from Scope 1 will be returned (Offer 2, Offer 3).
1. The remaining eligible offer from Scope 2 will be returned (Offer 4).

+++

+++ **Example 3**

In this example, Offer 1 and Offer 3 reached their frequency cap limit. [Learn more about frequency capping](../offer-library/add-constraints.md#capping)

The selection is as follows:

1. The remaining top two eligible offers from Scope 1 will be returned (Offer 2, Offer 4).
1. There are no remaining eligible offers for Scope 2, so the [fallback offer](#add-fallback) is returned.

+++

**If duplication is on**

When duplication is allowed across all placements, the same offer can be proposed multiple times across different placements. If enabled, the system will consider the same offer for multiple placements. [Learn more about duplication parameter](../offer-library/creating-placements.md)

Let us take the same example as above where you added two decision scopes such as:

* Scope 1: There are four eligible offers (Offer 1, Offer 2, Offer 3, Offer 4) and the request is for two offers to be sent back.
* Scope 2: There are four eligible offers (Offer 1, Offer 2, Offer 3, Offer 4) and the request is for two offers to be sent back.

+++ **Example 1**

The selection is as follows:

1. The top two eligible offers from Scope 1 will be returned (Offer 1, Offer 2).
1. The same top two eligible offers from Scope 2 will be returned (Offer 1, Offer 2).

+++

+++ **Example 2**

In this example, Offer 1 reached its frequency cap limit. [Learn more about frequency capping](../offer-library/add-constraints.md#capping)

The selection is as follows:

1. The remaining top two eligible offers from Scope 1 will be returned (Offer 2, Offer 3).

1. The same remaining top two eligible offers from Scope 2 will be returned (Offer 2, Offer 3).

+++

+++ **Example 3**

In this example, Offer 1 and Offer 3 reached their frequency cap limit. [Learn more about frequency capping](../offer-library/add-constraints.md#capping)

The selection is as follows:

1. The remaining top two eligible offers from Scope 1 will be returned (Offer 2, Offer 4).

1. The same remaining top two eligible offers from Scope 2 will be returned (Offer 2, Offer 4).

+++

## Add a fallback offer {#add-fallback}

>[!CONTEXTUALHELP]
>id="ajo_decisioning_decision_fallback"
>title="Add a fallback offer"
>abstract="Once you defined the decision scopes, define the fallback offer that will be presented as a last resort to the customers that do not match the offers eligibility rules and constraints."

After you defined the decision scopes, define the [fallback offer](../offer-library/creating-fallback-offers.md) that will be presented as a last resort to the customers that do not match the offers eligibility rules and constraints.

To do so, select it from the list of available fallback offers for the placements defined in the decision.

![Add fallback offer step listing a fallback offer for the selected placements, with the offer selected and showing its Approved status, and the Open offer library link at the top right.](../assets/add-fallback-offer.png)

>[!NOTE]
>
>Fallback offers should contain all representations used within a decision. For example, if you have 5 offers in a decision and each of them has a different representation, 5 representations should be included in the fallback offer.

Once selected, click **[!UICONTROL Next]**.

You can click the **[!UICONTROL Open offer library]** link to display the list of offers in a new tab.

## Review and save the decision {#review}

If everything is configured properly, a summary of the decision properties displays. 

1. Make sure the decision is ready to be used to present offers to customers. All the decision scopes and the fallback offer it contains are displayed.

    ![Summary step showing a placement with two offer collections, each listing its Eligibility and Ranking method, and a Fallback offer section below, with the Finish button at the top right.](../assets/review-decision.png)

1. You can expand or collapse each placement. You can preview the available offers, eligibility and ranking details for each placement. You can also display information on the estimated qualified profiles. Click **[!UICONTROL Refresh]** to update data.

    ![Summary step with red boxes on Collapse all, Expand all, the Placement arrow, the collection preview icon and information icons, and an Eligibility pop-over with the profile estimate and Refresh button.](../assets/review-decision-details.png)

1. Click **[!UICONTROL Finish]**.
1. Select **[!UICONTROL Save and activate]**.

    ![Save offer decision dialog over the Summary step, with the Cancel, Save as draft and Save and activate buttons and the cursor on Save and activate.](../assets/save-activities.png)
    
    You can also save the decision as draft, in order to edit and activate it later on.

The decision displays in the list with the **[!UICONTROL Live]** or **[!UICONTROL Draft]** status, depending on whether you activated it or not in the previous step. 

It is now ready to be used to deliver offers to customers.

## Decision list {#decision-list}

From the decision list, you can select the decision to display its properties. From there you can also edit it, change its status (**Draft**, **Live**, **Complete**, **Archived**), duplicate the decision, or delete it.

![Decisions list with one live decision selected and, in a red box, its properties panel with Edit, Deactivate and More actions buttons and details such as status, placements and fallback offer.](../assets/decision_created.png)

Select the **[!UICONTROL Edit]** button to go back to the decision edition mode, where you can modify the decision's [details](#create-activity), [decision scopes](#add-decision-scopes) and [fallback offer](#add-fallback).

>[!IMPORTANT]
>
>If changes are made to an offer decision which is being used in a journey's message, you need to unpublish the journey and republish it. This will ensure that the changes are incorporated into the journey's message and that the message is consistent with the latest updates.

Select a live decision and click **[!UICONTROL Deactivate]** to set the decision status back to **[!UICONTROL Draft]**.

To set again the status to **[!UICONTROL Live]**, select the **[!UICONTROL Activate]** button that is now displayed.

![Draft decision selected in the Decisions list, with the Activate button highlighted by a red box in the right-hand panel and the cursor on it.](../assets/decision_activate.png)

The **[!UICONTROL More actions]** button enables the actions described below.

![More actions menu open in the right-hand panel of a selected live decision, highlighted by a red box, listing Complete, Duplicate, Delete and Archive.](../assets/decision_more-actions.png)

* **[!UICONTROL Complete]**: sets the decision's status to **[!UICONTROL Complete]**, meaning the decision cannot be called anymore. This action is only available for activated decisions. The decision is still available from the list, but you cannot set its status back to **[!UICONTROL Draft]** or **[!UICONTROL Approved]**. You can only duplicate, delete or archive it.

* **[!UICONTROL Duplicate]**: creates a decision with the same properties, decision scopes and fallback offer. By default, the new decision has the **[!UICONTROL Draft]** status.

* **[!UICONTROL Delete]**: removes the decision from the list.

    >[!CAUTION]
    >
    >The decision and its content will not be accessible anymore. This action cannot be undone.
    >
    >If the decision is used in another object, it cannot be deleted.

* **[!UICONTROL Archive]**: sets the decision status to **[!UICONTROL Archived]**. The decision is still available from the list, but you cannot set its status back to **[!UICONTROL Draft]** or **[!UICONTROL Approved]**. You can only duplicate or delete it.

You can also delete or change the status of multiple decisions at the same time by selecting the corresponding checkboxes.

![Three decisions selected in the Decisions list, with the right-hand panel showing Activate and Deactivate and a More actions menu open with Archive and Delete.](../assets/decision_multiple-selection.png)

If you want to change the status of several decisions with different statuses, only the relevant statuses will be changed.

![Change status dialog asking to confirm the status change for the selected decisions, noting that two are already Draft and one will be set to Draft, with Cancel and Confirm buttons.](../assets/decision_change-status.png)

Once a decision has been created, you can click its name from the list.

![Decisions list with the cursor on the name of a live decision, which is selected and displays its details panel with the Edit, Deactivate and More actions buttons.](../assets/decision_click-name.png)

This enables you to access detailed information for that decision. Select the **[!UICONTROL Change log]** tab to [monitor all the changes](../get-started/user-interface.md#changes-logs) that have been made to the decision.

![Decision details page with the Details and Change log tabs, the Change log tab highlighted by a red box with the cursor on it, and action buttons from Edit to Archive at the top.](../assets/decision_information.png)

## How-to video {#video}

Learn how to create offer activities in decision management.

>[!VIDEO](https://video.tv.adobe.com/v/329606?quality=12)


{{$include /help/_includes/do-not-localize/offers/ai-augmented-offer-activities-create-offer-activities.md}}
