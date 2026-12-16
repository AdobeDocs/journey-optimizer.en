---
solution: Journey Optimizer
product: journey optimizer
title: Configure landing page subdomains
description: Learn how to configure landing page subdomains with Journey Optimizer
feature: Landing Pages, Subdomains
role: Admin
level: Experienced
keywords: landing, landing page, subdomains, configuration
exl-id: dd1af8dc-3920-46cb-ae4d-a8f4d4c26e89
TQID: 'https://experienceleague.adobe.com/oxSnH-wTxOVwNjYVdhSRSWLFdDZezqm-1KQCwlNKJ0s'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: fe338112-e2ce-4876-8989-fc4d497613f1
    internal-label: Email
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
  - id: dc22c819-3f29-4e91-8b7d-5c6719831141
    internal-label: Content management
  - id: bb359667-ec7d-4d4b-8663-5850fc219d32
    internal-label: Administration
subfeature_v2:
  - id: d2e8a157-b3b0-4143-9ff3-809bf400be56
    internal-label: Sandboxes
  - id: e30b0a1a-b594-47b8-af94-1e3a2be6df11
    internal-label: Get started
  - id: e5329d1b-e590-4e24-a3fb-ef3fe0f2c721
    internal-label: Subdomains
  - id: b19d9237-76be-466d-a869-aacf2d72205f
    internal-label: Landing pages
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
# Configure landing page subdomains {#lp-subdomains}

>[!BEGINSHADEBOX]

**On this page:** Set up the subdomains that define your landing page URLs, either reusing a domain already delegated to Adobe or configuring a new one.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_admin_subdomain_lp_header"
>title="Delegate a landing page subdomain"
>abstract="You will be setting up your subdomain for a landing page use. You can use a subdomain that is already delegated to Adobe or configure another subdomain."

>[!CONTEXTUALHELP]
>id="ajo_admin_subdomain_lp"
>title="Delegate a landing page subdomain"
>abstract="You must configure a subdomain to use for your landing pages, as you will need this subdomain to create a landing page preset. You can use a subdomain already delegated to Adobe or configure a new subdomain."
>additional-url="https://experienceleague.adobe.com/docs/journey-optimizer/using/content-management/landing-pages/lp-configuration/lp-presets.html#lp-create-preset" text="Create landing page presets"

>[!CONTEXTUALHELP]
>id="ajo_admin_config_lp_subdomain"
>title="Create a landing page preset"
>abstract="To be able to create a landing page preset, make sure you have previously configured at least one landing page subdomain to pick from the Subdomain name list."
>additional-url="https://experienceleague.adobe.com/docs/journey-optimizer/using/content-management/landing-pages/lp-configuration/lp-presets.html#lp-create-preset" text="Create landing page presets"

## Get started with landing page subdomains {#gs-lp-subdomains}

To be able to [create landing page presets](lp-presets.md), you must set up the subdomains you will use for your landing pages.

>[!NOTE]
>
>Once a landing page subdomain is delegated, you can manage allowed IPs to enforce that all inbound traffic to that subdomain flows exclusively through your Web Application Firewall. [Learn how to manage allowed IPs](../configuration/waf-ip-allowlist.md).
>
>This is currently not supported for subdomains used for [public landing pages](lp-anonymous.md).

You can use a subdomain that is already delegated to Adobe, or you can configure another subdomain. Learn more about delegating subdomains to Adobe in [this section](../configuration/delegate-subdomain.md).

Landing page subdomain configuration is **common to all environments**. Therefore:

* To access and edit landing page subdomains, you must have the **[!UICONTROL Manage Landing Page Subdomains]** permission on the production sandbox.

* Any modification to a landing page subdomain also impacts the production sandboxes.

## Use an existing subdomain {#lp-use-existing-subdomain}

To use a subdomain that is already delegated to Adobe, follow the steps below:

1. Access the **[!UICONTROL Administration]** > **[!UICONTROL Channels]** menu, then select **[!UICONTROL Landing page settings]** > **[!UICONTROL Landing page subdomains]**.

1. Click **[!UICONTROL Set up subdomain]**.

    ![Landing page subdomains list with the Set up Landing page subdomain button highlighted at the top right and Landing page subdomains selected in the left menu.](assets/lp_set-up-subdomain.png)

1. Select **[!UICONTROL Use delegated domain]** from the **[!UICONTROL Configuration type]** section.

    ![Set up Landing page subdomain screen with the Use delegated subdomain option highlighted in Configuration type, above the Landing page prefix and Subdomain fields.](assets/lp_use-delegated-subdomain.png)

1. Enter the prefix that will display in your landing page URL.

    Only alphanumeric characters and hyphens are allowed.

    >[!CAUTION]
    >
    >Do not use `cdn` or `data` prefixes as these are reserved for internal use. Other restricted or reserved prefixes such as `dmarc` or `spf` should also be avoided.

1. Select a delegated subdomain from the list.

    You cannot select a subdomain that is already used as a landing page subdomain.
    
    <!--Capital letters are not allowed in subdomains. TBC by PM-->

    ![Set up Landing page subdomain screen with the Landing page prefix field filled in and a delegated subdomain selected in the Subdomain list, both highlighted.](assets/lp_prefix-and-subdomain.png)

    Note that you cannot use multiple delegated subdomains of the same parent domain. For example, if 'marketing1.yourcompany.com' is already delegated to Adobe for your landing pages, you will not be able to use 'marketing2.yourcompany.com'. However, multi-level subdomains being supported for landing pages, you may proceed using a subdomain of 'marketing1.yourcompany.com' (such as 'email.marketing1.yourcompany.com'), or a different parent domain.

    >[!CAUTION]
    >
    >If you select a domain that was delegated to Adobe using the [CNAME method](../configuration/delegate-subdomain.md#cname-subdomain-setup), you must create the DNS record on your hosting platform. To generate the DNS record, the process is the same as when you configure a new landing page subdomain. Learn how in [this section](#lp-configure-new-subdomain).

1. Click **[!UICONTROL Submit]**.

1. Once submitted, the subdomain displays in the list with the **[!UICONTROL Processing]** status. For more on subdomains' statuses, refer to [this section](../configuration/delegate-subdomain.md#access-delegated-subdomains).<!--Same statuses?-->

    ![Landing page subdomains list with a subdomain showing the Processing status, which is highlighted in the Status column.](assets/lp_subdomain-processing.png)

    Before being able to use that subdomain to send messages, you must wait until Adobe performs the required checks, which can take **up to 4 hours**.<!--Learn more in [this section](../configuration/delegate-subdomain.md#subdomain-validation).-->

1. Once the checks are successful, the subdomain gets the **[!UICONTROL Success]** status. It is ready to be used to create landing page presets.

## Configure a new subdomain {#lp-configure-new-subdomain}

>[!CONTEXTUALHELP]
>id="ajo_admin_lp_subdomain_dns"
>title="Generate the matching DNS record"
>abstract="To configure a new landing page subdomain, you need to copy the Adobe nameserver information displayed in the Journey Optimizer interface and paste it into your domain-hosting solution to generate the matching DNS record. Once the checks are successful, the subdomain is ready to be used to create landing page presets."

By default, [!DNL Journey Optimizer] allows you to delegate a maximum of 10 subdomains in total, combining email, landing page, and web channels. However, depending on your license contract, you may be able to delegate up to 3000 subdomains. Reach out to your Adobe contact to learn more about the number of subdomains you are entitled to. [Learn more](../configuration/delegate-subdomain.md#guardrails)

To configure a new subdomain, follow the steps below.

1. Access the **[!UICONTROL Administration]** > **[!UICONTROL Channels]** menu, then select **[!UICONTROL Landing page settings]** > **[!UICONTROL Landing page subdomains]**.

1. Click **[!UICONTROL Set up subdomain]**.

1. Select **[!UICONTROL Add your own domain]** from the **[!UICONTROL Configuration type]** section.

    ![Set up Landing page subdomain screen with the Add your own domain option selected and highlighted in Configuration type, above an empty Subdomain field.](assets/lp_add-your-own-subdomain.png)

1. Specify the subdomain to delegate.

    >[!CAUTION]
    >
    >* You cannot use an existing landing page subdomain.
    >
    >* Capital letters are not allowed in subdomains.
    
    Delegating an invalid subdomain to Adobe is not allowed. Make sure you enter a valid subdomain which is owned by your organization, such as marketing.yourcompany.com.
    
    For landing pages, multi-level subdomains are supported. For example, you can use 'email.marketing.yourcompany.com'.

1. The record to be placed in your DNS servers displays. Copy this record, or download a CSV file, then navigate to your domain-hosting solution to generate the matching DNS record.

1. Make sure that DNS record has been generated into your domain-hosting solution. If everything is configured properly, check the box "I confirm...", then click **[!UICONTROL Submit]**.

    ![Create DNS records section listing one CNAME record with a Download CSV button, and the I confirm that I have created this record on hosting site checkbox checked and highlighted.](assets/lp_add-your-own-subdomain-confirm.png)

    When you configure a new landing page subdomain, it always points to a CNAME record.

1. Once the subdomain delegation has been submitted, the subdomain displays in the list with the **[!UICONTROL Processing]** status. For more on subdomains' statuses, refer to [this section](../configuration/delegate-subdomain.md#access-delegated-subdomains).<!--Same statuses?-->

    Before being able to use that subdomain for your landing pages, you must wait until Adobe performs the required checks, which can take **up to 4 hours**.<!--Learn more in [this section](#subdomain-validation).-->

1. Once the checks are successful, the subdomain gets the **[!UICONTROL Success]** status. It is ready to be used to create landing page presets.

    Note that the subdomain will be marked as **[!UICONTROL Failed]** if you fail to create the validation record on your hosting solution.

## Migrate an existing subdomain to Cloudflare {#lp-migrate-cloudflare}

>[!AVAILABILITY]
>
>This migration is required to use [public landing pages](lp-anonymous.md), which are available in Limited Availability. Contact your Adobe representative to request access.

<!-- DRAFT - DOCAC-16207. Steps copied from "3. Migration Plan - Existing LP Subdomains From EdgeCert -> Cloudflare" of the ALP Cloudflare wiki page, which labels them "tentative". Confirm the final process, wording and any customer-facing timelines with PM/engineering before publication. -->

To reuse a landing page subdomain that you already configured for public landing pages, the subdomain must be migrated to Cloudflare. Cloudflare provides edge caching and security, for faster page delivery and improved resilience against high-volume traffic and DDoS attacks.

To request the migration of your landing page subdomains to Cloudflare, contact your Adobe representative.

The migration depends on how your subdomain was delegated to Adobe:

* Subdomains fully delegated to Adobe: once you have requested the migration, Adobe performs it. No other action is required on your side.
* Subdomains delegated using the [CNAME method](../configuration/delegate-subdomain.md#cname-subdomain-setup): once you have requested the migration, Adobe prepares it, then provides the DNS records that you must create or update on your hosting platform. [Learn more](#lp-migrate-cloudflare-cname)

>[!NOTE]
>
>[Managing allowed IPs](../configuration/waf-ip-allowlist.md) is currently not supported for subdomains used for public landing pages.

### Complete the migration for CNAME-delegated subdomains {#lp-migrate-cloudflare-cname}

>[!IMPORTANT]
>
>This section only applies to subdomains delegated using the [CNAME method](../configuration/delegate-subdomain.md#cname-subdomain-setup).

Once you have requested the migration, Adobe creates the certificates in Cloudflare, then provides you with the DNS records to create or update on your hosting platform.

For each subdomain, Adobe provides you with the following two CNAME records:

| Record type | Host | Value |
| --- | --- | --- |
| CNAME | `_acme-challenge.<hostname>` | `cf-validation.<hostname>.cname.cjm.adobe.com` |
| CNAME | `<hostname>` | Value provided by Adobe |

Where `<hostname>` is your landing page subdomain.

<!-- TBC (engineering): "Value provided by Adobe" = the Cloudflare custom origin server (wiki: "custom origin server"). Confirm how it is shared with customers. -->

Create or update the DNS records on your hosting platform.

<!-- TBC (engineering): the wiki flags a possible CAA conflict (EdgeCert signs with DigiCert whereas Cloudflare uses Google as signing authority). If confirmed, add a note asking customers using CAA records to allow the new certificate authority. -->

<!-- TBC (engineering): how does the customer confirm the migration is complete, and what happens to the existing EdgeCert setup (grace period, rollback)? Is there a deadline for CNAME-delegated subdomains? -->

## Undelegate a subdomain {#undelegate-subdomain}

If you wish to undelegate a landing page subdomain, follow the steps below.

1. In [!DNL Journey Optimizer], unpublish all the landing pages associated with the subdomain. [Learn how](create-lp.md#create-landing-page)

1. If the landing page subdomain points to a CNAME record, you can delete the CNAME DNS record that you created for the landing page subdomain from your hosting solution (but do not delete the original email subdomain if any).

    >[!NOTE]
    >
    >A landing page subdomain can point to a CNAME record because it was either an [existing subdomain](#lp-use-existing-subdomain) delegated to Adobe using the [CNAME method](../configuration/delegate-subdomain.md#cname-subdomain-setup), or a [new landing page subdomain](#lp-configure-new-subdomain) that you configured.

1. Reach out to your Adobe representative with the subdomain you want to undelegate.

After your request is handled by Adobe, the undelegated domain is no longer displayed on the subdomain inventory page.

{{$include /help/_includes/do-not-localize/landing-pages/ai-augmented-lp-subdomains.md}}
