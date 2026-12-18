---
solution: Journey Optimizer
product: journey optimizer
title: Use audience enrichment attributes
description: Learn how to use enrichment attributes from composition workflows, custom uploads, and Federated Audience Composition in journeys and messages
feature: Audiences, Profiles
topic: Content Management
role: User
level: Beginner
exl-id: 3ec496ba-7555-49e2-992c-403c33302a90
TQID: 'https://experienceleague.adobe.com/Tf-a0MQ4SBclyiXPLohyD1rr-7rHq9ASNuaKN10anyw'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: baecb07f-ce89-4ebb-9cd9-0f7c053f944f
    internal-label: Journey management
  - id: d2971708-e780-44bb-9e2a-72f139796afd
    internal-label: Customer
subfeature_v2:
  - id: b32bb433-f8c6-4931-8e52-e657230a3bf2
    internal-label: Audiences
  - id: ef9a83ca-eefa-47cf-aa34-f1a34715583a
    internal-label: Profiles
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
topic_v2:
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
  - id: eddd9b14-83bd-4ff4-9072-54a4a484abb7
    internal-label: Administration
---
# Use audience enrichment attributes {#enrichment}

>[!BEGINSHADEBOX]

**On this page:** Learn how to use audience enrichment attributes from composition workflows, custom uploads, and Federated Audience Composition to create journey paths and personalize messages in Adobe Journey Optimizer.

>[!ENDSHADEBOX]

When targeting an audience generated using composition workflows, custom (CSV file) audience, or Federated Audience Composition, you can use enrichment attributes from these audiences to build your journey and personalize your messages.

## Considerations {#considerations}

* **CSV audiences uploaded before October 1, 2024**: These audiences are not eligible for personalization. To use attributes from these audiences and fully use this feature, re-create and re-upload any external CSV audience imported before this date.

* **Consent policies**: Consent policies do not support enrichment attributes. Therefore, any consent policy rules should be based only on attributes found in the profile.

* **Enrichment attributes in the personalization editor**: The system requires a custom field group under a profile-enabled schema to generate the tenant namespace in the union schema. If it is missing, the enrichment attributes are not available in the personalization editor. To make them available for personalization, add a custom field group to any profile-enabled schema.
* **External audiences created through the API**: You can use enrichment attributes from external audiences created through the [External Audience API](https://experienceleague.adobe.com/en/docs/experience-platform/segmentation/tutorials/create-external-audience){target="_blank"}. You can provide your own audience ID when you create the audience. It does not need to match the ID that Adobe Experience Platform assigns to the audience.

## Use enrichment attributes {#use-enrichment-attributes}

Here are the actions you can perform using audiences' enrichment attributes:

* **Create multiple paths in a journey** based on rules that leverage the targeted audience's enrichment attributes. To do this, target the audience using a [Read audience](../building-journeys/read-audience.md) activity, then create rules in an [Optimize](../building-journeys/optimize.md) activity based on the audience's enrichment attributes.

    ![Add an expression dialog with a condition on an audience enrichment attribute](assets/audience-enrichment-attribute-condition.png){width="70%" zoomable="yes"}

* **Personalize your messages** in journeys or campaigns by adding enrichment attributes from the targeted audience in the personalization editor. [Learn how to work with the personalization editor](../personalization/personalization-build-expressions.md).

    ![Message personalization editor with an audience enrichment attribute added](assets/audience-enrichment-attribute-perso.png){width="70%" zoomable="yes"}

* **Set custom action parameters** in journeys by adding enrichment attributes from the targeted audience in the advanced expression editor. [Learn how to use custom actions](../building-journeys/using-custom-actions.md).

* **Route profiles with targeting rules** in a journey, by using the enrichment attributes of an audience created with audience composition in the **[!UICONTROL Targeting rule]** method of an [Optimize](../building-journeys/optimize.md) activity (Limited Availability). [Learn how to use enrichment attributes in targeting rules](#rules)

* **Build decision rules** in Decisioning by using the enrichment attributes of an audience created with audience composition (Limited Availability). [Learn how to use enrichment attributes in decision rules](#rules)

## Add enrichment attributes from audience composition to a Field Group {#field-group}

To use enrichment attributes from audiences created using composition workflows, ensure that they are added to a Field Group within the built-in [Adobe Experience Platform data source](../datasource/adobe-experience-platform-data-source.md).

1. In the **[!UICONTROL Administration]** menu section, select **[!UICONTROL Configurations]**.
1. In the **[!UICONTROL Data Sources]** section, select **[!UICONTROL Manage]**.
1. Select **[!UICONTROL Adobe Experience Platform]** and create or edit a Field Group.
1. In the schema selector, select the appropriate schema. The name of the schema will follow this format: 'Schema for audienceId:' + the ID of the audience. You can find the ID of the audience on the audience details screen in the audience inventory.
1. Open the field selector, find the enrichment attributes you want to add, and select the check box next to them.
1. Save your changes.
1. Once enrichment attributes are added to a Field Group, you can use them in Journey Optimizer at the locations listed above.

Detailed information on data sources is available in these sections:

* [Work with the Adobe Experience Platform data source](../datasource/adobe-experience-platform-data-source.md)
* [Configure a data source](../datasource/configure-data-sources.md)

## Use enrichment attributes in targeting rules and decision rules {#rules}

>[!AVAILABILITY]
>
>This capability is only available for a set of organizations (Limited Availability). To gain access, contact your Adobe representative.

You can use the enrichment attributes of an audience created with audience composition in the targeting rules of the **[!UICONTROL Optimize]** activity in a journey, and in the decision rules of Decisioning. Your journey paths and decisions can then take into account exactly what qualified a profile for the audience, such as the product or item IDs, without building and maintaining a separate audience for each product or item variation.

* **In a journey**, add an **[!UICONTROL Optimize]** activity, select the **[!UICONTROL Targeting rule]** method, and build your rule. [Learn how to leverage path targeting](../building-journeys/path-targeting.md)

    ![Targeting rule with a condition on an enrichment attribute](assets/audience-enrichment-attribute-targeting-rule.png){width="70%" zoomable="yes"}

* **In Decisioning**, create a decision rule and build it in the rule builder. [Learn how to create rules](../experience-decisioning/rules.md#create)

    ![Decision rule with a condition on an enrichment attribute](assets/audience-enrichment-attribute-decision-rule.png){width="70%" zoomable="yes"}

To find the enrichment attributes in the rule builder, open the **[!UICONTROL Fields]** panel and select the **[!UICONTROL Attributes]** tab. The **[!UICONTROL Browse enrichment schemas]** section lists each audience as **[!UICONTROL Schema for audienceId:]** followed by the audience ID. Select a schema to browse its attributes. The enrichment attributes must first be [added to a Field Group](#field-group).

![Fields panel with the Browse enrichment schemas section](assets/audience-enrichment-attribute-rule-fields.png){width="40%" zoomable="yes"}

This capability is supported in batch and unitary journeys, for outbound channels only. Enrichment attributes are not available in ranking formulas.

## Frequently asked questions {#faq-enrichment}

You will find below Frequently Asked Questions about enrichment attributes.

Need more details? Use the feedback options at the bottom of this page to raise your question, or connect with [Adobe Journey Optimizer community](https://experienceleaguecommunities.adobe.com/t5/adobe-journey-optimizer/ct-p/journey-optimizer?profile.language=en){target="_blank"}.

+++ What are enrichment attributes?

Enrichment attributes are additional attributes that are contextual and specific to an audience. They are not associated with the profile, and are typically used for personalization purposes. 

Enrichment attributes are linked to an audience through an [Enrich activity](https://experienceleague.adobe.com/en/docs/experience-platform/segmentation/ui/audience-composition#enrich-block){target="_blank"} in audience composition or the custom upload process.

+++

+++ Where can I use enrichment attributes within Journey Optimizer?

Enrichment attributes from audiences can be used in the following areas. [Learn how to use audiences enrichment attributes](#enrichment)

* Optimize activity, Condition method (Journeys)
* Optimize activity, Targeting rule method (Journeys) - Limited Availability, audiences created with audience composition
* Custom action attributes (Journeys)
* Message personalization (Journeys and campaigns)
* Decision rules (Decisioning) - Limited Availability, audiences created with audience composition

[Learn how to use enrichment attributes in targeting rules](#rules)

+++

+++ Can I use enrichment attributes in ranking formulas?

No. You can use enrichment attributes in the targeting rules of the Optimize activity and in decision rules, but they are not available in ranking formulas.

+++

+++ How do I enable enrichment attributes in Journeys?

To use enrichment attributes from audiences created using composition workflows, ensure they are added to a Field Group within the built-in Adobe Experience Platform data source. Information on how to add enrichment attributes to a Field Group is available in [this section](#field-group).

+++

+++ Are enrichment attribute values updated after a journey starts?

Currently, no. Even after wait or event nodes, enrichment attribute values remain the same as they were when the journey started.

+++

+++ Why is a custom-upload enrichment attribute unavailable in a journey?

Audience ingestion completion does not confirm that an enrichment attribute is available in journey authoring. The typical timing for audience availability does not specify when custom-upload enrichment attributes become available. [Learn about audience activation timing](target-audiences.md#activation).

Also note that journey test mode does not support custom upload attribute enrichment, and preview and proof are not supported for custom upload or Federated Audience Composition audiences. [Learn about test mode limitations](../building-journeys/testing-the-journey.md#important_notes) and [audience guardrails](target-audiences.md#guardrails).

Check that:
* The audience exists, and your account has permission to access and use it.
* The [!UICONTROL Read audience] activity selects the same audience that the condition expression references. If your setup uses a field group, confirm it references enrichment attributes from that same audience.

The "Enriched audience not found" message is ambiguous and does not identify a single root cause. If it persists after these checks, contact Adobe support with the audience and journey details.

+++

{{$include /help/_includes/do-not-localize/audience/ai-augmented-enrichment-attributes.md}}
