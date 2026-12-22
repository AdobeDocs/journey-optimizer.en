---
solution: Journey Optimizer
product: journey optimizer
title: Data Governance
description: Define a governance policy linked to a label and a marketing action
feature: Journeys, Actions, Custom Actions, Privacy
topic: Administration
role: Developer, Admin
level: Experienced
keywords: data, governance, DULE, labels, labelling, platform, policy
exl-id: be3efd3b-35d5-4cf7-9015-29d1e305355d
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: ad78185d-8f79-40ad-9bad-cbde74af74ee
    internal-label: Guardrails and limitations
  - id: d998adac-2f81-400b-a669-d07bb196e4eb
    internal-label: Journeys
  - id: 2cb9b022-32b0-573b-a511-d091a4f355fb
    internal-label: Actions
  - id: 9bb0ff1a-29d5-5edf-a6a2-8ec9c30e28c8
    internal-label: Privacy
  - id: b3538224-471e-4c63-a444-9b19d89ae29c
    internal-label: Activities
subfeature_v2:
  - id: cfba2953-2ce9-4b00-a00c-71cd338ae63f
    internal-label: Custom actions
role_v2:
  - id: ff6a42d2-313e-452e-93a6-792e4fad9ff8
    internal-label: Developer
  - id: c66ffd68-0f65-42bb-aa23-b4020f12e0bd
    internal-label: Admin
level_v2:
  - id: d378ca77-2da1-4f39-ad92-1917fe974a38
    internal-label: Experienced
---
# Data Governance {#restrict-fields}

>[!BEGINSHADEBOX]

**On this page:** Protect sensitive data by creating governance policies that link labels to marketing actions, then applying them to journeys, campaigns, and custom actions so restricted fields cannot be shared externally.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_data_governance_policy_violation"
>title="Data Governance policy violation"
>abstract="If the system identifies a restricted field in a journey/campaign, or a custom action, an error is displayed preventing you from publishing it. Use the data lineage diagram in this dialog to understand what other configuration changes need to be made before you can activate your journey or campaign."

## Get started with data governance policies {#gs}

With its [Data Usage Labelling and Enforcement (DULE) governance](https://experienceleague.adobe.com/docs/experience-platform/data-governance/home.html){target="_blank"} framework, Adobe Experience Platform allows you to manage and enforce data governance policies across your channels by **labelling your fields** and creating **marketing actions** for each channel.

Once labels and marketing actions are defined, you can create **data governance policies** that link these two elements. For example, you can set up a policy that associates an "ePHI" label with an "email targeting" marketing action, ensuring that fields labeled as "ePHI" are not used to personalize email messages. [Learn how to create data governance policies](#policy) 

After you have created the governance policies, you can apply the marketing actions to your journeys/campaigns and journeys custom actions.
[Learn how to apply marketing actions in Journey Optimizer](#apply-marketing-actions)

>[!IMPORTANT]
>
>DULE policy enforcement only applies to **profile attributes**. Event-based fields (context attributes), such as journey event fields, are not supported by DULE policies. Labels applied to event fields in the UI will have no effect and will not restrict data usage.

When building a journey or campaign, after selecting a channel configuration or adding a custom action, the system verifies if the marketing action in the message channel configuration or the custom action is part of a data governance policy. If so, the system checks whether any fields from the targeted audience or message personalization are labeled and restricted by the policy. If such a label is detected, publishing the journey or campaign is blocked. [Learn how to detect data governance policy violation](#violation)

## Create labels and marketing actions {#labels-marketing-actions}

The first step to enforce data governance policy is to create labels and attach them to fields for which you want to restrict usage, and marketing actions for each of your channels.

1. In the left menu, under **Privacy**, click **Policies**.

1. Select the **Labels** tab and click **Create label**.

1. Define a name and friendly name for your label. For example, _ePHI1_.

1. In the left menu, under **Data management**, click **Schemas**, and click the **Apply access and data governance labels** button. Select your schema and field (for example "blood type") and select the label previously created, _ePHI1_ in our example.

    ![Apply access and data governance labels dialog with the ePHI1 label selected](assets/action-privacy3.png)

    >[!NOTE]
    >
    >Labels can only be applied to **profile attribute fields**. Event-based fields (e.g. journey context event fields) are not supported: labels applied to those fields will not restrict data usage.

1. Go back to the **Policies** menu, select the **Marketing action** tab and click **Create marketing action**. We recommend that you create one marketing action for each channel and each third-party custom action used in your journeys. For example, let us create a _Slack marketing action_ which will be used for your Slack custom action.

    ![Create marketing action dialog on the Marketing actions tab of Policies](assets/action-privacy4.png)

## Create a data governance policy {#policy}

Now that labels and marketing actions have been created, you can link them together into data governance policies. To do so, select the **Browse** tab, click **Create policy** and select **Data governance policy**. Select your label (_ePHI1_) and marketing action (_Slack marketing action_).

![Review step of the Create policy workflow with policy details and summary](assets/action-privacy5.png)

When you will use, in a journey, your Slack custom action configured with the _Slack marketing action_, the associated policy will be leveraged. 

## Apply marketing actions in Journey Optimizer {#apply-marketing-actions}

In order for data governance policies to be enforced in Journey Optimizer, you need to apply marketing actions to your journeys, campaigns, or custom actions.

### Apply marketing actions to journeys and campaigns {#journeys-campaigns}

After you have created governance policies, you must apply the relevant marketing actions to your Journey Optimizer **channel configurations**. To do this, follow these steps:

1. Access the **[!UICONTROL Channels]** > **[!UICONTROL General settings]** > **[!UICONTROL Channel configurations]** menu.

1. Open an existing channel configuration or create a new one.

1. In the **[!UICONTROL Marketing action]** field, select the marketing action(s) to associate to the journeys/campaigns using this configuration. All consent and data governance policies associated with the marketing action are leveraged in order to respect the preferences of your customers and the restrictions set up for sensitive fields. [Learn more](../action/consent.md#surface-marketing-actions)

    ![Create channel configuration page with the Marketing action field](../privacy/assets/governance-channel-configuration.png)

1. Complete the channel configuration setup then save it. [Learn how to set up channel configuration](../configuration/channel-surfaces.md).

1. When creating a message in your journey or campaign, select the relevant channel configuration. Complete the configuration of your journey or campaign and save it.

Before activating the journey or campaign, the system verifies if the marketing action in the selected channel configuration is part of a data governance policy. If so, the system checks whether any fields from the targeted audience or message personalization are labeled and restricted by the policy. 

If the system identifies a restricted field, an error is displayed preventing you from publishing the journey or the campaign. [Learn how to detect governance policy violation](#violation) 

![Policy violation check flow that blocks or allows journey or campaign activation](assets/governance-policy-schema.png){zoomable="yes"}

*Policy violation analysis steps for journeys and campaigns*

### Apply marketing action to custom actions {#custom-actions}

>[!NOTE]
>
>Campaign v7/v8 and Campaign Standard journeys actions are not supported.

Let us take the example of the blood type field that you need to restrict from being exported to a third-party using custom actions. To do so, you need to apply the marketing action to your custom action, and then build your journey and add your custom action in it.

1. In the left menu, under **Administration**, click **Configurations** and select **Actions**.

1. Open your Slack custom action. When configuring a custom action, two fields can be used for data governance.

    ![Custom action configuration pane with its data governance fields](assets/action-privacy6.png)

    * The **Channel** field allows you to select the channel related to this custom action. It prefills the **Required marketing action** field with the default marketing action for the selected channel. If you select **other**, no marketing action will be defined by default. In our example, we select the channel **other**.

    * The **Required marketing action** allows you to define the marketing action related to your custom action. For example, if you use that custom action to send emails using a third-party, you can select **Email targeting**. In our example, we select the _Slack marketing action_. The governance policies associated to that marketing action are retrieved and leveraged.

    The other steps for configuring a custom action are detailed in [this section](../action/about-custom-action-configuration.md#consent-management).  

1. In the left menu, under **Journey management**, click **Journeys**.

1. Create your journey and add your custom action. When adding the custom action in a journey, several options allow you to manage data governance. Click the **Show read-only fields** to display all parameters.

    ![Custom action pane in a journey with the Access and privacy configuration section](assets/action-privacy7.png)

    * The **Channel** and **Required marketing action**, defined when configuring the custom action, are displayed at the top of the screen. You cannot modify these fields.

    * You can define an **Additional marketing action** to set the type of custom action. This allows you to define the purpose of the custom action in this journey. In addition to the required marketing action, which is usually specific to a channel, you can define an additional marketing action which will be specific to the custom action in this particular journey. For example: a workout communication, a newsletter, a fitness communication, etc. Both the required marketing action and the additional marketing action will apply. In our example, we do not use an additional marketing action.

If one of the fields labelled _ePHI1_ (the blood type field in our example) is detected in the action parameters, an error is displayed, preventing you from publishing the journey. [Learn how to detect governance policy violation](#violation)

![Policy violation check flow that blocks or allows a journey with a custom action](assets/governance-policy-custom-action-schema.png){zoomable="yes"}

*Policy violation analysis steps for journeys custom actions*

## Detect policy violation {#violation}

If the system identifies a restricted field in a journey/campaign, or a custom action, an error is displayed preventing you from publishing it.

Errors are visible from the **[!UICONTROL Alerts]** button. Select the error to display detailed information on the data governance policy violation that happened.

![Data governance policy violation detected dialog with violation summary and lineage](assets/action-privacy8.png)

This dialog indicates that the current journey/campaign configuration violates an existing data governance policy. Use the data lineage diagram to understand what other configuration changes need to be made before you can activate your journey or campaign.

Detailed information is available in the [data usage policy violation documentation](https://experienceleague.adobe.com/en/docs/experience-platform/data-governance/enforcement/auto-enforcement#data-usage-violation){_blank}.

{{$include /help/_includes/do-not-localize/action/ai-augmented-action-privacy.md}}
