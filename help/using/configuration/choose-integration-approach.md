---
solution: Journey Optimizer
product: journey optimizer
title: Choose an integration approach
description: Compare custom actions, external data sources, events, APIs, source connectors, and Adobe solution integrations to pick the right way to connect Journey Optimizer to your systems.
feature: Integrations
role: Developer
level: Intermediate
hide: true
keywords: integration, custom action, external data source, API, source connector
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
  - id: fe96aceb-8194-4a8a-a6b0-75302d02804d
    internal-label: Integrations
role_v2:
  - id: ff6a42d2-313e-452e-93a6-792e4fad9ff8
    internal-label: Developer
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
---
# Choose an integration approach {#choose-integration-approach}

>[!BEGINSHADEBOX]

**On this page:** Compare the ways to connect [!DNL Journey Optimizer] to your applications and systems, and pick the one that fits the direction of the data and the way you want to use it.

>[!ENDSHADEBOX]

[!DNL Journey Optimizer] connects to other systems in several ways. Each approach covers one direction of data and is configured in a different place, so start from what you need to do.

## Compare the approaches {#compare}

| I want to | Approach | Direction | Set up in |
| --------- | -------- | --------- | --------- |
| Call a REST API from a journey, send a message through a third-party system, or use the response in the journey | [Custom action](../action/action.md) | Journey Optimizer to your system | Journey Optimizer, by a technical user |
| Retrieve data from a REST API at journey runtime | [Custom action with a response](../action/action-response.md) or [external data source](../datasource/external-data-sources.md) | Your system to a journey | Journey Optimizer, by a technical user |
| Start a journey when something happens in my application | [Event](../event/about-events.md) sent through streaming ingestion | Your system to Journey Optimizer | Journey Optimizer and Experience Platform |
| Trigger a message or manage content and configuration from my own system | [Journey Optimizer API](../configuration/ajo-apis.md) | Your system to Journey Optimizer | Adobe Developer Console |
| Load customer data from a CRM, cloud storage, or database, and keep it available for audiences and profiles | [Source connector](../data/get-started-sources.md) | Your system to Experience Platform | Experience Platform |
| Send transactional messages through Adobe Campaign or sync data to Marketo Engage from a journey | [Adobe solution integration](../../rp_landing_pages/adobe-solutions-landing-page.md) | Journey Optimizer to the solution | Journey Optimizer |
| Use Adobe solutions such as Customer Journey Analytics, Experience Manager, or Workfront with Journey Optimizer | [Integrate with other solutions](../integrations/ajo-integrations.md) | Depends on the solution | Depends on the solution |

>[!NOTE]
>
>Use a custom action rather than an external data source when you need data from an external API. Custom actions now support responses, so they are the recommended option for external API use cases. To choose between calling an API at runtime and ingesting the data first, see [Choose your data access strategy](../datasource/about-data-sources.md#data-access-strategy).
>
>Only streamed events can trigger a journey. To use batch-ingested data, build an audience and use a **Read Audience** activity instead. See [Journey guardrails - Events](../start/guardrails.md#events-g).

## Protect the systems you call {#protect}

Journeys can send a high volume of calls to external systems. Before you go live, review the [guardrails for external systems](external-systems.md) and set limits with the [Capping API](capping.md) and the [Throttling API](throttling.md).

## Next steps {#next-steps}

* [Work with Journey Optimizer APIs](ajo-apis.md)
* [Get started with custom actions](../action/action.md)
* [Use and assign sandboxes](../administration/sandboxes.md)

{{$include /help/_includes/do-not-localize/configuration/ai-augmented-choose-integration-approach.md}}
