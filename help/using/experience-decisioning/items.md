---
title: Decision items
description: Learn how to work with decision items
feature: Decisioning
topic: Integrations
role: User
level: Intermediate
exl-id: 5c866814-d79a-4a49-bfcb-7a767d802e90
version: Journey Orchestration
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: a4cb03e1-327e-499d-9de8-e0c0db8a63a2
    internal-label: Decision capabilities
  - id: a984631b-2bae-4860-9b15-69c41a799dcb
    internal-label: APIs and SDKs
subfeature_v2:
  - id: a7a194a0-75e2-4913-8a83-14714fbf68e6
    internal-label: Decisioning API
  - id: eb547372-2a95-4d13-b0fd-f720c9895880
    internal-label: Edge Decisioning
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
---
# Create your first decision item {#items}

>[!BEGINSHADEBOX]

**On this page:** Create and manage decision items, including their attributes, eligibility, and capping rules, so you can present the right marketing offers to the right profiles.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_exd_items"
>title="Manage decision items"
>abstract="Journey Optimizer allows you to create marketing offers, known as decision items, that you can create and organize into a centralized catalog and collections. Currently, all created decision items are consolidated within a single **Offers** catalog. From this screen, you can also access the catalog's schema using the **Edit schema** button and create custom attributes for your decision items."

Journey Optimizer allows you to create marketing offers, known as decision items, that you can create and organize into a centralized catalog and collections. They are made up of standard and custom attributes designed to align precisely with your needs. Additionally, they incorporate profile constraints that allow you to define to whom a decision item can be shown.

Before creating a decision item, make sure you have created a **decision rule** if you want to set conditions to determine to whom the decision item can be shown. [Learn how to create decision rules](rules.md). 

To create a decision item, navigate to **[!UICONTROL Decisioning]** > **[!UICONTROL Catalogs]**, then click **[!UICONTROL Create item]** then follow the steps detailed in the sections below.

## Define the decision item's attributes {#attributes}

>[!CONTEXTUALHELP]
>id="ajo_exd_item_priority"
>title="Define the decision item's priority"
>abstract="If a profile qualifies for multiple items, the priority enables to compare this decision item to others. A higher priority grants the item precedence over others."

>[!CONTEXTUALHELP]
>id="ajo_exd_item_ajo_fragment"
>title="Map a Journey Optimizer content fragment to this decision item"
>abstract="Attach a content fragment from your Journey Optimizer fragment library."

>[!CONTEXTUALHELP]
>id="ajo_exd_item_aem_fragment"
>title="Map an AEM content fragment to this decision item"
>abstract="By attaching a content fragment to this decision item, you can leverage your content directly from Adobe Experience Manager."

Start by defining the decision item's standard and custom attributes :

![Decision item creation form showing attribute fields including name, description, start and end dates, priority, and tags](assets/item-attributes.png)

1. Provide a name and a description.
1. Specify start and end dates. The item will only be considered by the decisioning engine within these dates.
1. Set the **[!UICONTROL Priority]** of the decision item compared to others, if a profile qualifies for multiple items. A higher priority grants the item precedence over others.

    >[!NOTE]
    >
    >The priority is an integer data type. All attributes that are integer data types should contain integer values (no decimals).

1. The **Tags** field allows you to assign Adobe Experience Platform Unified Tags to your decision items. This allows you to easily classify them and improve search. [Learn how to work with tags](../start/search-filter-categorize.md#tags)

1. Optionally, specify custom attributes. They are specific attributes tailored to your needs that you can assign to a decision item, defined in the decision items' catalog schema. [Learn how to work with catalogs](catalogs.md)

    You can sort the custom attributes by clicking the column headers and searching for a specific attribute using the search field.

    ![Decision item creation screen with custom attributes section](assets/item-custom-attributes.png){width="80%"}

1. For any custom attribute defined with the **[!UICONTROL Decisioning Content]** type in the catalog schema, click the personalization editor icon next to the field to open the expression editor, where you can write code and add attribute references using handlebar syntax (e.g., `{{profile.person.name.firstName}}`).

    This enables you to define a value evaluated at delivery time using profile, context, journey, and audience data, and lets a single decision item serve tailored content to different profiles without duplication. [Learn more on adding personalization](../personalization/personalization-build-expressions.md)

    ![Decision item creation screen with personalization editor icon](assets/item-custom-attribute-personalization.png){width="80%"}

1. Add fragments to your decision item to enrich its content. Two types of fragments are supported:

    * **Journey Optimizer content fragments** — Use reusable expression fragments created in Journey Optimizer to display different contents depending on context, for example across several mobile device models. You can leverage these fragments in your decision policies across all channels where Decisioning is available (code-based experience, Email, Push, Mobile message, and journeys). [Learn how](fragments-decision-policies.md#ajo-fragments)

        When using these fragments in your decision policies, you can make a fragment optional so that it is skipped if temporarily unavailable on Edge. [Learn how](fragments-decision-policies.md#temporary-unavailable-fragments)

    * **AEM content fragments** — Map Adobe Experience Manager content fragments directly to your decision item's attributes. Fill in the **Fragment reference key** field and select the fragment in the **Value** field. Once mapped, the content fragment fields can be selected in the decision policy, and Journey Optimizer can optimize which fragment is served to each profile. [Learn how](fragments-decision-policies.md#aem-fragments-decisioning)

        >[!AVAILABILITY]
        >
        >This feature is available for channels with Decisioning support.
        >
        >AEM Content Fragments in Decisioning are available to customers integrating Adobe Experience Manager **as a Cloud Service** or **Managed Services** with Adobe Journey Optimizer. [Learn more](../integrations/aem-fragments-gs.md)

        For prerequisites and guardrails, refer to [Use AEM Content Fragments with Experience Decisioning](../integrations/aem-fragments.md#aem-decisioning).

1. Once the decision item's attributes are defined, click **[!UICONTROL Next]**.

## Configure the decision item's eligibility {#eligibility}

>[!CONTEXTUALHELP]
>id="ajo_exd_item_constraints"
>title="Add audiences or decision rules"
>abstract="By default, all profiles are eligible to receive the decision item, but you can use audiences or rules to restrict the item to specific profiles only."

<!--
>"additional-url="https://experienceleague.adobe.com/en/docs/journey-optimizer/using/audiences-profiles-identities/audiences/about-audiences" text="Use audiences"
>additional-url="https://experienceleague.adobe.com/en/docs/journey-optimizer/using/decisioning/experience-decisioning/rules" text="Use decision rules"
-->


By default, all profiles will be eligible to receive the decision item, but you can use audiences or rules to restrict the item to specific profiles only, both solutions corresponding to different usages. Expand the section below for more information:

+++Using audiences vs decision rules

Basically, the output of an audience is a list of profiles, whereas a decision rule is a function executed on demand against a single profile during the decisioning process.

* **Audiences**: On one hand, audiences are a group of Adobe Experience Platform profiles that match a certain logic based on profile attributes and experience events. However, Offer Management does not recompute the audience, which may not be up-to-date when presenting the offer.

* **Decision rules**: On the other hand, a decision rule is based on data available in Adobe Experience Platform and determines to whom an offer can be shown. Once selected in an offer or a decision for a given placement, the rule is executed every single time a decision is made, which ensures that each profile gets the latest and the best offer.

+++

* To limit the presentation of the decision item to the members of one or several Adobe Experience Platform audiences, select the **[!UICONTROL Visitors who fall into one or multiple audiences]** option, then add one or several audiences from the left pane and combine them using the **[!UICONTROL And]** / **[!UICONTROL Or]** logical operators. [Learn more about audiences](../audience/about-audiences.md)

    ![Decision item eligibility section showing audience selection options](assets/item-constraints.png)

* To associate a specific decision rule to the decision item, select **[!UICONTROL By rule]**, then drag the desired rule from the left pane into the central area. [Learn more about decision rules](rules.md)

When you select audiences or decision rules, you can see information on the estimated qualified profiles. Click **[!UICONTROL Refresh]** to update data.

>[!NOTE]
>
>Profile estimates are unavailable when rule parameters include data not in the profile such as context data. For example, an eligibility rule that requires the current weather to be ≥80 degrees.

## Set capping rules {#capping}

>[!CONTEXTUALHELP]
>id="ajo_exd_item_capping_expression"
>title="Expression"
>abstract="Rather than using a static value for the capping threshold, you can define your own expression. This allows you to calculate the threshold dynamically using decision attributes and/or external attributes from an Adobe Experience Platform dataset.<br/><br/>Capping rule **expressions** are currently available as a Limited Availability to all users. They are supported only for the **[!UICONTROL In total]** capping type."

>[!CONTEXTUALHELP]
>id="ajo_exd_item_capping_scope"
>title="Capping scope"
>abstract="Define how the capping rule applies across placements. By default, a single cap is applied regardless of placement. Select **Each placement** to track capping independently per placement, or **Specific placement** to restrict capping to selected placements only. Note that **Specific placement** capping is only supported for the Web and Email channels."

Capping is used as a constraint to define the maximum number of times an offer item can be presented. Limiting the number of times users get specific offers allows you to avoid over-solicitating your customers and thus to optimize each touchpoint with the best offer. You can create up to 10 cappings for a given decision item.

![Decision item showing the capping rules panel with a Create capping button](assets/item-capping.png){width="80%"}

>[!NOTE]
>
>
>The capping counter value can take up to 3 seconds to update. For example, let's say you are displaying a web banner showcasing an offer on your website. If a given user browses to the next page of your website in less than 3 seconds, the counter value will not be incremented for that user.

When configuring capping rules, you can reference attributes stored in Adobe Experience Platform datasets to define thresholds. To use a dataset, select it in the **[!UICONTROL Dataset]** section. [Learn how to use Adobe Experience Platform data for Decisioning](../experience-decisioning/aep-data-exd.md)

![Dataset selection field in the capping configuration for referencing Adobe Experience Platform attributes as thresholds](assets/exd-lookup-capping.png){width="80%"}

To set capping rules for the decision item, follow the steps detailed below.

1. Define which **[!UICONTROL Capping event]** will be taken into account to increase the counter.

    ![Create capping rule form showing capping event, scope, type, threshold, and reset frequency settings](assets/item-capping-event.png){width="80%"}

    * **[!UICONTROL Decision event]** (default value): Maximum number of times an offer can be presented.
    * **[!UICONTROL Impression]** (inbound channels only): Maximum number of times the offer can be displayed to a user.
    * **[!UICONTROL Clicks]**: Maximum number of times the decision item can be clicked by a user.
    * **[!UICONTROL Custom event]**: Cap based on business or behavioral experience events that you track in Adobe Experience Platform—for example, redemptions, purchases, or cart checkouts. Custom event capping uses [Adobe Experience Platform XDM](https://experienceleague.adobe.com/docs/experience-platform/xdm/home.html){target="_blank"} experience events that you ingest. In the dropdown, you map the specific experience event that should drive the cap so the capping counter increments each time that event is received. Capping by channel delivery events such as email send is not supported: Custom Event applies only to experience events you ingest, not to delivery or send events.

    +++Capping for the Push channel

    Standard **[!UICONTROL Clicks]** and **[!UICONTROL Impression]** capping are not supported for the Push channel. To cap offers delivered via Push, use **[!UICONTROL Custom event]** capping and set the event type to **Push Tracking Application Opened** or **Push Tracking Custom Action**.

    For push notifications, tracking events from the mobile channel include the Experience Cloud ID (ECID). It is recommended to use ECID in the Campaign or Journey configuration to maintain identity consistency and ensure capping works as expected.

    ![Push capping configuration showing Custom event option with Push Tracking event type selection](assets/push-capping.png)

    +++

    +++Tracking capping events (schema and data collection)

    For all capping events except decision event, the decision management feedback may not be automatically collected, which could result in the capping counter not being correctly incremented. To make sure each capping event is tracked and accounted for in the capping counter, ensure that the schema used to collect experience events includes the correct field group for that event. Detailed information on data collection is available in Journey Optimizer Decision management documentation:
    * [Decision management data collection](data-collection/data-collection.md)
    * [Configure data collection](data-collection/schema-requirement.md)

    Capping counters are keyed by the primary identity (namespace and value) that the Edge receives. Use the same primary identity for the experience events you send and for the decision requests, for example ECID for both. If they differ, separate counters are created and the capping rule is not enforced.

    For a custom event capping rule, the event path must match the experience event as it is collected. If it does not match, the event is not counted, so the capping counter is not incremented and the decision item is not suppressed.

    +++

    >[!IMPORTANT]
    >
    >If you use the Adobe Experience Platform Web SDK to render offers on your web pages, impression and click events are not collected automatically. Your implementation must send `decisioning.propositionDisplay` and `decisioning.propositionInteract` events. Include the tracking token in interaction events, and in display events if you display only some of the items. [Learn how to configure data collection](data-collection/schema-requirement.md)

1. Use the **[!UICONTROL Capping scope]** section to define how the capping rule applies across placements. [Learn more about placements](placements.md#about)

    ![Capping scope section showing Offer level, Each placement, and Specific placement radio options](assets/item-capping-scope.png){width="70%"}

    * **[!UICONTROL Offer level]** (default): The cap applies per offer, regardless of the placement where it is displayed. The same offer shown in multiple placements counts once per decision event.
    * **[!UICONTROL Each placement]**: The cap applies to every placement this offer appears in. Each placement maintains its own capping counter, and new placements are tracked automatically the first time they are seen. For example, if an offer appears in a Hero Banner and a Sidebar, each placement tracks impressions independently — capping the offer in one placement does not affect the other.
    * **[!UICONTROL Specific placement]**: The cap applies only when the offer is displayed in selected placements.
    
        >[!CAUTION]
        >
        >**Specific placement** capping is only supported for the **Web** and **Email** channels. It is not available for Code-based experience, Mobile message, Push, or Direct mail channels.
    
        Click **[!UICONTROL Select placement]** to pick which placement to cap. Other placements pass through uncapped. For example, if you select the Hero Banner placement with a cap of 3 impressions per day, the offer stops appearing in the Hero Banner after 3 impressions but remains eligible in all other placements.

        ![Specific placement capping scope selected, showing the Select placements button and selected placement tags](assets/item-capping-scope-specific.png){width="75%"}

    >[!NOTE]
    >
    >Placement-level capping does not apply to offers capped using rules based on Adobe Experience Platform data.

1. Choose the capping type:

    * Select **[!UICONTROL In total]** to define how many times the item can be proposed across the combined target audience, meaning across all users. For example, if you are an electronics retailer having a 'TV doorbuster deal', you want the offer to be only returned 200 times across all profiles.

    * Select **[!UICONTROL Per profile]** to define how many times the offer can be proposed to the same user. For example, if you are a bank with a 'Platinum credit card' offer, you do not want this offer to be shown more than 5 times per profile. Indeed, you believe that if the user has seen the offer 5 times and not acted on it, they have a higher chance to act on the next best offer.

1. Define the capping threshold. To do so, you can either enter a static value, or calculate the threshold using an expression. Expand the sections below for more details.

    +++Static threshold

    In the **[!UICONTROL Capping count limit]** field, specify the number of times the offer can be presented to all users or per profiles, depending on the selected capping type. The number must be an integer greater than 0.

    For example, you defined a custom capping event such as the number of checkouts is taken into account. If you enter 10 in the **[!UICONTROL Capping count limit]** field, no more offers will be sent after 10 checkouts.

    +++

    +++Expression threshold

    Rather than using a static value for the capping threshold, you can define your own expression. This allows you to calculate the threshold dynamically using decision attributes and/or external attributes from an Adobe Experience Platform dataset.

    For example, a marketer may decide to add a multiplier to adjust exposure. For instance, they could multiply the available inventory by two, allowing the offer to be shown to twice as many customers as units available. This approach anticipates that not all customers will convert, ensuring better reach without overselling.
    
    >[!NOTE]
    >
    >Capping rule **expressions** are currently available as a Limited Availability to all users. They are supported only for the **[!UICONTROL In total]** capping type.
    
    To use an expression, enable the **[!UICONTROL Expression]** option then edit the expression as desired.

    ![Expression editor for defining a dynamic capping threshold using decision or dataset attributes](assets/exd-lookup-capping-expression.png)

    +++

1. In the **[!UICONTROL Reset capping frequency]** drop-down list, set the frequency at which the capping counter is reset. To do this, define the time period for the counting (daily, weekly or monthly) and enter the number of days/weeks/months of your choice. For example, if you want the capping count to be reset every 2 weeks, select **[!UICONTROL Weekly]** from the corresponding drop-down list and type **2** in the other field.

    * The frequency capping counter reset happens at **12am UTC**, on the day that you defined or on the first day of the week/month when applicable. The week start day is **Sunday**. Any duration you choose cannot exceed **2 years** (i.e. the corresponding number of months, weeks or days).
    
    * After publishing your decision item, you will not be able to change the time period (monthly, weekly or daily) you selected for the frequency. You can still edit the frequency capping if the item has the **[!UICONTROL Draft]** status and was never published before with frequency capping enabled.

    * There may be a buffer time of up to 15 minutes before events are counted toward frequency capping constraints, either when the decision item is approved, or when the capping is created - whichever occurs last.

    * Capping is enforced only when the decision item is approved. A decision item in **[!UICONTROL Draft]** status is not capped.

    * Daily capping works only when the journey or campaign uses the highest priority identity namespace defined in the sandbox. With another namespace, profiles can receive the offer more often than the daily cap allows.

1. Click **[!UICONTROL Create]** to confirm the capping rule creation.

1. You can create up to 10 rules for a single decision item. To do so, click the **[!UICONTROL Create capping]** button and repeat the steps above.

    ![Decision item showing multiple capping rules listed with a Create capping button to add more](assets/item-capping-rules.png)

To follow an end-to-end example of impression-based capping on a web page, see the [frequency capping tutorial](https://experienceleague.adobe.com/en/docs/journey-optimizer-learn/frequency-capping-in-ajod/introduction){target="_blank"}.

<!--
* Identifying how many times a given customer has been shown a decision item. 
If a marketer wants to determine how many times a specific customer has been shown an offer, they can do that. Go to Profiles menu, Attributes tab. You'll see all counter values. The alphanumeric string is associated to the offer. To make the map, go to an item, in the URL check the last alphanumeric strings. D stands for day, w stands for week, m for month. "Ce" custom event
-->

>[!BEGINSHADEBOX]

![Coworker icon](../start/assets/coworker-icon.png){width="20"} **Ask Coworker** - If you have access to Coworker, you can also create frequency capping expressions with the **Decisioning Rule Workflow** skill.

Try this prompt: *Create a capping rule that counts click events.*

[Explore Coworker skills for Decisioning](experience-decisioning-coworker-skills.md#rules-ranking)

>[!ENDSHADEBOX]

## Review and approve the decision item {#approve}

To review, save, and approve your decision item, follow these steps:

1. Once the decision item's eligibility and capping rules are defined, click **[!UICONTROL Next]** to review and save the item.

1. The decision item now appears in the list, with the **[!UICONTROL Draft]** status. When it is ready to be presented to profiles, click the ellipsis button and select **[!UICONTROL Approve]**. 

    ![Decision items list with ellipsis menu open showing the Approve option](assets/item-approve.png)

## Manage decision items {#manage}

From the decision items list, you can edit a decision item, change its status (**Draft**, **Approved**, **Archived**), duplicate or delete it.

To modify a decision item, open it, make your modifications and save it.

Selecting a decision item or clicking the ellipsis button enables the actions described below.

* **[!UICONTROL Approve]**: Sets the decision item's status to Approved.
* **[!UICONTROL Undo approve]**: Sets the decision item's status back to **[!UICONTROL Draft]**.
* **[!UICONTROL Duplicate]**: Creates a decision item with identical attributes and constraints. By default, the new item has the **[!UICONTROL Draft]** status.
* **[!UICONTROL Delete]**: Removes the decision item from the list.

    >[!IMPORTANT]
    >
    >Once deleted, the decision item and its content are not accessible anymore. This action cannot be undone. 

    Approved offer items cannot be deleted if they are used in a collection or a decision. To delete them, change their status to "Draft". To do so, click the ellipsis button and select **[!UICONTROL Undo approve]**.

    ![Decision item ellipsis menu showing the Undo approve option](assets/item-undo.png)

* **[!UICONTROL Archive]**: Sets the decision item status to **[!UICONTROL Archived]**. The decision item is still available from the list, but you cannot set its status back to **[!UICONTROL Draft]** or **[!UICONTROL Approved]**. You can only duplicate or delete it.

>[!BEGINSHADEBOX]

![Coworker icon](../start/assets/coworker-icon.png){width="20"} **Ask Coworker** - If you have access to Coworker, you can also create, update, approve, archive, and delete decision items with the **Decisioning Offer Item Workflow** skill.

Try this prompt: *Create a decision item for a 20% off summer sale offer.*

[Explore Coworker skills for Decisioning](experience-decisioning-coworker-skills.md#decisioning-offer-item-workflow)

>[!ENDSHADEBOX]

{{$include /help/_includes/do-not-localize/experience-decisioning/ai-augmented-items.md}}
