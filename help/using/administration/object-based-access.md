---
solution: Journey Optimizer
product: journey optimizer
title: Object level access control
description: Learn about Object level access control that lets you define authorizations to manage data access to a selection of objects
feature: Access Management
topic: Administration
role: Admin, Developer
level: Experienced
keywords: object, level, access, control, labels, olac, authorization
exl-id: 02ccdd95-426c-4b61-9834-7f2dcd5abdbb
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: b856530c-d60b-42d8-a19d-df2dfd7fe62a
    internal-label: Access control
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
subfeature_v2:
  - id: d712382d-29ef-487a-93a7-cbebdd2ef24a
    internal-label: Access management
role_v2:
  - id: c66ffd68-0f65-42bb-aa23-b4020f12e0bd
    internal-label: Admin
  - id: ff6a42d2-313e-452e-93a6-792e4fad9ff8
    internal-label: Developer
level_v2:
  - id: d378ca77-2da1-4f39-ad92-1917fe974a38
    internal-label: Experienced
---
# Object level access control {#object-level-access}

>[!BEGINSHADEBOX]

**On this page:** Use object level access control to restrict individual objects such as journeys, campaigns, and offers with access labels, so you can keep sensitive content and personal data limited to authorized users.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_olac_manage_access"
>title="Access management labels"
>abstract="You can limit the access to an object based on access labels. This approach protects sensitive digital assets from unauthorized users and ensures further protection of personal data. **Make sure to select only labels you have permission for.**"

You can limit the access to an object based on access labels. This approach protects sensitive digital assets from unauthorized users and ensures further protection of personal data.

The Object level access control (OLAC) capability allows you to define authorizations to manage data access for a selection of objects:

* Journey 
* Campaign
* Template
* Fragment
* Landing page
* Offer
* Static offer collection
* Offer decision
* Channel configuration
* IP warmup plan


## Prerequisites {#prereq-labels}

To be able to [create labels](#create-labels), you must belong to a role with the **[!UICONTROL Manage usage labels]** permission.

To be able to [assign labels](#assign-labels), you must belong to a role with a **Manage** permission i.e., [!DNL Manage journeys], [!DNL Manage campaigns], or [!DNL Manage decisions]. Without this permission, the **[!UICONTROL Manage access]** button is greyed out.

In addition, to assign labels to journeys, your role must include either the **[!DNL Manage segments]** or the **[!DNL Manage schemas]** permission. 

Learn more about permissions in [this section](../administration/permissions.md).

## Create labels {#create-labels}

**[!UICONTROL Labels]** allow you to categorize datasets and fields according to usage policies that apply to that data. **[!UICONTROL Labels]** can be applied at any time, providing flexibility in how you govern data.

Use labels to provide access to users, and enforce data governance and consent policies. These governance labels can affect downstream consumption.

You can create labels in the [!DNL Permissions] product. For more details, refer to [Adobe Experience Platform documentation](https://experienceleague.adobe.com/docs/experience-platform/access-control/abac/permissions-ui/labels.html){target="_blank"}. 

You can also create **[!UICONTROL Labels]** directly in Journey Optimizer. To create a label, follow these steps:

1. From an Adobe Journey Optimizer object, such as a newly created **[!UICONTROL Campaign]**, click the **[!UICONTROL Manage access]** button.

    ![Manage access button in Adobe Journey Optimizer](assets/olac_1.png)

1. From the **[!UICONTROL Manage access]** window, click **[!UICONTROL Create label]**.

    ![Manage access dialog with the Create label button](assets/olac_2.png)

1. Configure your label. You must specify:

    * **[!UICONTROL Name]**
    * **[!UICONTROL Friendly name]**
    * **[!UICONTROL Description]**

    ![Label configuration fields](assets/olac_3.png)

1. Click **[!UICONTROL Create]** to save your **[!UICONTROL Label]**.

Your newly created **[!UICONTROL Label]** is now available in the list. If needed, you can modify it in the [!DNL Permissions] product.

## Assign labels {#assign-labels}

To assign custom or core data usage labels to your Journey Optimizer objects:

1. From an Adobe Journey Optimizer object, such as a newly created **[!UICONTROL Campaign]**, click the **[!UICONTROL Manage access]** button.

    ![Manage access button in Adobe Journey Optimizer](assets/olac_1.png)

1. From the **[!UICONTROL Manage access]** window, select your custom or core data usage label(s) to manage access to this object. 

    For more information on core data usage labels, refer to [this page](https://experienceleague.adobe.com/docs/experience-platform/data-governance/labels/reference.html){target="_blank"}.

    ![Manage access dialog with a custom label selected](assets/olac_4.png)

1. Click **[!UICONTROL Save]** to apply this label restriction. 

To access this object, users must have the specific **[!UICONTROL Label]** included in their **[!UICONTROL Roles]**. For example, a user with the C1 label will only have access to C1-labeled or unlabeled objects.

For more details on how to assign a **[!UICONTROL Label]** to a **[!UICONTROL Role]**, refer to [this page](https://experienceleague.adobe.com/docs/experience-platform/access-control/abac/permissions-ui/permissions.html#manage-labels-for-a-role){target="_blank"}.

{{$include /help/_includes/do-not-localize/administration/ai-augmented-object-based-access.md}}
