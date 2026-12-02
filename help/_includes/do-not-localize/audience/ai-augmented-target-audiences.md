---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to target Adobe Experience Platform audiences in Journey Optimizer campaigns and journeys, including audience activation delays and the guardrails that apply to different audience types.

**Intents:**

* Choose an audience for a campaign, so that the message is sent to all the individuals belonging to the selected audience.
* Use a Read audience orchestration activity to make all individuals in an audience enter a journey, or use the Audience Qualification event activity to make individuals enter or move forward in a journey based on Adobe Experience Platform audience entrances and exits.
* Use the Optimize activity in a journey to build conditions based on audience membership, or, after entry, use Optimize activities (Condition method) to segment by attributes or behavior, exclude part of the population, or merge branches.
* For Read-audience journeys scheduled daily, define a time window in the journey properties to ensure fresh audience data is available before journey execution.
* For Custom upload and Federated Audience Composition audiences, specify the "execution field" (or "execution address" depending on the channel) in the channel configuration as 'identityMap', so that the attribute chosen as the identity at audience creation is the one used for targeting in Journey Optimizer.
* Target profiles from a non-supported audience, such as a Customer Journey Analytics audience, by wrapping it in a new segment definition in the Audience portal, then waiting for the segmentation evaluation to complete before using it in journeys and campaigns.

**Glossary:**

* **Read audience activity** *(product-specific)*: An orchestration activity in a journey that makes all individuals in the audience enter the journey and receive the messages included in the journey.
* **Audience Qualification event activity** *(product-specific)*: An event activity in a journey that makes individuals enter or move forward in the journey based on Adobe Experience Platform audience entrances and exits.

**Guardrails:**

* Only audiences generated using segment definition, composition workflows, custom upload (CSV file) and Federated Audience Composition can be targeted directly in Journey Optimizer journeys and campaigns.
* Batch audiences can be used in journeys and campaigns. Streaming audiences are primarily used in journeys and can also be used in campaigns. Edge audiences are primarily used for inbound channels and surfaces (such as web, in-app, and Experience Decisioning) and can also be used in journeys and campaigns.
* Custom upload audiences can be used in campaigns on outbound channels and in journeys with limitations, and are not supported on inbound channels. Data Distiller audiences are not supported.
* The use of audiences and attributes from audience composition is currently unavailable with Healthcare Shield or Privacy and Security Shield.
* Currently, preview and proof are not supported for audiences created using CSV upload or Federated Audience Composition.
* For Custom upload and Federated Audience Composition audiences, when a match is not found between a record and a profile in Real-time Customer Profile, a new empty profile is created and linked to the enrichment attributes stored in the data lake. Targeting fields typically used in Journey Optimizer (for example personalEmail.address, mobilePhone.number) are empty on this profile and cannot be used for targeting.
* For Custom upload and Federated Audience Composition audiences, every record in the audience is activated, including any duplicates. These records go through identity stitching during the next Real-time Customer Profile export, so the number of activated records may differ from the number of profiles after identity stitching.
* Custom upload (CSV) audiences are not supported as targeting audiences for inbound channel actions (in-app messages, web and code-based experiences). Campaigns that use a custom upload audience with an inbound channel fail with an upstream error. To target these channels, select an audience created using a segment definition.
* Audiences created using composition workflows, custom upload or Federated Audience Composition cannot be targeted in an Audience Qualification activity, due to their batch nature. Only audiences created using segment definitions can be leveraged in this activity.
* Audiences are ready for use in Journey Optimizer after ingestion completes. This is typically within one hour, but timing can vary. This estimate describes audience availability only: it does not specify when enrichment attributes from custom-upload audiences become available in journey conditions or personalization, and it is not a guaranteed availability time. Verify that the audience and its enrichment attributes are available before using them in a journey.
* Audiences resulting from compositions should be available 24 hours after publishing.
* For audiences resulting from batch segmentation jobs, activation may be delayed due to batch ingestion variability. For a Read-audience journey scheduled daily, if the segmentation job does not complete within the time window defined in the journey properties, the journey will be skipped until its next occurrence.

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Federated Audience Composition — Acronym: FAC
* Canonical name: Customer Journey Analytics — Acronym: CJA
* Canonical name: Custom upload — variants: Custom upload (CSV), CSV upload, custom upload (CSV file)

**FAQ:**

* **Which audiences can I target in Journey Optimizer campaigns and journeys?** Audiences generated using segment definition, composition workflows, custom upload (CSV file) and Federated Audience Composition can be targeted directly.
* **Where can I use batch, streaming, and edge audiences?** Batch audiences in journeys and campaigns. Streaming audiences primarily in journeys, and also in campaigns. Edge audiences primarily for inbound channels and surfaces (such as web, in-app, and Experience Decisioning), and also in journeys and campaigns.
* **Can I use a Data Distiller or custom upload audience in a campaign?** Data Distiller audiences are not supported. Custom upload audiences can be used in campaigns on outbound channels, and in journeys with limitations. They are not supported on inbound channels.
* **Can I use a custom upload audience with in-app messages, web or code-based experiences?** No. Custom upload (CSV) audiences are not supported for inbound channel actions; select an audience created using a segment definition instead.
* **Can I use a composition, custom upload or Federated Audience Composition audience in an Audience Qualification activity?** No. Only audiences created using segment definitions can be leveraged in this activity.
* **When are audiences ready for use?** After ingestion completes, typically within one hour, but timing can vary. Audiences resulting from compositions should be available 24 hours after publishing.
* **How fresh are profile attributes in journeys that use audiences from audience composition or custom upload?** Profile attributes are as fresh as the last batch evaluation at journey entry. After a Wait activity, the journey refreshes profile attributes from Real-time Customer Profile, fetching the latest available data, which means profile attributes may change during journey execution.
* **How do I target profiles from a Customer Journey Analytics audience?** Wrap it in a new segment definition in the Audience portal, then wait for the segmentation evaluation to complete to use it in journeys and campaigns.

**Examples:**

* Read audience activity: with a "silver customer" audience, you can make all silver customers enter a journey, then send them a series of personalized messages.
* Audience Qualification event activity: you can make all new silver customers enter a journey and send them messages.

**Related pages:**

* To use audiences enrichment attributes: [Learn how to use audiences enrichment attributes in Journey Optimizer](/help/using/audience/about-audiences.md)
* For Custom upload (CSV) audiences: [Custom upload (CSV) audiences](/help/using/audience/custom-upload.md)
* For inbound channels: [inbound channel](/help/using/channels/gs-channels.md)
* To create an audience using a segment definition: [created using a segment definition](/help/using/audience/creating-a-segment-definition.md)
* To define the audience of a campaign: [Learn how to define the audience of a campaign](/help/using/campaigns/create-campaign.md)
* To configure a Read audience activity, schedule a Read-audience journey, or segment, exclude or merge branches after entry: [Learn how to configure a Read audience activity](/help/using/building-journeys/read-audience.md)
* For profile refresh after a Wait activity: [Learn more about profile refresh after a Wait activity](/help/using/building-journeys/wait-activity.md)
* To use audiences in conditions: [Learn how to use audiences in conditions](/help/using/building-journeys/conditions.md)
* To configure an Audience Qualification activity: [Learn how to configure an Audience qualification activity](/help/using/building-journeys/audience-qualification-events.md)

**Personas:**

* **marketer:** Can choose an audience for a campaign, where the message is sent to all the individuals belonging to the selected audience. Can use a Read audience orchestration activity in a journey to make all individuals in the audience enter the journey. Can use the Audience Qualification event activity to make individuals enter or move forward in a journey based on Adobe Experience Platform audience entrances and exits. Can use the Optimize activity in a journey to build conditions based on audience membership. The page states that custom upload (CSV) audiences cannot be used with inbound channels (in-app messages, web and code-based experiences). Where: "Intents".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Choose an audience for a campaign, where the message is sent to all the individuals belonging to the selected audience.

+++

<!-- ai-section-version: 1 | source-hash: 22c00f25 -->
