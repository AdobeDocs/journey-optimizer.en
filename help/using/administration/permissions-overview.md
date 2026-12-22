---
solution: Journey Optimizer
product: journey optimizer
title: User management overview
description: Learn how to define and manage permissions
feature: Access Management
topic: Administration
role: Admin, Developer
level: Intermediate
keywords: permissions, rights, restrictions, access, sandbox
exl-id: b8e266b1-d8eb-4c77-9341-9761b82609b0
TQID: 'https://experienceleague.adobe.com/VRUXM-o41h44PxMAKyafwqSHKmduyt48j4sr11Gh-EQ'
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
  - id: d712382d-29ef-487a-93a7-cbebdd2ef24a
    internal-label: Access management
role_v2:
  - id: c66ffd68-0f65-42bb-aa23-b4020f12e0bd
    internal-label: Admin
  - id: ff6a42d2-313e-452e-93a6-792e4fad9ff8
    internal-label: Developer
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
topic_v2:
  - id: a004cc84-67b9-4a33-a3a7-8ec7273ef4dc
    internal-label: Metadata
  - id: eddd9b14-83bd-4ff4-9072-54a4a484abb7
    internal-label: Administration
---
# Get started with access control {#permissions-overview}

>[!BEGINSHADEBOX]

**On this page:** Get familiar with the core access control concepts in Journey Optimizer, including roles, permissions, sandboxes, and object- and attribute-based access control, so you can plan how to grant users the right access.

>[!ENDSHADEBOX]

[!DNL Journey Optimizer] allows you to define and manage the permissions assigned to different users. Permissions are a set of rights and restrictions that authorize or deny access to in-product features and capabilities. 

Access control for [!DNL Journey Optimizer] is provided through **Permissions** in [!DNL Adobe CX Enterprise]. This functionality leverages roles and policies, which link users with permissions and sandboxes.

In order to configure access control for Journey Optimizer, you must have system or product administrator privileges for your organization. The minimum role that can grant or withdraw permissions is a product administrator. Other administrator roles that can manage permissions are system administrators (no restrictions). See the [Adobe Help Center article](https://helpx.adobe.com/enterprise/using/admin-roles.html){target="_blank"} on administrative roles for more information.

>[!NOTE]
>
>Coworker administrators decide which users and user groups can use Coworker. Coworker then applies each user's [!DNL Journey Optimizer] permissions. Learn more about [access control for Coworker](https://experienceleague.adobe.com/en/docs/coworker/content/administration/access-control){target="_blank"}.

## Give users access {#grant-access}

To give a user access to [!DNL Journey Optimizer]:

1. In the [!DNL Admin Console], add the user to an [!DNL Adobe Experience Platform] product profile. [Learn more about product profiles](https://experienceleague.adobe.com/en/docs/experience-platform/access-control/ui/browse){target="_blank"}

1. In **[!UICONTROL Permissions]**, assign the user to a role that grants the [!DNL Journey Optimizer] permissions they need. [Learn how to assign a role](permissions.md#assigning-role)

<!--
 A high-level workflow for gaining and assigning access permissions can be summarized as follows:

* After licensing [!DNL Journey Optimizer], an email is sent to the administrator specified during licensing.
* The administrator logs in to Adobe Admin Console and selects [!DNL Journey Optimizer] from the list of products on the overview page.
* To grant access to [!DNL Journey Optimizer], it is recommended that the administrator add users to the default product profile
* In Experience Platform Permissions, the administrator can create new roles or edit the permissions and users for any existing roles.
* When creating or editing a role, the administrator adds users to the role using the users tab, and grants permissions to these users (such as "Read Datasets" or "Manage Schemas") by editing the role's permissions. Similarly, the administrator can assign access to sandboxes using the same editing option.
* When users log in to the Journey Optimizer user interface, their access to capabilities is driven by the permissions that have been granted to them from the previous step. For example, if a user does not have the View Datasets permission, the Datasets tab in the side menu will not be visible to that user.
-->


User management in [!DNL Journey Optimizer] is based on these key concepts:

* **[!UICONTROL Roles]**: Roles refer to a collection of users who share the same permissions and sandboxes. These roles allow you to easily manage access and permissions for different groups of users within your organization. A role comes with a set of unitary rights (permissions) which allows users access to certain functionalities or objects in the interface. 
    With [!DNL Journey Optimizer], you can choose from a range of pre-existing **[!UICONTROL Roles]**, each with varying levels of permissions, to assign to your users. Learn more about the available **Built-in roles** on [this page](ootb-product-profiles.md).

* **[!UICONTROL Permissions]**: Permissions are unitary rights which allow you to define the authorizations assigned to **[!UICONTROL Roles]**. Each permission is gathered under resources, e.g. Journey or Offers, which represents the different functionalities or objects in [!DNL Journey Optimizer]. Learn more in the [Permission levels](high-low-permissions.md) section.
    
     ![Journey viewer role with its resources and permissions in a product](assets/do-not-localize/permissions_2.png)

* **[!UICONTROL Sandboxes]**: Virtual sandboxes partition instances into separate, isolated virtual environments. Sandboxes are assigned through roles in Permissions. Learn more about [using sandboxes](sandboxes.md). 

* **Object-based access control**: Labels to limit the access to an object. This approach protects sensitive digital assets from unauthorized users and ensures further protection of personal data. Learn more about [Object-based access management](object-based-access.md).

* **Attribute-based access control**: Authorizations to manage data access for specific teams or groups of users. Attribute-based access control enables administrators to control access to specific objects and/or capabilities based on attributes. Attributes can be metadata added to an object, such as a label added to a schema field or segment. An administrator defines access policies that include attributes to manage user access permissions. Learn more about [Attribute-based access management](attribute-based-access.md).


## Next steps

Now that you have an understanding of access control concepts in **[!DNL Journey Optimizer]**, it is time to dive deeper into these documentation sections to start configuring permissions.


<table style="table-layout:fixed"><tr style="border: 0;">
<td>
<a href="permissions.md">
<img alt="Permissions" src="assets/do-not-localize/role.jpg">
</a>
<div>
<a href="permissions.md"><strong>Grant access</strong></a>
</div>
<p>
</td>
<td>
<a href="ootb-permissions.md">
<img alt="Built-in permissions" src="assets/do-not-localize/select.jpg">
</a>
<div>
<a href="ootb-permissions.md"><strong>Built-in permissions</strong></a>
</div>
<p>
</td>
<td>
<a href="sandboxes.md">
<img alt="manage sandboxes" src="assets/do-not-localize/sandboxes.jpg">
</a>
<div>
<a href="sandboxes.md"><strong>Manage sandboxes</strong></a>
</div>
<p></td>
<td>
<a href="attribute-based-access.md">
<img alt="Attribute-based access control" src="assets/do-not-localize/data-access.jpeg">
</a>
<div>
<a href="attribute-based-access.md"><strong>Attribute-based access control</strong></a>
</div>
<p>
</td>
</tr></table>

{{$include /help/_includes/do-not-localize/administration/ai-augmented-permissions-overview.md}}
