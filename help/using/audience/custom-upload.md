---
solution: Journey Optimizer
product: journey optimizer
title: Import audiences from a CSV file
description: Learn how to import an audience from a CSV file with custom upload and map its identity column to customer profiles
feature: Audiences, Profiles
topic: Content Management
role: User
level: Beginner
exl-id: 71c652ba-f38f-452c-9c1b-dcd728307baf
TQID: 'https://experienceleague.adobe.com/HkybhydJwQDHVEXCKM5o16ZNeiBk-n9mogm-2pwFKus'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: baecb07f-ce89-4ebb-9cd9-0f7c053f944f
    internal-label: Journey management
  - id: d2971708-e780-44bb-9e2a-72f139796afd
    internal-label: Customer
subfeature_v2:
  - id: b32bb433-f8c6-4931-8e52-e657230a3bf2
    internal-label: Audiences
  - id: ef9a83ca-eefa-47cf-aa34-f1a34715583a
    internal-label: Profiles
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
---
# Custom Upload {#custom-upload}

>[!BEGINSHADEBOX]

**On this page:** Learn how to import an audience from a CSV file using the Adobe Experience Platform Audience Portal and map its identity attribute to customer profiles.

>[!ENDSHADEBOX]

Adobe Experience Platform Audience Portal allows you to import an audience using a CSV file.

During the custom upload process, specify the CSV attribute to use as the identity and the profile identity it maps to. This establishes a link between the audience data and the profile. If the CSV file contains an identity value not found in the profile, a new profile is created with that identity value.

You select one column as the primary identity and specify its identity namespace. All the other columns become attributes of the audience, which you can use for personalization. They are not connected to the profile. [Learn how to use enrichment attributes](enrichment-attributes.md)

Keep the following in mind:

* The file must be in CSV format, have 26 columns or fewer, and be 1 GB or smaller. The column names in the first row cannot contain spaces or dashes.
* A sandbox can contain up to 50 audiences imported from CSV files. Federated Audience Composition audiences are not counted.
* By default, an imported audience expires after 30 days, and the expiration is reset if you update the audience. You can set a custom expiration.

>[!CAUTION]
>
>Custom upload audiences (CSV upload) cannot be used to target inbound channel actions, including in-app messages and web or code-based experiences. [Learn more about audience guardrails](target-audiences.md#guardrails)

![Import audience button at the top right of the Audiences Browse tab](assets/import-audience.png)

Detailed information on how to import audiences is available in Adobe Experience Platform [Segmentation Service documentation](https://experienceleague.adobe.com/en/docs/experience-platform/segmentation/ui/audience-portal#import-audience){target="_blank"}.

>[!NOTE]
>
>For custom upload audiences (CSV upload) and other external audiences, **[!UICONTROL Incremental read]** is not functionally supported today. This option, available in the recurring options of the [!UICONTROL Read audience] activity, normally processes only the profiles that entered the audience since the last run. For these audiences, the **entire audience** is retrieved on each recurrence, regardless of the Incremental read toggle setting. [Learn more about Incremental read](../building-journeys/read-audience.md)

Learn how to upload audiences in CSV format in video:

>[!VIDEO](https://video.tv.adobe.com/v/3421714?quality=12)

{{$include /help/_includes/do-not-localize/audience/ai-augmented-custom-upload.md}}
