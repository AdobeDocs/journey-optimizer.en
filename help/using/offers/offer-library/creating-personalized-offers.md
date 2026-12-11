---
solution: Journey Optimizer, Experience Platform
product: Journey Optimizer
title: Create personalized offers
description: Learn how to create, configure and manage your offers
badge: label="Legacy" type="Informative"
feature: Decision Management
topic: Integrations
role: User
level: Intermediate
exl-id: 4a53ea96-632a-41c7-ab15-b85b99db4f3e
version: Journey Orchestration
TQID: 'https://experienceleague.adobe.com/mCe101lMG7wraD7IN-dge7-hSlJ6AAob6QmL-ThjdsY'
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
topic_v2:
  - id: aa2f3246-cb95-4b30-8899-fdf7d73550cc
    internal-label: Reporting
---
# Create personalized offers {#create-personalized-offers}

>[!IMPORTANT]
>
>This page covers personalized offers for the legacy **Decision Management** capability. If you are using the new **Decisioning** capability, refer to [Decision items](../../experience-decisioning/items.md).
>
>Not sure which capability you are using? [Learn about Decisioning](../../experience-decisioning/gs-experience-decisioning.md).

Before creating an offer, make sure that you created:

* A **placement** in which the offer will be displayed. See [Create placements](../offer-library/creating-placements.md).
* If you want to add an eligibility condition: a **decision rule** that will define the condition under which the offer will be presented. See [Create decision rules](../offer-library/creating-decision-rules.md).
* One or several **collection qualifiers** (previously known as "tags") that you may want to associate to the offer. See [Create collection qualifiers](../offer-library/creating-tags.md).

➡️ [Discover this feature in video](#video)

The list of personalized offers is accessible in the **[!UICONTROL Offers]** menu.

![Offers list with Offers, Collections and Decisions tabs, showing personalized and fallback offers in Draft or Approved status and a Create offer button.](../assets/offers_list.png)

## Create an offer {#create-offer}

>[!CONTEXTUALHELP]
>id="ajo_decisioning_offer_details"
>title="Offer details"
>abstract="Fill in the offer's name and its start and end dates. Outside of these dates, the offer won't be selected by the Decisioning engine."

>[!CONTEXTUALHELP]
>id="od_offer_attributes"
>title="About offer attributes"
>abstract="With offer attributes, you can associate key value pairs with the offer for reporting and analysis purposes."

>[!CONTEXTUALHELP]
>id="ajo_decisioning_offer_attributes"
>title="Offer attributes"
>abstract="With offer attributes, you can associate key value pairs with the offer for reporting and analysis purposes."

>[!CONTEXTUALHELP]
>id="ajo_decisioning_new_personalized"
>title="Personalized offer"
>abstract="A personalized offer is a customizable message based on eligibility rules and constraints."

To create an **offer**, follow these steps:

1. Click **[!UICONTROL Create offer]**, then select **[!UICONTROL Personalized offer]**.

    ![New offer dialog asking to select an offer type, with Personalized offer selected and the cursor on Next; an arrow points from the Create offer button.](../assets/create_offer.png)

1. Specify the offer's name as well as its start and end date and time. Outside of these dates, the offer will not be selected by the Decisioning engine.

    >[!NOTE]
    >
    >When selecting times, your current time zone is taken into account.

    ![Offer details step with Name, Start and End date and time, Collection qualifiers and Offer attributes fields, plus Manage access, Cancel and Next buttons.](../assets/offer_details.png)

    >[!CAUTION]
    >
    >Updating the start/end dates can have an impact on capping. [Learn more](add-constraints.md#capping-change-date).

1. You can also associate one or several existing **[!UICONTROL collection qualifiers]** to the offer, allowing you to search and organize the Offer Library more easily. [Learn more](creating-tags.md).

1. The **[!UICONTROL Offer attributes]** section allows you to associate key-value pairs with the offer for reporting and analysis purposes.

1. To assign custom or core data usage labels to the offer, select **[!UICONTROL Manage access]**. [Learn more about Object Level Access Control (OLAC)](../../administration/object-based-access.md).

    ![Offer details step with the Manage access button highlighted at the top right, next to Cancel and Next.](../assets/offer_manage-access.png)

1. Add representations to define where your offer will display in the message. [Learn more](add-representations.md).

    When personalizing representation content, only certain functions are supported—see [Supported functions in the personalization editor](personalization-editor-supported-functions.md).

    ![Add representations step with the Channel drop-down open, listing Email, Mobile, Web, Social, Non-digital and Instant messaging.](../assets/channel-placement.png)

    >[!CAUTION]
    >
    >The size of an offer including all its representations cannot exceed 300KB.

1. Add constraints to set the conditions for the offer to be displayed. [Learn more](add-constraints.md).

    >[!NOTE]
    >
    >When you select audiences or decision rules, you can see information on the estimated qualified profiles. Click **[!UICONTROL Refresh]** to update data.
    >
    >Note that profile estimates are unavailable when rule parameters include data not in the profile such as context data. For example, an eligibility rule that requires the current weather to be ≥80 degrees.

    ![Add constraints step with decision rules on the left, eligibility set to a defined decision rule with estimated qualified profiles, then Priority and Capping.](../assets/offer-constraints-example.png)

1. Review and save the offer. [Learn more](#review).

## Review the offer {#review}

Once eligibility rules and constraints have been defined, a summary of the offer properties displays.

1. Make sure everything is configured properly.

1. You can display information on the estimated qualified profiles. Click **[!UICONTROL Refresh]** to update data.

    ![Review step with the Decision rule block under Offer eligibility highlighted, showing estimated qualified profiles and a Refresh option.](../assets/offer-summary-estimate.png)

1. When your offer is ready to be presented to users, click **[!UICONTROL Finish]**.

1. Select **[!UICONTROL Save and approve]**.

    ![Review step with an arrow to the Finish button and a Save offer dialog offering Save as draft and Save and approve, with the cursor on Save and approve.](../assets/offer_review.png)

    You can also save the offer as a draft, in order to edit and approve it later on. 

The offer displays in the list with the **[!UICONTROL Approved]** or **[!UICONTROL Draft]** status, depending on whether you approved it or not in the previous step.

It is now ready to be delivered to users.

![Offers list with the Zeppelin Yoga Shirt offer selected and marked Approved, and its properties pane highlighted on the right with Edit, Undo approve and More actions.](../assets/offer_created.png)

## Manage offers {#offer-list}
    
From the offer list, you can select the offer to display its properties. You can also edit it, change its status (**Draft**, **Approved**, **Archived**), duplicate the offer, or delete it.

![Offers list with one offer selected and a highlighted side pane showing its properties, with the Edit, Undo approve and More actions options.](../assets/offer_created.png)

Select the **[!UICONTROL Edit]** button to go back to the offer edition mode, where you can modify the offer's [details](#create-offer), [representations](add-representations.md#representations), as well as edit the [eligibility rules and constraints](add-constraints.md#eligibility). 

Select an approved offer and click **[!UICONTROL Undo approve]** to set the offer status back to **[!UICONTROL Draft]**.

To set again the status to **[!UICONTROL Approved]**, select the corresponding button that is now displayed.

![Side pane of a Draft offer with the Approve button highlighted and the cursor on it, next to the Edit and More actions options.](../assets/offer_approve.png)

The **[!UICONTROL More actions]** button enables the actions described below.

![Side pane of an approved offer with the More actions menu open and highlighted, listing Duplicate, Delete and Archive.](../assets/offer_more-actions.png)

* **[!UICONTROL Duplicate]**: creates an offer with the same properties, representations, eligibility rules and constraints. By default, the new offer has the **[!UICONTROL Draft]** status.
* **[!UICONTROL Delete]**: removes the offer from the list.

    >[!CAUTION]
    >
    >The offer and its content will not be accessible anymore. This action cannot be undone.
    >
    >If the offer is used in a collection or a decision, it cannot be deleted. You must remove the offer from any objects first.

* **[!UICONTROL Archive]**: sets the offer status to **[!UICONTROL Archived]**. The offer is still available from the list, but you cannot set its status back to **[!UICONTROL Draft]** or **[!UICONTROL Approved]**. You can only duplicate or delete it.

You can also delete or change the status of multiple offers at the same time by selecting the corresponding checkboxes.

![Offers list with three offers selected, and a right pane with Approve, Undo approve and a More actions menu listing Archive and Delete.](../assets/offer_multiple-selection.png)

If you want to change the status of several offers with different statuses, only the relevant statuses will be changed.

![Change status dialog asking to confirm the status change of several selected offers, with Cancel and Confirm buttons.](../assets/offer_change-status.png)

Once an offer has been created, you can click its name from the list.

![Offers list with the name of the first offer highlighted and the cursor on it.](../assets/offer_click-name.png)

This enables you to access detailed information for that offer. Select the **[!UICONTROL Change log]** tab to [monitor all the changes](../get-started/user-interface.md#changes-logs) that have been made to the offer.

![Offer details page with Details and Change log tabs, the cursor on Change log, and Edit, Undo approve, Duplicate, Delete and Archive buttons.](../assets/offer_information.png)

## Tutorial video {#video}

>[!VIDEO](https://video.tv.adobe.com/v/329375?quality=12)

{{$include /help/_includes/do-not-localize/offers/ai-augmented-offer-library-creating-personalized-offers.md}}
