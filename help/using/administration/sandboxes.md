---
solution: Journey Optimizer
product: journey optimizer
title: Use and assign sandboxes
description: Learn how to manage sandboxes
feature: Sandboxes
topic: Administration
role: Admin, Developer
level: Experienced
keywords: sandboxes, virtual, environments, organization, platform
exl-id: 14f80d5d-0840-4b79-9922-6d557a7e1247
TQID: 'https://experienceleague.adobe.com/8vcaHkqHeyoP-TZltCkjpBhvZIifuiPbKy-Whoj74Z8'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: bb359667-ec7d-4d4b-8663-5850fc219d32
    internal-label: Administration
  - id: b856530c-d60b-42d8-a19d-df2dfd7fe62a
    internal-label: Access control
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
subfeature_v2:
  - id: d2e8a157-b3b0-4143-9ff3-809bf400be56
    internal-label: Sandboxes
role_v2:
  - id: c66ffd68-0f65-42bb-aa23-b4020f12e0bd
    internal-label: Admin
  - id: ff6a42d2-313e-452e-93a6-792e4fad9ff8
    internal-label: Developer
level_v2:
  - id: d378ca77-2da1-4f39-ad92-1917fe974a38
    internal-label: Experienced
topic_v2:
  - id: cc72dcf1-72e1-48cc-b434-e7c27d62d67c
    internal-label: Accessibility
  - id: eddd9b14-83bd-4ff4-9072-54a4a484abb7
    internal-label: Administration
---
# Use and assign sandboxes {#sandboxes}

>[!BEGINSHADEBOX]

**On this page:** Use and assign sandboxes to partition your Adobe Journey Optimizer instance into isolated environments, so you can develop, test, and run in production without affecting other work.

>[!ENDSHADEBOX]

**Sandboxes** are virtual environments that partition your Adobe Journey Optimizer instance into separate, isolated workspaces—for development, testing, or production. You can switch sandboxes with the sandbox switcher in the top-right of the interface, and assign them to roles in **Permissions**. Sandboxes help you experiment safely, assign different access per role, and keep content organized. This page covers how to use and assign sandboxes, configure content access, and—in the [Export objects to another sandbox](../configuration/copy-objects-to-sandbox.md) article—how to copy journeys and templates between sandboxes.

## Use sandboxes {#using-sandbox}

[!DNL Journey Optimizer] allows you to partition your instance into separate virtual environments called sandboxes. Sandboxes are assigned through roles in Permissions. [Learn how to assign sandboxes](permissions.md#create-product-profile).

[!DNL Journey Optimizer] reflects Adobe Experience Platform sandboxes created for a given organization. Adobe Experience Platform sandboxes can be created or reset from your Adobe Experience Platform instance. [Learn more in the Sandbox user guide](https://experienceleague.adobe.com/docs/experience-platform/sandbox/ui/user-guide.html){target="_blank"}.

You can find the sandbox switcher control at the top-right of your screen, next to your organization's name. To switch from one sandbox to another, click the currently active sandbox in the switcher and select another sandbox from the drop-down list.

![Sandbox switcher drop-down at the top right of the home page](assets/sandbox_5.png)

➡️ [Learn more about sandboxes in this video](#video)

## Assign sandboxes {#assign-sandboxes}

>[!IMPORTANT]
>
> Sandbox management can only be carried out by a **[!UICONTROL Product]** or **[!UICONTROL System]** administrator.

You can choose to assign different sandboxes to out-of-the-box or custom **[!UICONTROL Roles]**.

To assign sandboxes:

1. In [!DNL Permissions], from the **[!UICONTROL Roles]** tab, select a **[!UICONTROL Role]**.
    
    ![Roles list in Permissions with the Journey Managers role to select](assets/sandbox_1.png)

1. Click **[!UICONTROL Edit]**.

1. From the **[!UICONTROL Sandboxes]** resource drop-down, select the sandbox which will be assigned to your role.

    ![Sandboxes resource drop-down in the Journey Managers role editor](assets/sandbox_3.png)

1. If needed, click the X icon next to it to remove sandbox access from your **[!UICONTROL Role]**.

    ![Remove button next to a selected sandbox in the role editor](assets/sandbox_4.png)

1. Click **[!UICONTROL Save]**.

## Sandboxes and API calls {#sandboxes-api}

Each Journey Optimizer API call runs against one sandbox. Send the sandbox name in the `x-sandbox-name` header, and make sure the product profile linked to your integration has the required permissions on that sandbox. Use a development sandbox while you test, and then move your objects to production with [sandbox tooling](../configuration/copy-objects-to-sandbox.md). For a complete request, see [Make your first API call](../configuration/first-api-call.md).

## Access to Content {#content-access}

To configure content accessibility, assign a content shared folder to each of your sandboxes. You can create and configure shared folders in the **[!UICONTROL Storage]** tab displayed in the [!DNL Admin Console] for administrators. If you have access to the [!DNL Admin Console] as a system administrator, you can create shared folders and add delegates with different access levels to your shared folders.

![Shared Folders page in the Storage tab of the Admin Console](assets/do-not-localize/content_access.png)

Note that for your content to sync with the correct sandbox, you must follow the same syntax as the sandbox. For example, if your sandbox is called "development," your shared folder should have the same name.

[Learn how to manage shared folders](https://helpx.adobe.com/enterprise/admin-guide.html/enterprise/using/manage-adobe-storage.ug.html){target="_blank"}.

## How-to video {#video}

Understand what sandboxes are and how to distinguish between development and production sandboxes. Learn how to create, reset, and delete sandboxes.

>[!VIDEO](https://video.tv.adobe.com/v/334355?quality=12)

{{$include /help/_includes/do-not-localize/administration/ai-augmented-sandboxes.md}}
