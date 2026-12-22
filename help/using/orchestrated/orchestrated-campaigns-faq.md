---
solution: Journey Optimizer
product: journey optimizer
title: Orchestrated campaigns Frequently Asked Questions
description: Frequently Asked Questions about Journey Optimizer Orchestrated campaigns
version: Campaign Orchestration
exl-id: 6a660605-5f75-4c0c-af84-9c19d82d30a0
TQID: 'https://experienceleague.adobe.com/25WjNcE8jmkqH2TvJnyST510xamIV-seDXTmHj0QEYs'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: ad78185d-8f79-40ad-9bad-cbde74af74ee
    internal-label: Guardrails and limitations
  - id: b3538224-471e-4c63-a444-9b19d89ae29c
    internal-label: Activities
  - id: b423a773-0a58-4a77-b65d-3dd4ae6ef841
    internal-label: Campaign Orchestration
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
subfeature_v2:
  - id: b3a93754-a8b8-46eb-9421-7eccaeeb3dff
    internal-label: Best practices
  - id: b5e335a9-0e5f-4dda-8845-c4ac5dca2be4
    internal-label: Orchestration activities
topic_v2:
  - id: bcc5edb5-84c3-4940-9f84-ed88b6c16274
    internal-label: Experimentation
  - id: bce87dde-a4ab-44c9-8a18-ad66e4ddb377
    internal-label: Customer experience
  - id: c4147b6e-073b-4d3c-9ab1-d60f2f4434ef
    internal-label: Behavioral data
  - id: c7d04a2c-412a-4c9d-9d7a-4456eaa5adeb
    internal-label: Governance
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
  - id: fd2e3797-f2ea-4b36-a9af-52acf5e90513
    internal-label: Customer profiles
---
# Frequently asked questions {#faq-oc}

>[!BEGINSHADEBOX]

**On this page:** Find answers to frequently asked questions about Orchestrated campaigns, including data models, channels, activities, publication, and consent.

>[!ENDSHADEBOX]

You will find below Frequently Asked Questions about Adobe Journey Optimizer Orchestrated campaigns.

Need more details? Use the feedback options at the bottom of this page to raise your question, or connect with [Adobe Journey Optimizer community](https://experienceleaguecommunities.adobe.com/t5/adobe-journey-optimizer/ct-p/journey-optimizer?profile.language=en){target="_blank"}.

+++ What is Campaign orchestration?

Campaign Orchestration is a feature of Journey Optimizer that supports single-step or multi-step workflows that leverage the Relational Datastore to build and segment audiences for the purpose of batch engagement.

It brings a new type of campaigns to Journey Optimizer: **Orchestrated campaigns**. Orchestrated campaigns help brands run complex, one-to-many marketing campaigns at scale. They are designed for brand-initiated engagement, such as promotions, seasonal campaigns, or account-based communications.  

Compared with single-send/action campaigns, they bring **orchestration and sequencing** to outbound marketing: audiences move through a multi-step workflow together, rather than receiving a one-off blast.  

**Learn more**

* [Get started with Orchestrated campaigns](gs-orchestrated-campaigns.md)
* [Create your first Orchestrated campaign](gs-campaign-creation.md)

+++

+++ What can I do with an Orchestrated campaign?

Key capabilities include:

* **On-Demand Audiences**: Instantly build and refine target groups using relational queries.  
* **Multi-Entity Segmentation**: Create precise audiences by connecting customer data with related entities (e.g., accounts, purchases, bookings).  
* **Pre-Send Visibility**: See accurate audience counts before launching to optimize targeting.  
* **Multi-Step Workflows**: Run sequenced campaigns such as seasonal promotions, product launches, or loyalty offers.  

**Best practices**

* Define a **clear campaign objective** before designing workflows.  
* Start with a **pilot audience** to validate counts and logic before scaling.  
* Keep segmentation rules **as simple as possible** to optimize performance and transparency.  
* Use **consistent naming conventions** for audiences and campaigns to make management easier.  

**Learn more**

* [Create an Orchestrated campaign](create-orchestrated-campaign.md)
* [Work with campaign activities](activities/about-activities.md)
* [Build your rule using the query modeler](build-query.md)

+++

+++ How to get access Campaign orchestration?

To access Campaign Orchestration, your license must include either the **Journey Optimizer – Campaigns & Journeys** or the **Journey Optimizer - Campaigns** package. Contact your Adobe representative to confirm your license and update if needed.

**Learn more**

* [Get started with Orchestrated campaigns](gs-orchestrated-campaigns.md)
* [Adobe Journey Optimizer product description](https://helpx.adobe.com/legal/product-descriptions/adobe-journey-optimizer.html){target="_blank"}

+++

+++ How are Orchestrated campaigns different from Journeys?

* **Orchestrated campaigns**: Best for **batch, one-to-many** campaigns. Audiences progress in bulk, on a schedule.  
* **Journeys**: Best for **real-time, one-to-one** engagement. Each customer moves through the journey at their own pace, triggered by behavior or events.  

**Best practice**: Use them together — Journeys for triggered, reactive experiences, and Orchestrated campaigns for planned, calendar-based initiatives.

**Learn more**

* [Get started with Orchestrated campaigns](gs-orchestrated-campaigns.md)
* [Create your first journey](../building-journeys/journey-gs.md)
* [Get started with campaigns](../campaigns/get-started-with-campaigns.md)

+++

+++ What is multi-entity segmentation?

Campaign Orchestration in Adobe Journey Optimizer uses a relational database. This type of data model has separate schemas of data that are connected via 1:1 or 1:many relationships. This enables users to start a query on any schema – not just at recipient level- and then flip back and forth to other related schemas, such as purchases, products, bookings or recipient details providing great flexibility in how segments and audiences can be created and refined.

**Example** - Target all recipients with subscriptions expiring in the next 30 days. In Campaign Orchestration the query can start with the Subscriptions schema, search just the expiry date column of that schema and return all subscriptions due to expire, then roll up to the recipient data that is related to those specific subscriptions IDs returning results faster and more efficiently than data models that begin each query at the recipient level. 

**Learn more**

* [Get started with schemas and datasets](gs-schemas.md)
* [Configure a targeting dimension](target-dimension.md)
* [Build your rule using the query modeler](build-query.md)

+++

+++ How does the data model work?

Campaigns use a **relational database**. This allows you to query across different data sets (e.g., customers, products, subscriptions) and connect them flexibly for advanced segmentation.  

**Best practices**

* Organize datasets so that **relationships (joins)** reflect business logic.  
* Avoid unnecessary joins to keep queries performant.  
* Validate sample results before running large-scale extractions.  

**Learn more**

* [Get started with schemas and datasets](gs-schemas.md)
* [Create a schema manually](manual-schema.md)
* [Ingest data](ingest-data.md)

+++

+++ Can I personalize messages with relational data?

Yes. In Campaign Orchestration a recipient profile known as the 'People Entity' can be updated and that data used for personalization. Additionally, enriched data from linked entities in the relational database can also be used for personalization. You can use customer profiles along with linked data (like purchases or subscriptions) to personalize content across all supported channels.  

**Recommendations**

* Use **transactional and behavioral data** to make offers relevant.  
* Combine **static attributes** (e.g., loyalty tier) with **dynamic ones** (e.g., last purchase date).  
* Keep personalization concise—overloading messages with data can harm readability.  

**Learn more**

* [Use the Enrichment activity](activities/enrichment.md)
* [Add a channel activity in an Orchestrated campaign](activities/channels.md)

+++

<!--
## Do Orchestrated campaigns integrate with other Adobe solutions? {#integrations}

Yes. Campaign orchestration is natively integrated with:

* **Customer Journey Analytics**: Campaign orchestration reports are available.  
* **Real-Time CDP**: Audiences built in Campaigns can be read in Real-Time CDP.  
* **Federated Audience Composition (FAC)**: Available as an add-on.  
-->

+++ How do I test a signal-triggered orchestrated campaign before publishing?

While the campaign is in **Draft**, you can test it by defining **parameters** in the schedule and providing **test values** for each. Start the workflow, then call the trigger API (using the sample request from the schedule configuration or your own request with the same endpoint) to run the campaign with those test values. [Learn how to complete and test a signal-triggered campaign](trigger-orchestrated-campaign.md#build-and-test).

+++

+++ Can I revert a live orchestrated campaign back to draft?

Yes, in specific situations. The **[!UICONTROL Back to draft]** option is designed as a recovery mechanism to unpublish and revert a campaign to draft status.

This option is available for scheduled campaigns awaiting execution, or for live campaigns with execution errors. [Learn how to revert a live campaign back to draft](start-monitor-campaigns.md#back-to-draft)

+++

+++ What happens internally when I publish an Orchestrated campaign?

When you click **[!UICONTROL Publish]**, the following sequence occurs:

1. **Scheduler activation** — If a schedule is configured, the scheduler kicks in and triggers execution at the defined time.
1. **Save Audience activities run first** — Any Save audience activities execute before message activities. The audience shell is created in the Audience Portal and qualified profiles begin ingesting.
1. **Message execution begins** — Channel activities start processing for the first message activity in the workflow.
1. **Profile snapshot lookup** — Profile data is resolved against a snapshot taken at publication time, not the real-time profile, ensuring consistency across the entire execution.
1. **Consent evaluation** — Consent is honored directly from the profile record and is not re-evaluated at send time.
1. **Profile reconciliation** — Recipients are reconciled against Adobe Experience Platform Profiles at send time.
1. **Delivery log creation** — Delivery events are recorded in the `ajo_message_feedback_event` dataset.

**Learn more**

* [Publication-time execution sequence](start-monitor-campaigns.md#publication-sequence)
* [Start and monitor your Orchestrated campaigns](start-monitor-campaigns.md)

+++

+++ Why are my messages not sending after I publish the campaign?

Several situations can prevent messages from being sent after publication. Check the following in order:

1. **Sending confirmation pending (most common)** — For non-recurring campaigns, message delivery is paused by default until you explicitly confirm the send from the channel activity's properties pane. The campaign shows as **Live** but no messages go out until confirmed. [Learn more](start-monitor-campaigns.md#confirm-sending)

1. **Campaign is scheduled for a future time** — If a schedule is configured, the campaign is Live but execution has not started yet. Check the schedule settings and wait for the configured start time. [Learn more](create-orchestrated-campaign.md#schedule)

1. **Save Audience activities still ingesting** — Save Audience activities run before message activities at publication time. If audience ingestion is still in progress, message execution has not started yet. Monitor the activity status indicators in the canvas. [Learn more](start-monitor-campaigns.md#activities)

1. **Audience is empty** — The targeting query returned zero profiles. Review your segmentation rules and validate the audience count before republishing.

1. **All profiles opted out** — Consent is evaluated at send time against each profile. If all targeted profiles have opted out on the relevant channel, no messages are sent. [Learn more](../action/consent.md)

1. **Channel activity in error state** — An orange or red status indicator on the channel activity signals a blocking issue. Open the **[!UICONTROL Logs]** for details on the error and how to resolve it. [Learn more](start-monitor-campaigns.md#logs-tasks)

1. **Rate control throttling delivery** — If rate control is enabled on the channel activity, delivery may be slower than expected. Check the rate control settings in the channel activity properties pane. [Learn more](activities/channels.md#rate-control)

**Learn more**

* [Start and monitor your Orchestrated campaigns](start-monitor-campaigns.md)
* [Add a channel activity in an Orchestrated campaign](activities/channels.md)

+++

+++ Does publication use the real-time profile or a snapshot?

At publication time, profile data is resolved against a **snapshot taken at publication time**, not the real-time profile. This ensures consistency across the entire campaign execution — all activities process the same profile state regardless of how long the campaign runs.

Consent, however, is always honored from the current profile record and is not re-evaluated at send time.

Note that segmentation in Orchestrated campaigns is performed on Recipients (relational store), while message sending and consent checks are resolved against the Adobe Experience Platform Profile.

**Learn more**

* [Publication-time execution sequence](start-monitor-campaigns.md#publication-sequence)
* [What is the relationship between Recipient and Profile Entities?](#faq-oc)
* [Work with consent policies](../action/consent.md)

+++

+++ Which channels are supported?

You can create Orchestrated campaigns to send **emails**, **mobile messages**, **push notifications**, **direct mails**, **LINE messages**, and messages through **custom channels**.  

**Learn more**

* [Add a channel activity in an Orchestrated campaign](activities/channels.md)
* [Work with campaign activities](activities/about-activities.md)
* [Channels in journeys & campaigns](../channels/gs-channels.md#channels)

+++

+++ Can multiple communications and different channels be launched within the same Orchestrated campaign?

Yes, Orchestrated campaigns supports cross-channel orchestration. You can combine email, mobile message, push notification, direct mail, LINE, and custom channel activities into a multi-step campaign canvas to create comprehensive customer experiences.

**Learn more**

* [Add a channel activity in an Orchestrated campaign](activities/channels.md)
* [Work with campaign activities](activities/about-activities.md)

+++

+++ Are Orchestrated campaign templates available?

No, you cannot define or use campaign templates, but you can use content templates for your communications.

**Learn more**

* [Add a channel activity in an Orchestrated campaign](activities/channels.md)
* [Create an Orchestrated campaign](create-orchestrated-campaign.md)

+++

+++ Is the content designer for messages specific to Orchestrated campaigns?

No, the content designer, including the Email Designer, is common across all Journey Optimizer capabilities.

**Learn more**

* [Add a channel activity in an Orchestrated campaign](activities/channels.md)
* [Use the Enrichment activity](activities/enrichment.md)

+++

+++ How are the different channels connected in Orchestrated campaigns?

The channel component & runtime are common to all Journey Optimizer campaigns, however, supported channels differ. Orchestrated campaigns support email, mobile message, push notifications, direct mail, LINE, and custom channels.

**Learn more**

* [Add a channel activity in an Orchestrated campaign](activities/channels.md)
* [Guardrails and limitations](guardrails.md)

+++


+++ Can Orchestrated campaigns connect with outbound channels (web, inApp)?

No, inbound channels like web and in-app are not supported in Orchestrated campaigns. Only outbound channels (email, mobile message, push notifications, direct mail, LINE, and custom channels) are supported.

**Learn more**

* [Guardrails and limitations](guardrails.md)
* [Add a channel activity in an Orchestrated campaign](activities/channels.md)

+++

+++ What about permissions and consent?

Permissions and consent for Orchestrated campaigns and journeys are managed centrally in Adobe Experience Platform. These settings are applied across both solutions for each recipient prior to send.

**Best practices**

* Apply **centralized governance**—avoid managing consent separately at campaign level.  
* Periodically audit consent data to detect inconsistencies.  
* Respect **channel-specific opt-outs** — do not assume global consent covers all channels.  

**Learn more**

* [Get started with Orchestrated campaigns](gs-orchestrated-campaigns.md)
* [Guardrails and limitations](guardrails.md)

+++


+++ Can I do ad-hoc segmentation in Orchestrated campaigns?

In Campaign Orchestration, we refer to ad-hoc segmentation as 'Live segmentation' where you can access all the data available in the relational store in real time, build a complex query on top of it and get the result for instant activation through outbound channels (ex: Email + SMS).

**Tips**

* Use ad-hoc segmentation for **time-sensitive needs** (e.g., flash promotions).  
* Save and document useful queries so they can be reused in future campaigns.  
* Validate the audience count before activation to prevent under- or over-sending.  

**Learn more**

* [Build your rule using the query modeler](build-query.md)
* [Use the Build audience activity](activities/build-audience.md)
* [Configure a targeting dimension](target-dimension.md)

+++


+++ Does Campaign Orchestration only access data loaded via batch, or can it also query real-time updated tables (such as Analytics data)?

Journey Optimizer Campaign Orchestration can build ad-hoc queries on top of relational Schemas. Relational Schemas support Batch Sources only for now. In addition, the Read audience activity supports audiences created with Orchestrated campaigns, Custom upload, Federated Audience Composition, or Segmentation Service.

**Learn more**

* [Get started with schemas and datasets](gs-schemas.md)
* [Ingest data](ingest-data.md)
* [Use the Read audience activity](activities/read-audience.md)

+++

+++ Do Orchestrated campaigns support decisioning?

No, Orchestrated campaigns do not support decisioning capabilities. For decisioning features, use standard Journey Optimizer journeys or action campaigns instead.

**Learn more**

* [Get started with Experience Decisioning](../experience-decisioning/gs-experience-decisioning.md)
* [Create your first journey](../building-journeys/journey-gs.md)
* [Get started with campaigns](../campaigns/get-started-with-campaigns.md)

+++


+++ How does deployment across environments work?

Objects created in Orchestrated campaigns (for example, audiences and workflows) belong to the sandbox where they were created. To reuse an orchestrated campaign in another sandbox (for example, dev, stage, or production), copy it with **Sandbox tooling**: add the campaign to a package, publish the package, and import it into the target sandbox. The imported copy is created in **draft**, and **re-importing the same package creates a new campaign** rather than updating an existing one. A complete move often takes **more than one step**: you may need to align **channel configurations** (matching names in the target), **schemas**, and **datasets** through the same package or additional package imports—channel configurations are not copied with the campaign. There is no full pre-export checklist in the UI; use the import mapping flow and **post-import alerts** to finish setup. For details and limitations, see [Copy Journey Optimizer objects between sandboxes](../configuration/copy-objects-to-sandbox.md).

**Best practices**

* Maintain **separate sandboxes** for experimentation, QA, and production.
* Right after import, [duplicate the campaign](../campaigns/manage-campaigns.md#duplicate-a-campaign) and work from the duplicate so reporting shows feedback and tracking data correctly.
* After each import, validate the campaign end to end in the target sandbox before you publish.
* Document configurations and align with governance teams to reduce configuration drift between environments.

**Learn more**

* [Copy Journey Optimizer objects between sandboxes](../configuration/copy-objects-to-sandbox.md)
* [Get started with Orchestrated campaigns](gs-orchestrated-campaigns.md)
* [Guardrails and limitations](guardrails.md)

+++

<!--
## Are there recommended practices for running campaigns at scale? {#scale}

Yes, follow the best practices below:  

* **Plan campaigns around business calendars** (product launches, seasonal peaks) to align volume and resources.  
* Use **audience pre-views** before sending to confirm the expected size and avoid surprises.  
* Where possible, **stagger send times** to avoid overwhelming downstream systems (e.g., call centers, websites).  
* Establish a **monitoring routine**—track delivery logs, error rates, and opt-outs after each send.  
* Run **post-campaign analysis** in Customer Journey Analytics to refine targeting and orchestration for the next cycle.  
-->

+++ What is the relationship between Recipient and Profile Entities?

Segmentation is performed on Recipients while sending against the Adobe Experience Platform Profile. The Recipient target dimension extends the unified Profile with additional data that is used for segmentation within Orchestrated campaigns, while Recipient is reconciled with Profile at runtime for sending messages and check the consent policy and business rules. This reconciliation is useful for unifying business rules and consent application at profile level.

![Profile target dimension reconciled with the Real-Time Customer Profile for personalization](assets/recipients-and-profiles.png)

**Learn more**

* [Configure a targeting dimension](target-dimension.md)
* [Get started with schemas and datasets](gs-schemas.md)
* [Build your rule using the query modeler](build-query.md)

+++

+++ In which cases is it recommended to use Recipient vs. Profile Entities?

Answering 'Yes' suggests the best data store - but always confirm the best approach based on your use case and constraints with your Adobe representative.

|Relational Store | Real-Time Customer Profile |
|---------|----------|
| Is the source the data relational already? | Is the source of the data streaming? |
| Do you plan to ingest data as-it for marketing use cases? | Is data freshness a major requirement? |
| Is there a large volume of historical data (`>` 2 months) that is needed for marketing activation use cases? | Are there scenarios where in-the-moment action or decision require data? |
| Are there ad-hoc needs for audience creation, evaluation, and activation? | Can the behavioral data be limited to `<` 90 days using pre-computed aggregates?|
|  | Is data needed for personalizing messages in real-time?|

**Learn more**

* [Configure a targeting dimension](target-dimension.md)
* [Get started with schemas and datasets](gs-schemas.md)
* [Build your rule using the query modeler](build-query.md)

+++

+++ What is the maximum number of activities per Orchestrated campaign?

Two separate limits apply:

* **Channel activities** — A maximum of 10 channel activities per Orchestrated campaign (Email, Mobile message, Push, or Direct mail). Targeting and flow control activities do not count. Exceeding this limit when saving or publishing causes the operation to fail.

* **Canvas size** — Up to **500 activities** on the canvas. For maintainability, keep workflows under **100 activities** in practice.

**Learn more**

* [Guardrails and limitations](guardrails.md)
* [Work with campaign activities](activities/about-activities.md)

+++

+++ Is it possible to perform enrichments to add additional data?

Yes, you can enrich data from the relational store and from Adobe Experience Platform audiences. Use the Enrichment activity to enhance your audience data with additional attributes from related schemas.

**Learn more**

* [Use the Enrichment activity](activities/enrichment.md)
* [Use the Reconciliation activity](activities/reconciliation.md)

+++

+++ Must all filters be defined via audiences, or can some type of filter be configured?

Orchestrated campaigns support predefined filters: you can define and save a query as a filter, add it to your favorites, and reuse it in further segmentation tasks. Predefined filters can include parameters so you can enter values at time of use. [Learn how to work with predefined filters](predefined-filters.md).

**Learn more**

* [Build your rule using the query modeler](build-query.md)
* [Use the Build audience activity](activities/build-audience.md)
* [Work with predefined filters](orchestrated-rule-builder.md)

+++


## Additional Resources

For more learning and updates, explore the following resources:  

* [Orchestrated campaigns guardrails & limitations](guardrails.md)
* [Get started with schemas and datasets in Orchestrated campaigns](gs-schemas.md)
* [Create your first Orchestrated campaign](gs-campaign-creation.md)
* [Journey Optimizer Product Description](https://helpx.adobe.com/legal/product-descriptions/adobe-journey-optimizer.html){target="_blank"}
