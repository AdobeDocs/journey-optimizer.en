---
solution: Journey Optimizer
product: journey optimizer
title: AJO Message Export schema
description: Learn about the fields available in the AJO Message Export Dataset
feature: Channel Configuration
topic: Administration
role: Admin
level: Experienced
keywords: export, messages, dataset, schema, emails, SMS
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
subfeature_v2:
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
---
# AJO Message Export schema {#ajo-message-export-schema}

>[!BEGINSHADEBOX]

**On this page:** Explore the structure and individual fields of the AJO Message Export Dataset that stores sent email and mobile message content in Adobe Experience Platform.

>[!ENDSHADEBOX]

When **Message Export** is enabled on an Email or mobile channel configuration, sent message content is written to the **AJO Message Export Dataset** in [!DNL Adobe Experience Platform].

This section lists the fields available in the exported dataset.

For an overview of the Message Export feature, enablement steps, and supported use cases, see [Message export in Journey Optimizer](message-export.md).

## Dataset fields

+++ _experience

**Field:** `_experience`  
**Type:** object

+++

+++ _experience > customerJourneyManagement

**Field:** `customerJourneyManagement`  
**Type:** object

+++

+++ _experience > customerJourneyManagement > messageDeliveryMetadata

**Field:** `messageDeliveryMetadata`  
**Type:** object

+++

+++ _experience > customerJourneyManagement > messageDeliveryMetadata > emailMetadata

**Field:** `emailMetadata`  
**Type:** object

* recipient

  **Field:** `recipient`  
  **Type:** object

  * bcc

    **Field:** `bcc`  
    **Type:** array of strings

  * cc

    **Field:** `cc`  
    **Type:** array of strings

  * email

    **Field:** `email`  
    **Type:** string

  * name

    **Field:** `name`  
    **Type:** string

* sender

  **Field:** `sender`  
  **Type:** object

  * email

    **Field:** `email`  
    **Type:** string

  * errorEmail

    **Field:** `errorEmail`  
    **Type:** string

  * name

    **Field:** `name`  
    **Type:** string

  * replyToEmail

    **Field:** `replyToEmail`  
    **Type:** string

  * replyToName

    **Field:** `replyToName`  
    **Type:** string

+++

+++ _experience > customerJourneyManagement > messageDeliveryMetadata > smsMetadata

**Field:** `smsMetadata`  
**Type:** object

* recipient

  **Field:** `recipient`  
  **Type:** object

  * number

    **Field:** `number`  
    **Type:** string

* sender

  **Field:** `sender`  
  **Type:** object

  * numbers

    **Field:** `numbers`  
    **Type:** array of strings

+++

+++ _experience > customerJourneyManagement > messageExecution

**Field:** `messageExecution`  
**Type:** object

* audience

  **Field:** `audience`  
  **Type:** object

  * id

    **Field:** `id`  
    **Type:** string

  * type

    **Field:** `type`  
    **Type:** string

* fragmentPublicationIDs

  **Field:** `fragmentPublicationIDs`  
  **Type:** array of strings

* metadata

  **Field:** `metadata`  
  **Type:** map

  * [Map Key]

    **Type:** string

* parentSourceMeta

  **Field:** `parentSourceMeta`  
  **Type:** object

  * sourceActionID

    **Field:** `sourceActionID`  
    **Type:** string

  * sourceID

    **Field:** `sourceID`  
    **Type:** string

  * sourceType

    **Field:** `sourceType`  
    **Type:** string

  * sourceVersionID

    **Field:** `sourceVersionID`  
    **Type:** string

* batchInstanceID

  **Field:** `batchInstanceID`  
  **Type:** string

* campaignActionID

  **Field:** `campaignActionID`  
  **Type:** string

  >[!NOTE]
  >
  >The action ID is unique only within a campaign, so the same value can appear on different action nodes and in different journeys. To identify a campaign action, combine `campaignVersionID` and `campaignActionID`.

* campaignID

  **Field:** `campaignID`  
  **Type:** string

* campaignVersionID

  **Field:** `campaignVersionID`  
  **Type:** string

* journeyActionID

  **Field:** `journeyActionID`  
  **Type:** string

* journeyVersionID

  **Field:** `journeyVersionID`  
  **Type:** string

* journeyVersionInstanceID

  **Field:** `journeyVersionInstanceID`  
  **Type:** string

* journeyVersionNodeID

  **Field:** `journeyVersionNodeID`  
  **Type:** string

* messageExecutionID

  **Field:** `messageExecutionID`  
  **Type:** string

* messageID

  **Field:** `messageID`  
  **Type:** string

* messagePublicationID

  **Field:** `messagePublicationID`  
  **Type:** string

* messageType

  **Field:** `messageType`  
  **Type:** string

* waveID

  **Field:** `waveID`  
  **Type:** string

+++

+++ _experience > customerJourneyManagement > messageProfile

**Field:** `messageProfile`  
**Type:** object

* channel

  **Field:** `channel`  
  **Type:** object

  * contentTypes

    **Field:** `contentTypes`  
    **Type:** array of strings

  * locationTypes

    **Field:** `locationTypes`  
    **Type:** array of strings

  * metricTypes

    **Field:** `metricTypes`  
    **Type:** array of strings

  * _id

    **Field:** `_id`  
    **Type:** string

  * _type

    **Field:** `_type`  
    **Type:** string

  * mediaAction

    **Field:** `mediaAction`  
    **Type:** string

  * mediaType

    **Field:** `mediaType`  
    **Type:** string

  * mode

    **Field:** `mode`  
    **Type:** string

  * referringSource

    **Field:** `referringSource`  
    **Type:** string

  * typeAtSource

    **Field:** `typeAtSource`  
    **Type:** string

* isSendTimeOptimized

  **Field:** `isSendTimeOptimized`  
  **Type:** boolean

* isTestExecution

  **Field:** `isTestExecution`  
  **Type:** boolean

* messageProfileID

  **Field:** `messageProfileID`  
  **Type:** string

* messageProfileTrackingID

  **Field:** `messageProfileTrackingID`  
  **Type:** string

* requestID

  **Field:** `requestID`  
  **Type:** string

* secondaryDimensionID

  **Field:** `secondaryDimensionID`  
  **Type:** string

* secondaryDimensionName

  **Field:** `secondaryDimensionName`  
  **Type:** string

* variant

  **Field:** `variant`  
  **Type:** string

+++

+++ _experience > customerJourneyManagement > messageRenderedContent

**Field:** `messageRenderedContent`  
**Type:** object

* emailContent

  **Field:** `emailContent`  
  **Type:** object

  * html

    **Field:** `html`  
    **Type:** string

  * subject

    **Field:** `subject`  
    **Type:** string

  * text

    **Field:** `text`  
    **Type:** string

* smsContent

  **Field:** `smsContent`  
  **Type:** object

  * media

    **Field:** `media`  
    **Type:** string

  * message

    **Field:** `message`  
    **Type:** string

  * title

    **Field:** `title`  
    **Type:** string

+++

+++ identityMap

**Field:** `identityMap`  
**Type:** map

* [Map Key]

  **Type:** array of objects

  * authenticatedState

    **Field:** `authenticatedState`  
    **Type:** string

  * id

    **Field:** `id`  
    **Type:** string

  * primary

    **Field:** `primary`  
    **Type:** boolean

+++

+++ eventType

**Field:** `eventType`  
**Type:** string

+++

+++ producedBy

**Field:** `producedBy`  
**Type:** string

+++

+++ timestamp

**Field:** `timestamp`  
**Type:** dateTime

+++

{{$include /help/_includes/do-not-localize/configuration/ai-augmented-message-export-schema.md}}
