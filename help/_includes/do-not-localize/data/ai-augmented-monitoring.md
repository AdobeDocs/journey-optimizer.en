---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to monitor inbound data health in Journey Optimizer with the AJO throughput graphs available in Data Management > Monitoring > Edge.

**Intents:**

* Open the Journey Optimizer graphs in the Edge tab by selecting AJO throughput from the drop-down menu.
* Monitor the overall volume of inbound requests handled by the Journey Optimizer gateway.
* Review inbound data volume, identify changes in traffic levels, and compare inbound traffic across locations.
* Understand typical inbound request latency and identify higher-latency requests.
* Compare proposition event activity across inbound channels and identify which proposition-event outcomes contribute to overall activity.

**Glossary:**

* **Monitoring workspace:** The workspace in Data Management that includes the Dashboard, Batch end-to-end, Streaming end-to-end, and Edge tabs.
* **Edge tab:** The Monitoring tab used to monitor data sent to the Edge Network. This page documents the Journey Optimizer-specific graphs available in this tab.
* **AJO throughput** *(product-specific)*: The drop-down menu option in the Edge tab that displays the Journey Optimizer graphs.
* **AJO Gateway Throughput** *(product-specific)*: Graph of the total number of records processed by the Journey Optimizer gateway per second over time.
* **AJO Inbound Throughput** *(product-specific)*: Graph of the overall number of inbound records received per second over time; it measures the rate at which inbound records reach the Edge service.
* **AJO Inbound Throughput Breakdown** *(product-specific)*: Graph of inbound records received per second over time, broken down by location.
* **AJO Inbound Latency** *(product-specific)*: Graph of the time required to process inbound requests, measured in milliseconds, presented as a distribution of latency values that includes percentiles such as P50 and P90.
* **Proposition events:** Tracking signals generated when a user interacts with, views, or triggers a personalized offer.
* **AJO Inbound Proposition Events Throughput** *(product-specific)*: Graph of the throughput of proposition events over time.
* **AJO Inbound Proposition Events Throughput by Channel** *(product-specific)*: Graph of proposition event throughput by inbound channel.
* **AJO Inbound Proposition Events Throughput by Event Type** *(product-specific)*: Graph of proposition event throughput by event type, grouped by outcome.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer.
* Do not confuse:
  * AJO Gateway Throughput (records processed by the Journey Optimizer gateway) ≠ AJO Inbound Throughput (inbound records received, measured as the rate at which they reach the Edge service).
  * AJO Inbound Throughput (overall inbound record rate) ≠ AJO Inbound Throughput Breakdown (inbound record rate for each location).
  * AJO Inbound Proposition Events Throughput by Channel (grouped by inbound channel) ≠ AJO Inbound Proposition Events Throughput by Event Type (grouped by outcome).

**FAQ:**

* **Where are the Journey Optimizer monitoring graphs?** In Data Management > Monitoring > Edge, after you select AJO throughput from the drop-down menu.
* **Which graph shows the overall volume of inbound requests handled by the gateway?** The AJO Gateway Throughput graph, which shows the total number of records processed by the Journey Optimizer gateway per second over time.
* **How can I identify a location with an unusual increase or decrease in inbound volume?** Use the AJO Inbound Throughput Breakdown graph to compare inbound traffic across locations.
* **In which unit is inbound latency measured?** In milliseconds. The AJO Inbound Latency graph presents a distribution of latency values, including percentiles such as P50 and P90.
* **What are proposition events?** Tracking signals generated when a user interacts with, views, or triggers a personalized offer.
* **Which channels and event types are available in the proposition event breakdown graphs?** In the AJO Inbound Proposition Events Throughput by Channel graph, the available channels include CBE, in-app, and content cards. In the AJO Inbound Proposition Events Throughput by Event Type graph, the available event types include dismissed, suppressed, displayed, triggered, interacted, and sent.

**Personas:**

* **developer:** Can review the AJO Inbound Latency graph, which shows the time required to process inbound requests, measured in milliseconds. It presents a distribution of latency values, including percentiles such as P50 and P90. Where: "AJO Inbound Latency".
* **admin:** Can monitor the overall volume of inbound requests handled by the gateway with the AJO Gateway Throughput graph. It shows the total number of records processed by the Journey Optimizer gateway per second over time. Where: "AJO Gateway Throughput".
* **marketer:** Can compare proposition event activity across inbound channels with the AJO Inbound Proposition Events Throughput by Channel graph. The available channels include CBE, in-app, and content cards. Where: "AJO Inbound Proposition Events Throughput by Channel".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** In Data Management > Monitoring > Edge, select AJO throughput from the drop-down menu.
* **Success check:** The Edge tab displays the Journey Optimizer graphs, such as AJO Gateway Throughput and AJO Inbound Throughput.

+++

<!-- ai-section-version: 1 | source-hash: e553da1e -->
