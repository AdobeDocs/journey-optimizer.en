---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Target Adobe Experience Platform audiences in Journey Optimizer campaigns and journeys, knowing where each audience type can be used, when audiences become available, and which guardrails apply.

**Intents:**

* Choose an audience for a campaign, so that the message is sent to all the individuals belonging to the selected audience.
* Make all individuals of an audience enter a journey with a Read audience activity.
* Build journey conditions based on audience membership with the Optimize activity.
* Make individuals enter or move forward in a journey based on audience entrances and exits with an Audience Qualification activity.
* Check where an audience type can be used and how long it takes before an audience is ready for use.
* Target profiles from a non-supported audience, such as a Customer Journey Analytics audience, by wrapping it in a new segment definition.

**Glossary:**

* **Read audience** *(product-specific)*: an orchestration activity that makes all individuals in the audience enter the journey and receive the messages included in the journey.
* **Audience Qualification** *(product-specific)*: an event activity that makes individuals enter or move forward in a journey based on Adobe Experience Platform audience entrances and exits.
* **Custom upload (CSV file)** *(product-specific)*: an audience type created by uploading a CSV file.
* **Composition workflow** *(product-specific)*: an audience type that results from an audience composition.
* **Execution field** *(product-specific)*: a setting in the channel configuration.

**Guardrails:**

* Only audiences generated using segment definition, composition workflows, custom upload (CSV file), and Federated Audience Composition can be targeted directly in Journey Optimizer journeys and campaigns.
* The use of audiences and attributes from audience composition is currently unavailable with Healthcare Shield or Privacy and Security Shield.
* Preview and proof are currently not supported for audiences created using CSV upload or Federated Audience Composition.
* Custom upload (CSV) audiences are not supported as targeting audiences for inbound channel actions (in-app messages, web and code-based experiences).
* For custom upload and Federated Audience Composition audiences, every record in the audience is activated, including any duplicates; during the next Real-time Customer Profile export, these records go through identity stitching, so the number of activated records may differ from the number of profiles after identity stitching.
* Audiences created using composition workflows, custom upload or Federated Audience Composition cannot be targeted in an Audience Qualification activity, due to their batch nature. Only audiences created using segment definitions can be used in this activity.
* For journeys using audiences from audience composition or custom upload, profile attributes are as fresh as the last batch evaluation at journey entry; after a Wait activity, the journey refreshes profile attributes from Real-time Customer Profile, so profile attributes may change during journey execution.
* Audiences are ready for use after ingestion completes, typically within one hour, but timing can vary. This is an estimate of audience availability only, not a guaranteed availability time, and it does not specify when enrichment attributes from custom upload audiences become available in journey conditions or personalization.
* Audiences resulting from compositions should be available 24 hours after publishing.
* For audiences resulting from batch segmentation jobs, activation may be delayed due to batch ingestion variability. For a Read-audience journey scheduled daily, if the segmentation job does not complete within the time window defined in the journey properties, the journey is skipped until its next occurrence.

**Applicability:**

| Audience type | Applies to |
|---|---|
| Batch audience (segment definition) | Journeys and campaigns |
| Streaming audience (segment definition) | Journeys and campaigns (primary use: journeys) |
| Edge audience (segment definition) | Journeys, campaigns, and inbound channels and surfaces such as web, in-app, and Experience Decisioning (primary use: inbound channels and surfaces) |
| Custom upload (CSV file) | Campaigns on outbound channels, and journeys with limitations (see Guardrails) |
| Composition workflow | Journeys and campaigns |
| Federated Audience Composition | Journeys and campaigns |
| Customer Journey Analytics audience | Does not apply directly: wrap it in a segment definition first |
| Data Distiller audience | Does not apply (not supported) |

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform.
* Canonical name: Federated Audience Composition — Acronym: FAC.
* Canonical name: Customer Journey Analytics — Acronym: CJA.
* Canonical name: Custom upload (CSV file) — variants: "custom upload (CSV) audiences", "CSV upload", "custom-upload audiences".
* Variants: "execution field" or "execution address", depending on the channel.
* Do not confuse: "Read audience" (makes all individuals in the audience enter the journey) ≠ "Audience Qualification" (makes individuals enter or move forward based on audience entrances and exits).

**FAQ:**

* **Which audiences can I select in campaigns and journeys?** Any audience generated using segment definitions, custom upload, composition workflows or Federated Audience Composition.
* **Can I use a custom upload (CSV) audience with in-app messages, web or code-based experiences?** No. Custom upload (CSV) audiences are not supported as targeting audiences for inbound channel actions. Select an audience created using a segment definition instead.
* **How long does it take before an audience is ready for use?** Audiences are ready after ingestion completes, typically within one hour, but timing can vary. Audiences resulting from compositions should be available 24 hours after publishing.
* **How do I target a Customer Journey Analytics audience?** Wrap it in a new segment definition in the Audience portal, then wait for the segmentation evaluation to complete before using it in your journeys and campaigns.
* **Why can the number of activated records differ from the number of profiles after identity stitching?** For custom upload and Federated Audience Composition audiences, every record in the audience is activated, including any duplicates, and these records go through identity stitching during the next Real-time Customer Profile export.
* **Can I use a composition, custom upload or Federated Audience Composition audience in an Audience Qualification activity?** No. Only audiences created using segment definitions can be used in this activity.

**Troubleshooting:**

* **Campaign fails with an upstream error:** the campaign uses a custom upload audience with an inbound channel. To target these channels, select an audience created using a segment definition.
* **Targeting fields such as personalEmail.address or mobilePhone.number are empty:** for custom upload and Federated Audience Composition audiences, when a match is not found between a record and a profile in Real-time Customer Profile, a new empty profile is created and linked to the enrichment attributes, which are stored in the data lake, so these fields cannot be used for targeting. You can specify the execution field in the channel configuration as 'identityMap', so that the attribute chosen as the identity at audience creation is the one used for targeting.

**Examples:**

* Read audience activity: with a "silver customer" audience, make all silver customers enter a journey, then send them a series of personalized messages.
* Audience Qualification activity: make all new silver customers enter a journey and send them messages.

**Best practices:**

* Verify that the audience and its enrichment attributes are available before using them in a journey.
* For Read-audience journeys scheduled daily, you can define a time window in the journey properties to ensure fresh audience data is available before journey execution.

**Related pages:**

* To use audience enrichment attributes, or for the available audience types: [Learn how to use audiences enrichment attributes in Journey Optimizer](/help/using/audience/about-audiences.md)
* For more on custom upload audiences: [Custom upload (CSV) audiences](/help/using/audience/custom-upload.md)
* For more on inbound channels: [inbound channel](/help/using/channels/gs-channels.md)
* To create an audience that can target inbound channels: [created using a segment definition](/help/using/audience/creating-a-segment-definition.md)
* To define the audience of a campaign: [Learn how to define the audience of a campaign](/help/using/campaigns/create-campaign.md)
* To configure a Read audience activity, schedule a Read-audience journey, or segment, exclude, or merge branches after entry: [Learn how to configure a Read audience activity](/help/using/building-journeys/read-audience.md)
* For profile refresh after a Wait activity: [Learn more about profile refresh after a Wait activity](/help/using/building-journeys/wait-activity.md)
* To use audiences in conditions: [Learn how to use audiences in conditions](/help/using/building-journeys/conditions.md)
* To configure an Audience Qualification activity: [Learn how to configure an Audience qualification activity](/help/using/building-journeys/audience-qualification-events.md)

**Personas:**

* **marketer:** Can choose an audience for a campaign and use a Read audience activity to make all individuals in the audience enter a journey. Can use the Optimize activity to build conditions based on audience membership, and an Audience Qualification activity to make individuals enter or move forward. The page states that only audiences created using segment definitions can be leveraged in an Audience Qualification activity. Where: "Target audiences in".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Choose an audience for a campaign, so that the message is sent to all the individuals belonging to the selected audience.
* **Next:** To define the audience of a campaign: [Learn how to define the audience of a campaign](/help/using/campaigns/create-campaign.md); To make all individuals in an audience enter a journey with a Read audience activity: [Learn how to configure a Read audience activity](/help/using/building-journeys/read-audience.md)

+++

<!-- ai-section-version: 1 | source-hash: d8c3fdcb -->
