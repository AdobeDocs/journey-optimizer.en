---
solution: Journey Optimizer
product: journey optimizer
title: Configure web subdomains
description: Learn how to set up web subdomains with Journey Optimizer
role: Admin
feature: Web Channel, Subdomains
level: Experienced
keywords: web, subdomains, configuration
exl-id: 6e00466d-4ce5-4d80-89ff-c7331a5ab158
TQID: 'https://experienceleague.adobe.com/h3QU-3zrp2KR8WiQu4aJg6KjU5BaT5mM8RSR4ssSW50'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: d0a62d3c-b79e-47e4-929e-40ef3cffa037
    internal-label: Communication channels
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
  - id: bb359667-ec7d-4d4b-8663-5850fc219d32
    internal-label: Administration
subfeature_v2:
  - id: e5329d1b-e590-4e24-a3fb-ef3fe0f2c721
    internal-label: Subdomains
  - id: c618a0dc-1818-4c6d-9916-0d92e6796f24
    internal-label: Web channel
  - id: e30b0a1a-b594-47b8-af94-1e3a2be6df11
    internal-label: Get started
role_v2:
  - id: c66ffd68-0f65-42bb-aa23-b4020f12e0bd
    internal-label: Admin
level_v2:
  - id: d378ca77-2da1-4f39-ad92-1917fe974a38
    internal-label: Experienced
topic_v2:
  - id: e9001ce2-5245-4a8e-8601-dd958009072f
    internal-label: Web experience
  - id: eddd9b14-83bd-4ff4-9072-54a4a484abb7
    internal-label: Administration
---
# Configure web subdomains {#web-subdomains}

>[!BEGINSHADEBOX]

**On this page:** Learn how to set up web subdomains in Adobe Journey Optimizer by using a subdomain already delegated to Adobe or configuring a new one to publish assets content for your web experiences.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_admin_subdomain_web_header"
>title="Delegate a web subdomain"
>abstract="You will be setting up your subdomain for web channel use. You can use a subdomain that is already delegated to Adobe or configure another subdomain."

>[!CONTEXTUALHELP]
>id="ajo_admin_subdomain_web"
>title="Delegate a web subdomain"
>abstract="If you add content coming from the Adobe Experience Manager Assets to your web experiences, you  must set up the subdomain that will be used to publish this content. Select amongst the subdomains already delegated to Adobe or configure a new subdomain."

>[!CONTEXTUALHELP]
>id="ajo_admin_subdomain_web_default"
>title="Set a web subdomain"
>abstract="Select a subdomain from the list of subdomains delegated to Adobe. You can set this web subdomain as the default one, but only one default subdomain can be used at a time."

## Get started with web subdomains {#gs-web-subdomains}

When authoring web experiences, if you add content coming from the [Adobe Experience Manager Assets](../integrations/assets.md) library, you must set up the subdomain that will be used to publish this content.

You can use a subdomain that is already delegated to Adobe, or you can configure another subdomain. Learn more about delegating subdomains to Adobe in [this section](../configuration/delegate-subdomain.md).

Web subdomain configuration is **common to all environments**. Therefore:

* To access and edit web subdomains, you must have the **[!UICONTROL Manage Web Subdomains]** permission on the production sandbox.

* Any modification to a web subdomain will also impact the production sandboxes.

You can create several web subdomains, but only the **default** subdomain will be used. You can change the default web subdomain, but only one can be used at a time.

## Access and manage web subdomains {#access-web-subdomains}

To access subdomains for web experiences, follow these steps:

1. Browse to the **[!UICONTROL Administration]** > **[!UICONTROL Channels]** menu, then select **[!UICONTROL Web settings]** > **[!UICONTROL Web subdomains]**. All the subdomains set up with the current sandbox are displayed.

    ![Web subdomains page listing the subdomains of the current sandbox](assets/web-access-subdomains.png)

1. You can filter on the user who delegated each subdomain or on the delegation status (**[!UICONTROL Draft]**, **[!UICONTROL Processing]**, **[!UICONTROL Success]** or **[!UICONTROL Failed]**).

    ![Filters pane of the Web subdomains page with Delegation Status options](assets/web-filter-subdomains.png)

1. The **[!UICONTROL Default]** badge is displayed next to the subdomain that is currently used as default. To change the default subdomain, select **[!UICONTROL Set as default]** from the **[!UICONTROL More actions]** button next to the desired subdomain.

    ![Set as default option in the More actions menu next to a web subdomain](assets/web-subdomain-default.png)

    You can change the default web subdomain, but only one can be used at a time.

## Use an existing subdomain {#web-use-existing-subdomain}

To use a subdomain that is already delegated to Adobe, follow the steps below:

1. Access the **[!UICONTROL Administration]** > **[!UICONTROL Channels]** menu, then select **[!UICONTROL Web settings]** > **[!UICONTROL Web subdomains]**.

1. Click **[!UICONTROL Set up subdomain]**.

1. Select the **[!UICONTROL Use delegated subdomain]** option from the **[!UICONTROL Configuration type]** section and choose a delegated subdomain from the list.

    ![Use delegated subdomain option of Configuration type in Set up web subdomain](assets/web-subdomain-details.png)

    >[!NOTE]
    >
    >You cannot select a subdomain that is already used as web subdomain.

1. The prefix that will display in your web URL is automatically added. You cannot change it.

1. To set this subdomain as default, select the corresponding option.

    ![Set as default subdomain option selected in Set up web subdomain](assets/web-subdomain-details-default.png)

    Only the **default** subdomain will be used.

1. Click **[!UICONTROL Submit]**. The subdomain gets the **[!UICONTROL Success]** status. It is ready to be used for your web experiences.

    In very rare occasions, a subdomain setup could fail. In this case, you can delete the **[!UICONTROL Failed]** subdomain to clean up the list using the **[!UICONTROL Delete]** button from the **[!UICONTROL More actions]** icon.

## Configure a new subdomain {#web-configure-new-subdomain}

>[!CONTEXTUALHELP]
>id="ajo_admin_web_subdomain_dns"
>title="Generate the matching DNS record"
>abstract="To configure a new web subdomain, you need to copy the Adobe nameserver information displayed in the Journey Optimizer interface and paste it into your domain-hosting solution to generate the matching DNS record. Once the checks are successful, the subdomain is ready to be used to publish content coming from the Adobe Experience Manager Assets library."

By default, [!DNL Journey Optimizer] allows you to delegate **up to 10 subdomains** in total (combining email, landing page, and web channels). However, depending on your license contract, you may be able to delegate up to 3000 subdomains. Reach out to your Adobe contact to learn more about the number of subdomains you are entitled to. 

To configure a new subdomain, follow the steps below:

1. Access the **[!UICONTROL Administration]** > **[!UICONTROL Channels]** menu, then select **[!UICONTROL Web settings]** > **[!UICONTROL Web subdomains]**.

1. Click **[!UICONTROL Set up subdomain]**.

1. Select **[!UICONTROL Add your own domain]** from the **[!UICONTROL Configuration type]** section.

1. Specify the subdomain to delegate.

    >[!CAUTION]
    >
    >* You cannot use an existing web subdomain.
    >
    >* Capital letters are not allowed in subdomains.

    ![Subdomain field with Add your own domain selected in Web subdomain details](assets/web-add-your-own-domain.png)
    
    Delegating an invalid subdomain to Adobe is not allowed. Make sure you enter a valid subdomain which is owned by your organization, such as marketing.yourcompany.com.
    
    Multi-level subdomains (of the same parent domain) are supported. For example, you can use 'web.marketing.yourcompany.com'.

1. To set this subdomain as default, select the corresponding option.

    >[!NOTE]
    >
    >Only the **default** subdomain will be used.

1. The record to be placed in your DNS servers displays. Copy this record, or download a CSV file, then navigate to your domain-hosting solution to generate the matching DNS record.

1. Make sure that DNS record has been generated into your domain-hosting solution. If everything is configured properly, check the box "I confirm...", then click **[!UICONTROL Submit]**.

    ![I confirm checkbox below the CNAME record in Web subdomain details](assets/web-add-your-own-domain-confirm.png)

    When you configure a new web subdomain, it always points to a CNAME record.

1. Once the subdomain delegation has been submitted, the subdomain displays in the list with the **[!UICONTROL Processing]** status. For more on subdomains' statuses, refer to [this section](../configuration/delegate-subdomain.md#access-delegated-subdomains).<!--Same statuses?-->

    Before being able to use that subdomain to send web messages, you must wait until Adobe performs the required checks, which can take **up to 4 hours**.

1. Once the checks are successful, the subdomain gets the **[!UICONTROL Success]** status. It is ready to be used to create web channel configurations.

    Note that the subdomain will be marked as **[!UICONTROL Failed]** if you fail to create the validation record on your hosting solution.

<!--
Only a subdomain with the **[!UICONTROL Success]** status can be set as default.
You cannot delete a subdomain with the **[!UICONTROL Processing]** status.
-->

## Undelegate a subdomain {#undelegate-subdomain}

If you wish to undelegate a web subdomain, reach out to your Adobe representative with the subdomain you want to undelegate.

<!--
1. Deactivate all the channel configurations associated with the subdomain. [Learn how](../configuration/channel-surfaces.md#deactivate-a-surface)

1. Stop the active campaigns associated with the subdomains. [Learn how](../campaigns/manage-campaigns.md#stop)

1. Stop the active journeys associated with the subdomains. [Learn how](../building-journeys/end-journey.md#stop-journey)
-->

If the web subdomain was a [new delegated subdomain](#web-configure-new-subdomain), you can delete the CNAME DNS record that you created for the web subdomain from your hosting solution (but do not delete the original email subdomain if any).

After your request is handled by Adobe, the undelegated domain is no longer displayed on the subdomain inventory page.

{{$include /help/_includes/do-not-localize/web/ai-augmented-web-delegated-subdomains.md}}
