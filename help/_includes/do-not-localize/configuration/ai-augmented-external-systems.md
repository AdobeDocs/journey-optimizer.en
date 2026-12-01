---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page presents the guardrails and best practices Journey Optimizer provides when integrating an external system through custom data sources and custom actions: capping and throttling APIs, endpoints with slow response time, journey timeout and retries.

**Intents:**

* Protect an external system from over-loading by limiting the number of events sent per second with the Capping API or the Throttling API.
* Evaluate the capacity of an external API called by custom actions and define a capping or throttling configuration so that the system does not saturate.
* Understand how custom action calls to an endpoint with a response time greater than 0.75 seconds are handled.
* Define the timeout duration of a journey in the properties of the journey.
* Understand how retries work during the timeout duration and how they use capping slots.
* Decide when to use the egress proxy and when to use the Capping API or the Throttling API.

**Glossary:**

* **Capping API** *(product-specific)*: API used to limit the number of events sent per second to an external system. If the limit set in the API is reached, the call is rejected.
* **Throttling API** *(product-specific)*: API used to limit the number of events sent per second to an external system. If the limit set in the API is reached, the call is queued for up to 6 hours and processed as soon as possible in the order the calls were received.
* **API engine** *(product-specific)*: every API call performed by journeys passes through it.
* **Slow custom action service** *(product-specific)*: dedicated service through which the custom action calls of an endpoint with a response time greater than 0.75 seconds are routed, instead of the default service.
* **Circuit breaker mechanism** *(product-specific)*: protection of the slow custom action service that temporarily caps all calls for up to 5 minutes if more than 20% of calls in any 120-second window exceed 5 seconds.
* **Timeout duration** *(product-specific)*: maximum duration when calling an external system, defined in each journey in the properties of the journey. It is global to all external calls (external API calls in custom actions and custom data sources).
* **Egress proxy** *(product-specific)*: provides a static IP address for outbound calls from Journey Optimizer Custom actions to external systems.

**Guardrails:**

* Journeys APIs support up to 5,000 events per second.
* Capping rules are configured at sandbox level, for a specific endpoint (the URL called), but global to all journeys of that sandbox. Capping is available on both data sources and custom actions.
* Throttling rules are configured on production sandboxes only, for a specific endpoint, but global to all journeys across all sandboxes. Throttling is only available on custom actions.
* One throttling configuration per organization (hard limit).
* The maxCallsCount value has to be greater than 1.
* For external data sources, the maximum number of calls per second is 15 (default). It can be increased for private external data sources by contacting Adobe to include the endpoint in the allowlist; this is not an option for public external data sources.
* If a datasource uses a custom authentication with a different endpoint than the one used for the datasource, you need to contact Adobe to also include that endpoint in the allowlist.
* By default, there is no throttling rule, but a capping limit of 300,000 calls over one minute is defined for all custom actions, per host and per sandbox (default). The "per host" limit applies at the domain level (for example, example.com). It can be overridden by defining a greater capping or throttling limit through the Capping/Throttling APIs.
* The slow custom action service applies a capping limit of 150,000 calls every 30 seconds (hard limit), enforced using a sliding window that can begin at any millisecond within that 30-second period.
* The circuit breaker mechanism of the slow custom action service only applies if there are at least 200 calls in the 120-second window. It is currently available in a few regions and is being progressively rolled out to all regions.
* The timeout duration is set to 30 seconds by default and must be between 1 second and 30 seconds.
* After the first call, a maximum of three retries can be performed until the end of the timeout duration is reached. The number of retries and the time between each retry cannot be changed.
* Each retry uses one capping slot.
* With the IP proxy enabled and a throttling configuration defined on the targeted endpoint, the estimated number of connections (not guaranteed) is 50 connections between 200 and 2000 c/s, 75 connections between 2000 and 3000, 100 connections between 3000 and 4000, and 125 connections between 4000 and 5000.
* If no throttling configuration is defined on an endpoint, the Journey Optimizer engine can get to a high number of connections (more than 2,000).

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Do not confuse: egress proxy ≠ Capping API or Throttling API. The egress proxy does not control throughput, rate limits, or the number of concurrent connections; the Capping API and the Throttling API manage call volume and connection limits.

**FAQ:**

* **How can I configure a capping or throttling rule? Is there a default rule?** Use the Capping API or the Throttling API. By default, there is no throttling rule but a capping limit of 300,000 calls over one minute for all custom actions, per host and per sandbox, which you can override by defining a greater capping or throttling limit.
* **How many retries are performed? Can I change the number of retries or define a minimum wait period between retries?** A maximum of three retries can be performed after the first call, until the end of the timeout duration is reached. The number of retries and the time between each retry cannot be changed.
* **Where can I configure the timeout? Is there a maximum value?** In each journey, the timeout duration is configured in the properties of the journey. It must be between 1 second and 30 seconds.
* **What is the egress proxy and when should I use it?** The egress proxy provides a static IP address for outbound calls from Custom actions. Use it when your third-party endpoints require IP allowlisting. Contact Adobe to enable it for your organization.
* **What is the max number of connections opened by Journey Optimizer when custom actions are used?** With the IP proxy enabled and a throttling configuration defined on the targeted endpoint, the number of connections is based on the rate, from 50 to 125 connections (estimates). To get a limited number of connections, customers need to use a throttling configuration.
* **What happens to events that remain in the throttling queue for more than 6 hours?** They are logged as a step event with an `actionExecutionError` status of `timedout`.

**Troubleshooting:**

* `timedout` status in `actionExecutionError`: used for calls that exceed the journey timeout duration and for calls dropped after exceeding the 6-hour throttling queue limit, so the status can indicate either case.
* Timeout error in reporting: a call is counted as a timeout error when the first call lasts longer than the timeout duration (the call is canceled and there is no retry), or when the end of the timeout duration is reached during the retries (the call is canceled).
* Event removed without a step event (throttling queue): under sustained heavy backlog, an event can remain unread by the queue for around 24 hours, at which point the underlying queue infrastructure removes it directly, without generating a step event.
* Capping errors on a slow endpoint: once the 30-second sliding window of the slow custom action service is full, additional calls are rejected with capping errors. The system does not wait for the next fixed interval.

**Examples:**

* Shared capping or throttling rule: with a rule of 200 calls per second for an external system called by a custom action in 10 different journeys, if one journey receives 300 calls per second, it uses the 200 slots available and discards or queues the 100 remaining slots. The other 9 journeys do not have any slot left.
* Custom action capacity: if Journey Optimizer sends 1000 calls per second and your system can only support 200 calls per second, you need to define a capping or throttling configuration so that your system does not saturate.
* Timeout of 5 seconds: if the first call lasts less than 5 seconds, the call is successful and no retry is performed. If the first call fails after 2 seconds (the external system returns an error), 3 seconds are left for retries, if capping slots are available; if one of the three retries is successful before the end of the 5 seconds, the call is performed, and there is no error.

**Best practices:**

* Leave at least a one-minute buffer between the external API's token expiration period and your Journey Optimizer `cacheDuration` setting, especially under heavy workloads, to avoid expiration mismatches and 401 errors (recommended).
* Do not configure custom actions with endpoints that have slow response times, because slow endpoints can cause delays across all queued actions in the pipeline (recommended).
* Because responses are supported in custom actions, you should use custom actions instead of data sources for external data source use cases (recommended).
* Adapt the configuration to your use cases: all external systems are different in terms of performance.
* Choose the timeout duration according to the use case: if you want to send your message quickly, for example when the client enters the store, you do not want to set up a long timeout. The longer the timeout is, the more items are placed in queue, which can greatly impact performance.

**Related pages:**

* To configure connections to external systems with data sources: [Learn how to configure data sources](/help/using/datasource/about-data-sources.md)
* To configure connections to external systems with actions: [Learn how to configure actions](/help/using/action/action.md)
* To check your Journey Optimizer cacheDuration setting against the external API's token expiration period: [cacheDuration setting](/help/using/datasource/external-data-sources.md)
* For more information on how to work with the Capping API: [Capping API](/help/using/configuration/capping.md)
* For more information on how to work with the Throttling API: [Throttling API](/help/using/configuration/throttling.md)
* For more information on responses: [Use API call responses in custom actions](/help/using/action/action-response.md)
* To configure the timeout duration in the properties of a journey: [Define your journey's properties, Timeout in journey activities](/help/using/building-journeys/journey-properties.md)
* For more details on how to request capping increases: [Configure a custom action](/help/using/action/about-custom-action-configuration.md)

**Personas:**

* **developer:** Can use the Capping API, which rejects the call, or the Throttling API, which queues it for up to 6 hours, when the limit set in the API is reached. Can configure capping rules at sandbox level for a specific endpoint, on both data sources and custom actions. Can configure throttling rules on production sandboxes only, for a specific endpoint, on custom actions only. The page states that the maxCallsCount value has to be greater than 1. Where: "Capping & throttling APIs".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** For custom actions, evaluate the capacity of your external API.

+++

<!-- ai-section-version: 1 | source-hash: 54f4471c -->
