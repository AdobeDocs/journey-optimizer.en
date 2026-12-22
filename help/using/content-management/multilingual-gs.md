---
solution: Journey Optimizer
product: journey optimizer
title: Get started with Multilingual content
description: Learn more about Multilingual content in Journey Optimizer
feature: Multilingual Content
topic: Content Management
role: User
level: Beginner
keywords: get started, start, content, experiment
exl-id: b57683b4-6dcc-4f6c-a8b2-4ba371d78d21
TQID: 'https://experienceleague.adobe.com/dnae-RgLGPhxmtipYP6sTPTmA64LSfWYYH6gk5Fd3dk'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: dc22c819-3f29-4e91-8b7d-5c6719831141
    internal-label: Content management
  - id: fe338112-e2ce-4876-8989-fc4d497613f1
    internal-label: Email
  - id: bb359667-ec7d-4d4b-8663-5850fc219d32
    internal-label: Administration
subfeature_v2:
  - id: ee5bb250-0884-4d71-86eb-d8489e8bcadd
    internal-label: Email design
  - id: e30b0a1a-b594-47b8-af94-1e3a2be6df11
    internal-label: Get started
  - id: ea4139d9-3405-4b34-ad6e-c3ca120cc269
    internal-label: Multilingual content
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
---
# Get started with multilingual content {#multilingual-gs}

>[!BEGINSHADEBOX]

**On this page:** Get started with multilingual content to create messages in multiple languages within a single campaign or journey, using either manual or automated translation, and review the prerequisites required.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_multi_translation_homepage"
>title="Translations"
>abstract="The multilingual feature allows you to easily create content in multiple languages within a single campaign or journey. Through the Translations page, you can set up projects, select translation providers, or manage locale-specific dictionaries"

The multilingual feature enables you to effortlessly create content in multiple languages within a single campaign or journey. With this feature, you can switch between languages when editing your campaign, streamlining the entire editing process and improving your capability to efficiently manage multilingual content.

With Journey Optimizer, you have the possibility to create multilingual content through two distinct methods:

* **Manual translation**: Translate your content directly in the Email Designer or import existing multilingual content. [Learn more](multilingual-manual.md)

* **Automated translation**: Send content to your preferred language provider for automated translation. [Learn more](multilingual-automated.md)

<br>

![Manual and automated translation workflows from setup to campaign activation](assets/translation_schema.png)

## Prerequisites {#prerequisites}

>[!CONTEXTUALHELP]
>id="ajo_multi_translation_error"
>title="Translation error"
>abstract="If you are unable to access the Translation page, this is likely due to the Translation feature not being enabled. To resolve this issue, you will need to ensure that the Translation feature is activated by your Organization and Sandbox administrator."

Adobe Journey Optimizer currently integrates with Translation Providers, who offer third-party translation services (machine translation or human translation) independent of Adobe Journey Optimizer.

Prior to adding your selected Translation Provider, you must create an account with that applicable provider.

Your use of a Translation Provider's translation services is subject to additional terms and conditions from that applicable provider.  As third-party solutions, translation services are available to Adobe Journey Optimizer users via an integration.  Adobe does not control and is not responsible for third-party products. 

For any issues or requests for assistance related to your translations, contact the applicable Translation Provider.

For the Multilingual content, the following settings must be defined:

* To use the Translation feature in Journey Optimizer, you need to assign API to corresponding role. [Learn more](https://experienceleague.adobe.com/en/docs/experience-platform/landing/platform-apis/api-authentication#assign-api-to-a-role)

* To start creating multilingual content, users need to be granted the **[!UICONTROL Manage Language settings]** permission. For automated flow, users will also need permissions related to the **[!UICONTROL Translation Service]** capabilities. [Learn more about permissions](../administration/permissions.md)

    +++ Learn how to assign multilingual related permissions

    1. In the **Permissions** product, go to the **Roles** tab and select the desired **Role**.

    1. Click **Edit** to modify the permissions.

    1. Add the **Translation service** resource, then select the appropriate multilingual permissions from the drop-down menu. 

        ![Translation Service permissions drop-down while editing a role](assets/multilingual-permission.png){zoomable="yes"}

    1. Click **Save** to apply changes.

        Any users already assigned to this role will have their permissions automatically updated.

    1. To assign this role to new users, navigate to the **Users** tab within the **Roles** dashboard and click **Add User**.

    1. Enter the user's name, email address, or choose from the list, then click **Save**.

    1. If the user was not previously created, refer to [this documentation](https://experienceleague.adobe.com/en/docs/experience-platform/access-control/abac/permissions-ui/users).

    +++

* If you are unable to access the Translation page, you need to enable the Translation feature and be granted **[!UICONTROL Translation service]** related permissions. [Learn more](../administration/ootb-permissions.md)

    +++ Learn how to enable the Translation feature

    1. If you are seeing the following error page, it indicates that the **[!UICONTROL Translation]** feature has not been enabled yet. Contact your Organization and Sandbox administrator to request access.

    ![Trouble enabling Translations feature error page](assets/multi-troubleshoot.png)

    1. Your Administrator will need to navigate to the **[!UICONTROL Translation]** menu in the left sidebar. 

        The system will automatically enable the Translation feature.

    1. Once the feature is successfully enabled, you will be able to access the **[!UICONTROL Translation]** page, along with the **[!UICONTROL Projects]**, **[!UICONTROL Providers]**, and **[!UICONTROL Locale]** tabs.

    1. If this procedure has failed, you will still see the same error page. In that case, contact your Adobe representative for further assistance.

    +++

## How-to video {#video}

Learn how to create content in multiple languages within a single campaign or journey. 

>[!VIDEO](https://video.tv.adobe.com/v/3430921/)

{{$include /help/_includes/do-not-localize/content-management/ai-augmented-multilingual-gs.md}}
