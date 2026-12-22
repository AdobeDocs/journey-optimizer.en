---
solution: Journey Optimizer
product: journey optimizer
title: Audit actions on Journey Optimizer resources
description: Learn how to track actions performed on Journey Optimizer resources.
feature: Monitoring
role: User
level: Intermediate
exl-id: 759b014a-c834-4331-bffd-5bc159ec555d
TQID: 'https://experienceleague.adobe.com/Usk3qin9P4IZlKw-gEI4zaKO-aRtaKq9-0GMVlOecjA'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: aeebb91a-f216-4d5f-8da1-3a7e6f696ed0
    internal-label: Data management activity
  - id: bb359667-ec7d-4d4b-8663-5850fc219d32
    internal-label: Administration
  - id: d998adac-2f81-400b-a669-d07bb196e4eb
    internal-label: Journeys
subfeature_v2:
  - id: a9cf78bf-e9e4-4836-85a5-b6b3cf93bf56
    internal-label: Consent management
  - id: c8d5f2ce-ba44-43e9-a2bf-94a3d7d85ec3
    internal-label: Data privacy requests
  - id: 9bb4b199-a2fd-5580-9021-eafbab678ff5
    internal-label: Monitoring
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
topic_v2:
  - id: a004cc84-67b9-4a33-a3a7-8ec7273ef4dc
    internal-label: Metadata
  - id: c7d04a2c-412a-4c9d-9d7a-4456eaa5adeb
    internal-label: Governance
  - id: d095671a-1355-40aa-8b5f-06c33c68080b
    internal-label: Security
  - id: f4e6943a-c91a-4134-a2c7-f4f20cfff2f0
    internal-label: Privacy
---
# Audit actions on Journey Optimizer resources {#track-changes}

>[!BEGINSHADEBOX]

**On this page:** Review the audit logs that record user actions on Journey Optimizer resources, so you can increase visibility, troubleshoot issues, and demonstrate compliance with regulations and data stewardship policies.

>[!ENDSHADEBOX]

## About audit logs {#audit-logs}

>[!IMPORTANT]
>
>To view and export audit log, you must have the **[!DNL View User Activity Log]** permission granted. [Learn more](../administration/ootb-product-profiles.md)

With Journey Optimizer, you can identify actions performed by users in the system on various services and capabilities like journeys, messages, landing pages etc.

This allows you to increase the visibility of activities performed in the system, troubleshoot issues, and help your business comply with regulations and corporate data stewardship policies.

Each action is recorded with metadata in "audit logs" which are accessible in Adobe Experience Platform. For more on audit logs, including how to view and manage them in UI or API, refer to [Adobe Experience Platform documentation](https://experienceleague.adobe.com/docs/experience-platform/landing/governance-privacy-security/audit-logs/overview.html).

![Audits Activity log filtered on the Journey category with event details](assets/audit-logs.png)

## Event types captured by audit logs {#events}

The following tables list the actions recorded by audit logs for each [!DNL Journey Optimizer] category, with the names displayed in the **[!UICONTROL Category]** and **[!UICONTROL Action]** filters of audit logs. For the actions recorded on Adobe Experience Platform resources, see [Adobe Experience Platform documentation](https://experienceleague.adobe.com/docs/experience-platform/landing/governance-privacy-security/audit-logs/overview.html#category).

### Journeys {#journeys}

| Category | Action |
|---|---|
| Journey | Approve / Cancel Approval Request / Create / Delete / Pause / Publish / Reject / Request Approval / Request Changes / Reset Simulation / Resume / Simulate / Start Simulation / Stop / Stop Simulation / Update |
| Journey Custom Action | Create / Delete / Update |
| Journey DataSource | Create / Delete / Update |
| Journey Event | Create / Delete / Update |
| Journey Fragment | Activate / Archive / Create / Deactivate / Update |
| Simulated User | Archive / Bulk Create / Create / Update |

### Campaigns {#campaigns}

| Category | Action |
|---|---|
| Campaign | Activate / Approve / Cancel Approval Request / Create / Delete / Reject / Request Approval / Request Changes / Stop / Update |
| Orchestrated Campaign | Create / Delete / Publish / Stop / Update |

### Content {#content}

| Category | Action |
|---|---|
| AJO Content Template | Create / Delete / Simulate / Update |
| AJO Fragment | Archive / Create / Unarchive / Update |
| AJO Message | Create / Delete / Publish / Update |
| AJO Saved Condition | Create / Delete / Update |
| AJO Saved Expression | Create / Delete / Update |
| AJO Themes | Create / Delete / Simulate / Update |

### Landing pages {#landing-pages}

| Category | Action |
|---|---|
| AJO Landing Page | Create / Delete / Publish / Unpublish / Update |
| AJO Landing Page Preset | Create / Delete / Update |

### Channel configuration {#channel-configuration}

| Category | Action |
|---|---|
| AJO Channel General Setting | Create / Delete / Update |
| AJO Direct Mail File Routing | Create / Delete / Update |
| AJO Language Setting | Activate / Create / Deactivate / Delete / Update |
| AJO Message Preset | Create / Delete / Update |
| AJO Push credentials | Create / Delete / Update |
| AJO Seedlist | Create / Delete / Update |
| AJO SMS API Credentials | Create / Delete / Update |
| AJO Suppression List | Create / Delete / Download CSV |

### Subdomains and IPs {#subdomains-ips}

| Category | Action |
|---|---|
| AJO IP Pool | Create / Delete / Update |
| AJO IP Warmup Plan | Complete / Create / Delete / Reupload / Update |
| AJO IP Warmup Plan-Phase | Create / Delete / Split / Update |
| AJO IP Warmup Plan-Run | Activate / Cancel / Create / Delete / Stop / Update |
| AJO Landing Page Subdomain | Create / Delete / Update |
| AJO PTR Record | Create / Delete / Update |
| AJO SMS Subdomain | Create / Delete / Update |
| AJO Subdomain | Create / Delete / Update |
| AJO Web Subdomain | Create / Delete / Update |

### Decisioning {#decisioning}

| Category | Action |
|---|---|
| ExD Collections | Create / Delete / Update |
| ExD Decision Policy | Create / Delete / Update |
| ExD Decision Rule | Create / Delete / Update |
| ExD Item Ranking Formula | Create / Delete / Update |
| ExD Offer Item | Approve / Archive / Create / Delete / Duplicate / Undo Approve / Update |
| ExD Selection Strategy | Create / Delete / Update |

### Decision management {#decision-management}

>[!NOTE]
>
>Audit logs related to **decision management** are only visible from the CSV file that can be downloaded using the **[!UICONTROL Download log]** button.

| Category | Action |
|---|---|
| Offer | Approve / Archive / Create / Delete / Undo Approve / Update |
| Offer Collection | Create / Delete / Update |
| Offer Component Placement | Create / Delete / Update |
| Offer Component Ranking | Create / Delete / Update |
| Offer Component Rule | Create / Delete / Update |
| Offer Component Tag | Create / Delete / Update |
| Offer Decision | Approve / Create / Deactivate / Delete / Update |
| Ranking Strategy | Create / Delete / Update |

### Loyalty {#loyalty}

| Category | Action |
|---|---|
| Loyalty Challenge | Duplicate |
| Loyalty Product Catalog | Export / Import |

### Business rules and experimentation {#business-rules-experimentation}

| Category | Action |
|---|---|
| Engagement Strategy | Activate / Add / Archive / Create / Delete / Remove / Update |
| Experiment | Activate / Create / Deactivate / Delete / Update |
| Global Control Group | Activate / Resume / Stop / Update |
| Message Frequency Rule | Create / Delete / Update |

### Other {#other}

| Category | Action |
|---|---|
| Field Group | Create / Delete / Update |

{{$include /help/_includes/do-not-localize/privacy/ai-augmented-audit-logs.md}}
