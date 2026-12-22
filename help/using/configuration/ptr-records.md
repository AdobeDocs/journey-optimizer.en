---
solution: Journey Optimizer
product: journey optimizer
title: PTR records
description: Learn how to manage PTR records
feature: Subdomains, Channel Configuration
topic: Administration
role: Admin
level: Experienced
keywords: subdomain, PTR, records, DNS, domain, mail
exl-id: 4c930792-0677-4ad5-a46c-8d40fc3c4d3a
TQID: 'https://experienceleague.adobe.com/sdx-XnJMWY5UAkd9-O2Rayjoww3CfeCAgGQgarO2TlY'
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
# Create & edit PTR records {#ptr-records}

>[!BEGINSHADEBOX]

**On this page:** Learn how PTR records are automatically created when you delegate subdomains to Adobe, and how to access, edit, and track updates to them in Adobe Journey Optimizer.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_admin_ptr_record"
>title="Subdomains' PTR records"
>abstract="A pointer record (PTR) is a type of DNS record that provides the domain name linked to an IP address, which helps the receiving mail servers to verify the senders' IP addresses. Only edit a PTR record after due considerations and discussion with your deliverability expert."

>[!CONTEXTUALHELP]
>id="ajo_admin_ptr_record_header"
>title="Subdomains' PTR records"
>abstract="Once the first subdomain is delegated to Adobe in Journey Optimizer, PTR records are automatically created."

## About PTR records {#about-ptr-records}

A pointer record (PTR) is a type of Domain Name System (DNS) record that provides the domain name linked to an IP address.

With PTR records, receiving mail servers can check the authenticity of sending mail servers by identifying whether their IP addresses correspond to the names that the servers connect to.

## Access your subdomains' PTR records {#access-ptr-records}

Once you [delegate](delegate-subdomain.md) your first subdomain to Adobe in [!DNL Journey Optimizer], PTR records are automatically created for your IPs. You can access them from the **[!UICONTROL Administration]** > **[!UICONTROL Channels]** > **[!UICONTROL Email settings]** > **[!UICONTROL PTR records]** menu.

![PTR records page in the Email settings of the Channels menu](assets/ptr-records.png)

The list shows the PTR records generated using the syntax below:

* "r" for record,
* "xx" for the two last figures of the IP address,
* subdomain name.

You can open a PTR record from the list to display the associated subdomain name and IP address.

## Edit a PTR record {#edit-ptr-record}

In [!DNL Journey Optimizer], you cannot manually create PTR records. Instead, once you [delegate](delegate-subdomain.md) your first subdomain to Adobe, PTR records are automatically created for your IPs.

Each of your IPs receives a single PTR record. All PTR records have the following format: 'rxx.subdomain', where 'subdomain' is the first subdomain you delegated in [!DNL Journey Optimizer].

When you create additional subdomains, you need to modify one or more of the PTR records and assign the new subdomains to them. To do so, follow the steps below.

>[!CAUTION]
>
>PTR records are common to all environments. Therefore any modification to a PTR record will also impact the production sandboxes.
>
>Proceed with extra care when editing PTR records. In case of any doubt, contact a deliverability expert.

### Fully delegated subdomains {#fully-delegated-subdomains}

To edit a PTR record with a subdomain that is [fully delegated](delegate-subdomain.md#set-up-subdomain) to Adobe, follow the steps below.

1. From the list, click a PTR record name to open it.

    ![PTR record name to click in the PTR records list](assets/ptr-record-select.png)

1. Select a subdomain [fully delegated](delegate-subdomain.md#set-up-subdomain) to Adobe from the list.

    ![Subdomain name dropdown in the PTR record details page](assets/ptr-record-subdomain.png)

1. Click **[!UICONTROL Save]** to confirm your changes.

>[!NOTE]
>
>You cannot modify the **[!UICONTROL IP]** and **[!UICONTROL PTR record]** fields.

### Delegated subdomains using the CNAME method {#edit-ptr-subdomains-cname}

To edit a PTR record with a subdomain that is delegated to Adobe using the [CNAME method](delegate-subdomain.md#cname-subdomain-setup), follow the steps below.

1. From the list, click a PTR record name to open it.

    ![PTR record name to click in the PTR records list](assets/ptr-record-select.png)

1. Select a subdomain delegated to Adobe using the [CNAME method](delegate-subdomain.md#cname-subdomain-setup) from the list.

    ![PTR record details with the Forward DNS record for a CNAME subdomain](assets/ptr-record-subdomain-cname.png)

1. You need to create a new forward DNS record on your hosting platform. To do this, copy the record generated by Adobe. Once done, check the box "I confirm...".

    ![I confirm checkbox for the forward DNS record in the PTR record details](assets/ptr-record-subdomain-confirm.png)

1. If you get this message: "Please create forward DNS first and then try again", follow the steps below:
    * Check on the DNS provider if the forward DNS record was successfully created.
    * Records across the DNS may not synchronize immediately. Wait for a few minutes, and try again.

    >[!WARNING]
    >
    >When adding a new forward DNS record for the new subdomain on your hosting platform, do not remove the forward DNS record for the old subdomain until the move completes. Removing the old record before the process is finished will cause editing the PTR record to fail.

1. Click **[!UICONTROL Save]** to confirm your changes. Note that the **[!UICONTROL IP]** and **[!UICONTROL PTR record]** fields cannot be modified.

## Check PTR record update details {#check-ptr-record-update}

Once you have confirmed the PTR record edit, the **[!UICONTROL Processing]** icon displays next to the name of the PTR record in the list.

![Processing status next to the updated PTR record in the PTR records list](assets/ptr-record-updating.png)

>[!NOTE]
>
>The [update processing](#processing) can take up to 3 hours.

To check the PTR record update details, click the icon next to it. Learn more about the statuses associated with the different icons in [this section](#ptr-record-update-statuses).

![Recent update button next to a PTR record in the PTR records list](assets/ptr-record-recent-update.png)

You can see information such as the update status, and the requested changes.

![PTR record recent updates page with the update status and requested changes](assets/ptr-record-updates.png)

## PTR record update statuses {#ptr-record-update-statuses}

A PTR record update can have the following statuses:

* ![Processing status](assets/do-not-localize/ptr-record-processing.png) **[!UICONTROL Processing]**: The PTR record update has been submitted and is going through a verification process.
* ![Success status](assets/do-not-localize/ptr-record-success.png) **[!UICONTROL Success]**: The updated PTR record has been verified and the new subdomain is now associated with the IP address.
* ![Failed status](assets/do-not-localize/ptr-record-failed.png) **[!UICONTROL Failed]**: One or several checks have failed during the PTR record update verification.

### Processing {#processing}

Several deliverability checks will be performed to verify that the new subdomain to associate with the IP address is valid. This can take up to 3 hours.

>[!NOTE]
>
>You cannot modify a PTR record while the update is in progress. You can still click its name, but the **[!UICONTROL Subdomain]** field is greyed out. The changes will not be reflected until the update is successful.

During the validation process, the old subdomain is still associated with the IP address.

### Success {#success}

Once the validation process is successful, the new subdomain is automatically associated with the IP address.

### Failed {#failes}

If the validation process fails, the older PTR record is displayed. The valid subdomain that was previously associated with the IP address remains unchanged.

The possible update error types are as follows:

* Failure to create a new forward DNS for the PTR record
* Failure to update the record
* Failure to re-onboard the affinities

Upon update failing, the PTR record becomes editable again. You can click its name and update the subdomain again.

{{$include /help/_includes/do-not-localize/configuration/ai-augmented-ptr-records.md}}
