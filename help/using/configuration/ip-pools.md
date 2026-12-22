---
solution: Journey Optimizer
product: journey optimizer
title: Create IP pools
description: Learn how to manage IP pools
feature: Subdomains, Channel Configuration
topic: Administration
role: Admin
level: Experienced
keywords: IP, pools, group, subdomais, deliverability
exl-id: 606334c3-e3e6-41c1-a10e-63508a3ed747
TQID: 'https://experienceleague.adobe.com/z-91TIrSp9KXlFcJRG9wmTRNRA2RU-AaEoMtaLcmNWM'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: bb359667-ec7d-4d4b-8663-5850fc219d32
    internal-label: Administration
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
  - id: fe338112-e2ce-4876-8989-fc4d497613f1
    internal-label: Email
subfeature_v2:
  - id: d2e8a157-b3b0-4143-9ff3-809bf400be56
    internal-label: Sandboxes
  - id: e5329d1b-e590-4e24-a3fb-ef3fe0f2c721
    internal-label: Subdomains
  - id: cf64c7f6-7428-4ae5-b158-8df9771f38f4
    internal-label: Channel configurations
  - id: 3c5473a1-8c61-58ed-83fe-e928ccbe0743
    internal-label: Channel Configuration
role_v2:
  - id: c66ffd68-0f65-42bb-aa23-b4020f12e0bd
    internal-label: Admin
level_v2:
  - id: d378ca77-2da1-4f39-ad92-1917fe974a38
    internal-label: Experienced
topic_v2:
  - id: eddd9b14-83bd-4ff4-9072-54a4a484abb7
    internal-label: Administration
---
# Create IP pools {#create-ip-pools}

>[!BEGINSHADEBOX]

**On this page:** Learn how to create, edit, and delete IP pools that group your subdomain IP addresses to improve email deliverability and protect sender reputation.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_admin_ip_pool_header"
>title="Set up an IP pool"
>abstract="IP pools gather the IP addresses of your subdomains for improved email deliverability."

>[!CONTEXTUALHELP]
>id="ajo_admin_ip_pool"
>title="Set up an IP pool"
>abstract="With Journey Optimizer, you can create IP pools to group together the IP addresses of your subdomains. This may significantly improve your email deliverability, because by doing so, you can prevent the reputation of a subdomain from impacting your other subdomains."

## About IP pools {#about-ip-pools}

With [!DNL Journey Optimizer], you can create IP pools to group together the IP addresses of your subdomains.

Creating IP pools is strongly recommended for email deliverability. By doing so, you can prevent the reputation of a subdomain from impacting your other subdomains.

For example, one best practice is to have one IP pool for your marketing messages, and another one for your transactional messages. This way, if one of your marketing messages performs badly and is declared as spam by a customer, this will not affect the transactional messages sent to this same customer, who will still receive transactional messages (purchase confirmations, password recovery messages, etc.).

>[!CAUTION]
>
>IP pool configuration is common to all environments. Therefore any IP pool creation or edition will also impact the production sandboxes.

## Create an IP pool {#create-ip-pool}

To create an IP pool, follow these steps:

1. Access the **[!UICONTROL Administration]** > **[!UICONTROL Channels]** > **[!UICONTROL Email settings]** > **[!UICONTROL IP pools]** menu, then click **[!UICONTROL Create IP Pool]**.

    ![IP pools list with the Create IP pool button](assets/ip-pool-create.png)

1. Provide a name and a description (optional) for the IP pool.

    >[!NOTE]
    >
    >The name must begin with a letter (A-Z) and include only alpha-numeric characters or special characters ( _, ., - ).

1. Select the IP addresses to include in the pool from the drop-down list, then click **[!UICONTROL Submit]**. All IP addresses provisioned with your instance are available in the list.

    ![IP pool details form with selected IPs and the Submit button](assets/ip-pool-config.png)

    When selecting IPs, you can see from the list the PTR records associated with the IPs. This allows you to verify the branding information for each IP when creating an IP pool, and to select IPs with the same branding information for example. [Learn more about PTR records](ptr-records.md)

    ![IPs drop-down list showing PTR records associated with each IP address](assets/ip-pool-ptr-record.png)

    >[!NOTE]
    >
    >If no PTR record is configured for an IP, you cannot select that IP. Reach out to your Adobe representative for configuring the PTR record of that IP.<!--Now this only happens when first subdomain delegated to Adobe is with CNAME method.-->

1. If your organization has purchased the [High throughput transactional messaging](../campaigns/api-triggered-high-throughput.md) add-on, select the **[!UICONTROL Enable high-throughput]** option.

    ![High-Throughput section with Enable high-throughput option in IP pool details](assets/ip-pool-high-throughput.png)

    This creates a dedicated high throughput IP pool which can only be used with [High throughput channel configurations](../campaigns/api-triggered-high-throughput.md#setup-guidelines).
    
    >[!IMPORTANT]
    >
    >The type of an IP pool cannot be changed after creation: a standard IP pool cannot be converted to High throughput, and a High throughput IP pool cannot be converted back to standard.

After an IP pool has been created, PTR information is visible when hovering over the IP addresses displayed below the IP pool drop-down list.

![PTR record tooltip on an IP address in the IP pool details](assets/ip-pool-ptr-record-tooltip.png)

The IP pool is now created and displays in the list. You can select it to access its properties and display the associated channel configuration (i.e. message preset).

To learn how to associate a channel configuration with an IP pool, refer to [this section](channel-surfaces.md).

>[!BEGINSHADEBOX]

![Coworker icon](../start/assets/coworker-icon.png){width="20"} **Ask Coworker** - If you have access to Coworker, you can also list your IP pools and the channel configurations that use them with the **Channel Operation** skill.

Try this prompt: *Which IP pools are used by my email channel configurations?*

[Explore Coworker skills for channels](../channels/channels-coworker-skills.md#channel-operation)

>[!ENDSHADEBOX]

## Edit an IP pool {#edit-ip-pool}

To edit an IP pool, follow the steps below.

1. From the list, click the IP pool name to open it.

1. Edit its properties as desired. You can modify the description and add or remove IP addresses. Note that the IP pool name is not editable — to rename it, delete the pool and create a new one.

    ![IP pool details page in edit mode with the Update button](assets/ip-pool-edit.png)

    >[!CAUTION]
    >
    >Proceed with extra care when considering deleting an IP, as this will put additional load on the other IPs and may have severe impacts on your deliverability. In case of any doubt, contact a deliverability expert.

1. Save your changes.

The update is effective immediately or asynchronously, depending on the IP pool being associated with a [channel configuration](channel-surfaces.md) or not:

* If the IP pool is **not** associated with any channel configuration, the update is instantaneous (**[!UICONTROL Success]** status).
* If the IP pool **is** associated with a channel configuration, the update can take up to 3 hours (**[!UICONTROL Processing]** status).

>[!NOTE]
>
>* When [creating a channel configuration](channel-surfaces.md#create-channel-surface), if you select an IP pool in **[!UICONTROL Processing]** status that has never been associated with the selected subdomain, you cannot proceed with configuration creation. [Learn more](channel-surfaces.md#create-channel-surface)
>* Once an IP pool is updated successfully, allow a few minutes before it takes effect for real-time messages, or wait until the next batch job for batch messages.

To check the IP pool update status, click the **[!UICONTROL More actions]** button and select **[!UICONTROL Recent updates]**.

![Recent update option in the More actions menu with the resulting update details](assets/ip-pool-recent-update.png)

You can also use the **[!UICONTROL Delete]** button to delete an IP pool. Note that you cannot delete an IP pool that has been associated with a channel configuration.

{{$include /help/_includes/do-not-localize/configuration/ai-augmented-ip-pools.md}}
