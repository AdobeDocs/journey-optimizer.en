---
solution: Journey Optimizer
product: journey optimizer
title: Work with journey step events
description: Learn how to work with journey step events in Adobe Journey Optimizer - understand what they are, why they matter, and how to use them for analytics and optimization
feature: Journeys, Reporting
role: Developer, Admin, User
level: Intermediate, Experienced
keywords: journey, step events, analytics, reporting, monitoring, XDM
exl-id: 2e7c5ea5-d8c5-416d-ab88-d2bc02043558
TQID: 'https://experienceleague.adobe.com/PSXSN-31GNlM0zBKcCvdKPciHt5zhQPPCffFrUoIxUs'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: b49ca41f-eb7a-4f4b-abeb-a97c06fd0c04
    internal-label: Track and monitor
  - id: d998adac-2f81-400b-a669-d07bb196e4eb
    internal-label: Journeys
  - id: a9f73820-6899-47c2-a597-3fec28ab756a
    internal-label: Reporting
subfeature_v2:
  - id: d145add9-d5b9-481b-aa8a-e15e6bb7f813
    internal-label: Performance monitoring
  - id: a7289281-9ae4-47b1-b8cf-4028b98af776
    internal-label: Deliverability
  - id: b5afe8bf-bda6-41b5-ba06-922638872d63
    internal-label: Metrics catalog
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
  - id: c66ffd68-0f65-42bb-aa23-b4020f12e0bd
    internal-label: Admin
  - id: ff6a42d2-313e-452e-93a6-792e4fad9ff8
    internal-label: Developer
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
  - id: d378ca77-2da1-4f39-ad92-1917fe974a38
    internal-label: Experienced
topic_v2:
  - id: a004cc84-67b9-4a33-a3a7-8ec7273ef4dc
    internal-label: Metadata
  - id: aa2f3246-cb95-4b30-8899-fdf7d73550cc
    internal-label: Reporting
  - id: b4dd41a7-ccf8-4e9d-918e-acaab534a307
    internal-label: Data quality
  - id: bcc5edb5-84c3-4940-9f84-ed88b6c16274
    internal-label: Experimentation
  - id: c1579802-ddd4-4214-8a91-97b2066abe11
    internal-label: Troubleshooting
  - id: c7d04a2c-412a-4c9d-9d7a-4456eaa5adeb
    internal-label: Governance
  - id: cdd65e7e-8839-44a2-bc21-0e03623b5dd1
    internal-label: Optimization
  - id: df401a2a-327d-468c-a5e4-b7b7ccd071a0
    internal-label: Data integration
  - id: e0eb8757-182f-49f3-94a4-1587d16f5094
    internal-label: Personalization
  - id: e1e0219c-f879-479f-8427-888ed2a6e9c2
    internal-label: Insights
  - id: ebde5b41-29c9-4f5e-9ef6-1197e85409e3
    internal-label: Data management
  - id: f4e6943a-c91a-4134-a2c7-f4f20cfff2f0
    internal-label: Privacy
  - id: fd2e3797-f2ea-4b36-a9af-52acf5e90513
    internal-label: Customer profiles
---
# Work with journey step events {#work-with-journey-step-events}

>[!BEGINSHADEBOX]

**On this page:** Learn what journey step events are in Adobe Journey Optimizer, why they matter, and how to use them for analytics, monitoring, and optimization through Adobe Experience Platform.

>[!ENDSHADEBOX]

Journey step events are automatically generated events that capture detailed information about each step a [profile](../audience/get-started-profiles.md) takes as they progress through a [journey](../building-journeys/journey.md) in Adobe Journey Optimizer. These events provide comprehensive visibility into [journey performance](../building-journeys/report-journey.md) and enable powerful analytics capabilities.

## What are journey step events {#what-are-step-events}

Journey step events are system-generated [XDM (Experience Data Model)](https://experienceleague.adobe.com/docs/experience-platform/xdm/home.html){target="_blank"} events that Adobe Journey Optimizer automatically creates and sends to [Adobe Experience Platform](https://experienceleague.adobe.com/docs/experience-platform/landing/home.html){target="_blank"} whenever a profile moves from one node to another in a journey. Each event corresponds to a specific [journey activity](../building-journeys/about-journey-activities.md) or transition in the customer's journey experience.

There are two main types of journey step events:

- **journeyStepEvent**: Events related to individual profile progression through journey steps
- **journeyStepProfileEvent**: Events that include additional profile context information

### What triggers journey step events? {#event-triggers}

Journey step events are generated automatically for various journey activities:

- **Entry events**: When a profile [enters a journey](../building-journeys/entry-management.md)
- **Action execution**: When [messages are sent](../building-journeys/journey-action.md) or [custom actions](../building-journeys/using-custom-actions.md) are performed 
- **Condition evaluation**: When profiles pass through [conditions](../building-journeys/conditions.md) and decision points
- **Wait activities**: When profiles enter and exit [wait nodes](../building-journeys/wait-activity.md)
- **Exit events**: When profiles complete or [exit a journey](../building-journeys/end-journey.md)
- **Error handling**: When errors occur during journey execution

>[!NOTE]
>
>Journey step events are activated by default on all instances. You cannot modify or update the [schemas and datasets](sharing-overview.md) that have been created during provisioning for step events. These schemas and datasets are in read-only mode.

Learn more about [journey step event schemas](sharing-field-list.md).

## Why journey step events matter {#why-step-events-matter}

Journey step events provide critical value for organizations using Adobe Journey Optimizer:

### Real-time analytics and monitoring {#real-time-analytics}

- **Journey performance tracking**: Monitor how profiles flow through your journeys in real time using [live reports](live-report.md)
- **Conversion analysis**: Understand drop-off points and successful conversion paths with [journey analytics](journey-global-report-cja.md)
- **Error detection**: Identify and troubleshoot issues as they occur through [monitoring and alerts](alerts.md)

### Data integration and insights {#data-integration}

- **Cross-platform analysis**: Combine journey data with other [Adobe Experience Platform data sources](../datasource/adobe-experience-platform-data-source.md)
- **Customer 360 view**: Create comprehensive [customer profiles](../audience/get-started-profiles.md) that include journey interactions  
- **Attribution modeling**: Connect journey touch points to downstream business outcomes using [Customer Journey Analytics](cja-ajo.md)

### Optimization opportunities {#optimization}

- **A/B testing insights**: Analyze the performance of different journey paths using [experimentation](campaign-global-report-cja-experimentation.md)
- **Personalization enhancement**: Use journey behavior data to improve future experiences with [dynamic content](../personalization/dynamic-content.md)
- **Operational efficiency**: Identify bottlenecks and optimize [journey design](../building-journeys/using-the-journey-designer.md)

## How to use journey step events {#how-to-use-step-events}

### Accessing journey step event data {#accessing-data}

Journey step event data is automatically stored in Adobe Experience Platform and can be accessed through:

1. **Data Lake queries**: Use SQL to query the `journey_step_events` dataset with [Query Service](https://experienceleague.adobe.com/docs/experience-platform/query/home.html){target="_blank"}
2. **Customer Journey Analytics**: Analyze journey data through [advanced analytics tools](cja-ajo.md)
3. **Real-time reporting**: Access data through Journey Optimizer's [built-in reporting capabilities](gs-reports.md)
4. **APIs**: Programmatically access event data for custom applications

Learn more about [accessing datasets](../data/datasets-query-examples.md).

When you ingest query results into a custom schema, select only the fields that you need instead of using `SELECT *`. Learn more about the [INSERT INTO syntax](https://experienceleague.adobe.com/en/docs/experience-platform/query/sql/syntax){target="_blank"}.

### Key data points available {#key-data-points}

Journey step events capture comprehensive information including:

- **Journey identification**: [Journey ID, version, and name](sharing-journey-fields.md)
- **Profile information**: [Profile ID and associated identities](sharing-identity-fields.md) 
- **Step details**: [Node name, step type, and execution status](sharing-common-fields.md)
- **Timestamps**: Precise timing of each journey step
- **Action results**: [Success/failure status and execution details](sharing-execution-fields.md)
- **Error information**: Detailed [error codes and descriptions](sharing-field-list.md#discarded-events) when issues occur

Explore all [available field definitions](sharing-field-list.md).

### Common use cases {#common-use-cases}

**Performance monitoring**

```sql
-- Example: Count profiles entering a journey in the last 24 hours
SELECT count(distinct _experience.journeyOrchestration.stepEvents.profileID)
FROM journey_step_events 
WHERE _experience.journeyOrchestration.stepEvents.journeyVersionID = '<journey-id>'
AND _experience.journeyOrchestration.stepEvents.nodeType='start'
AND DATE(timestamp) > (now() - interval '24' hour);
```

**Error analysis**

```sql
-- Example: Identify errors by journey node
SELECT _experience.journeyOrchestration.stepEvents.nodeName,
       count(distinct _experience.journeyOrchestration.stepEvents.profileID)
FROM journey_step_events
WHERE _experience.journeyOrchestration.stepEvents.actionExecutionError IS NOT NULL
GROUP BY _experience.journeyOrchestration.stepEvents.nodeName;
```

**Custom action analysis**

Use journey step events to verify that Journey Optimizer executed a custom action, and to inspect its status, latency, and error details:

```sql
-- Example: Inspect custom action execution for a given custom action and profile in a journey
SELECT
  timestamp,
  _experience.journeyOrchestration.stepEvents.actionID AS action_id,
  _experience.journeyOrchestration.stepEvents.actionName AS action_name,
  _experience.journeyOrchestration.stepEvents.actionType AS action_type,
  _experience.journeyOrchestration.stepEvents.stepStatus AS step_status,
  _experience.journeyOrchestration.stepEvents.actionExecutionError AS action_execution_error,
  _experience.journeyOrchestration.stepEvents.actionExecutionErrorCode AS action_execution_error_code
FROM journey_step_events
WHERE _experience.journeyOrchestration.stepEvents.journeyVersionID = '<journey-version-id>'
AND _experience.journeyOrchestration.stepEvents.actionType = 'customHttpAction'
AND _experience.journeyOrchestration.stepEvents.profileID = '<profile-id>'
AND _experience.journeyOrchestration.stepEvents.nodeName = '<node-name>'
ORDER BY timestamp DESC;
```

>[!NOTE]
>
>This query is scoped to a single profile and journey node. Without the `profileID` and `nodeName` filters, the query can return a large number of rows, especially for high-volume journeys or journeys that contain multiple custom action nodes.

This query reports execution details on the Journey Optimizer side only. A successful result does not confirm that the external system delivered a message — check the external service's logs or reporting for downstream delivery status. Learn how to [choose the correct dataset](../data/datasets-query-examples.md#choose-the-correct-dataset) for message-delivery feedback.

**Journey funnel analysis**

- Track conversion rates at each journey step
- Identify where profiles most commonly exit the journey
- Measure time spent in different journey phases

Learn more about [query techniques for funnel analysis](query-examples.md#common-queries).

## Samples and resources {#samples-resources}

### Query examples and templates {#query-examples}

Explore comprehensive query examples for common journey step event analysis:

- **[Journey step event query examples](query-examples.md)**: Ready-to-use SQL queries for common analytics scenarios
- **[Dataset query samples](../data/datasets-query-examples.md#journey-step-event)**: Examples of querying journey step event datasets
- **[Profile-based queries](query-examples.md#profile-based-queries)**: Track individual profile journeys and interactions

### Field documentation {#field-documentation}

Understand the complete data structure of journey step events:

- **[Journey step event field list](sharing-field-list.md)**: Comprehensive reference of all available fields
- **[Common fields](sharing-common-fields.md)**: Shared fields across journeyStepEvent and journeyStepProfileEvent
- **[Action execution fields](sharing-execution-fields.md)**: Fields specific to action execution tracking
- **[Journey fields](sharing-journey-fields.md)**: Journey-specific metadata and identifiers

### Best practices and troubleshooting {#best-practices}

**Performance optimization**

- Use `journeyVersionID` instead of `journeyVersionName` for better query performance ([learn more about journey properties](../building-journeys/expression/journey-properties.md))
- Filter by date ranges to improve query speed on large datasets
- Leverage profile identities that match your [journey namespace configuration](../building-journeys/entry-management.md)

**Data quality**

- Regularly monitor for [discarded events](sharing-field-list.md#discarded-events) to identify data issues
- Validate that event schemas match your analysis requirements
- Implement proper error handling in custom queries

**Analytics strategies**

- Combine journey step events with [message feedback data](../data/datasets-query-examples.md#message-feedback-event-dataset) for complete attribution
- Use time-based analysis to understand journey velocity and bottlenecks

### Advanced analytics capabilities {#advanced-analytics}

**Customer Journey Analytics integration**
Journey step events can be analyzed using [Customer Journey Analytics](cja-ajo.md) for:

- Advanced attribution modeling
- Cross-channel journey visualization  
- Predictive analytics on journey outcomes

Learn how to [configure Customer Journey Analytics](report-gs-cja.md) for Journey Optimizer data.

## Additional resources {#additional-resources}

### Documentation links {#documentation-links}

- **[Journey step sharing overview](sharing-overview.md)**: Understanding how journey data flows to Adobe Experience Platform
- **[Adobe Journey Optimizer Schema Reference](https://experienceleague.adobe.com/en/tools/ajo-schemas){target="_blank"}**: Complete XDM schema reference
- **[Journey Optimizer reporting](report-gs-cja.md)**: Overview of reporting capabilities in Journey Optimizer

### Integration guides {#integration-guides}

- **[Adobe Customer Journey Analytics](cja-ajo.md)**: Analyzing Journey Optimizer data in CJA
- **[Data management](../data/export-datasets.md)**: Exporting and managing journey data
- **[Privacy and governance](../privacy/audit-logs.md)**: Data governance considerations for journey events


**Next steps:**

- Start with [creating your first journey reports](sharing-overview.md)
- Explore [query examples](query-examples.md) for specific use cases  
- Learn about [journey management best practices](../building-journeys/journey.md)

{{$include /help/_includes/do-not-localize/reports/ai-augmented-journey-step-events-overview.md}}
