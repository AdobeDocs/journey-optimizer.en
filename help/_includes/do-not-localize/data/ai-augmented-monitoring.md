---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to monitor inbound data health in Adobe Journey Optimizer with the Journey Optimizer-specific graphs available in Data Management > Monitoring > Edge.

**Intents:**

* Display the Journey Optimizer graphs in Data Management > Monitoring > Edge by selecting AJO throughput from the drop-down menu.
* Monitor the overall volume of inbound requests handled by the Journey Optimizer gateway with the AJO Gateway Throughput graph.
* Review inbound data volume and identify changes in traffic levels with the AJO Inbound Throughput graph.
* Compare inbound traffic across locations and identify a location with an unusual increase or decrease in volume with the AJO Inbound Throughput Breakdown graph.
* Understand typical request latency and identify higher-latency requests with the AJO Inbound Latency graph.
* Compare proposition event activity across inbound channels, and identify which proposition-event outcomes contribute to overall activity, with the AJO Inbound Proposition Events Throughput by Channel and by Event Type graphs.

**Glossary:**

* **Monitoring workspace:** The workspace in Data Management that includes the Dashboard, Batch end-to-end, Streaming end-to-end and Edge tabs.
* **Edge tab:** The Monitoring tab used to monitor data sent to the Edge Network. It contains the Journey Optimizer-specific graphs documented on this page. *(product-specific)*
* **AJO Gateway Throughput:** A graph that shows the total number of records processed by the Journey Optimizer gateway per second over time. *(product-specific)*
* **AJO Inbound Throughput:** A graph that shows the overall number of inbound records received per second over time. Its metric measures the rate at which inbound records reach the Edge service. *(product-specific)*
* **AJO Inbound Throughput Breakdown:** A graph that shows inbound records received per second over time, broken down by location. Its metric measures the inbound record rate for each location. *(product-specific)*
* **AJO Inbound Latency:** A graph that shows the time required to process inbound requests, measured in milliseconds. Its metric is presented as a distribution of latency values, including percentiles such as P50 and P90. *(product-specific)*
* **AJO Inbound Proposition Events Throughput:** A graph that shows the throughput of proposition events over time. Its metric measures tracking signals generated when a user interacts with, views, or triggers a personalized offer. *(product-specific)*
* **AJO Inbound Proposition Events Throughput by Channel:** A graph that shows proposition event throughput by inbound channel. The available channels include CBE, in-app, and content cards. *(product-specific)*
* **AJO Inbound Proposition Events Throughput by Event Type:** A graph that shows proposition event throughput by event type, grouped by outcome. The available event types include dismissed, suppressed, displayed, triggered, interacted, and sent. *(product-specific)*

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer

**FAQ:**

* **Where are the Journey Optimizer monitoring graphs?** In Data Management > Monitoring > Edge. From the drop-down menu, select AJO throughput.
* **Which graph shows the volume of inbound requests handled by the Journey Optimizer gateway?** The AJO Gateway Throughput graph, which shows the total number of records processed by the gateway per second over time.
* **How can I compare inbound traffic across locations?** Use the AJO Inbound Throughput Breakdown graph, which shows inbound records received per second over time, broken down by location.
* **How is inbound latency measured?** The AJO Inbound Latency graph shows the time required to process inbound requests in milliseconds, as a distribution of latency values that includes percentiles such as P50 and P90.
* **Which channels does the AJO Inbound Proposition Events Throughput by Channel graph show?** The available channels include CBE, in-app, and content cards.
* **Which event types does the AJO Inbound Proposition Events Throughput by Event Type graph show?** The available event types include dismissed, suppressed, displayed, triggered, interacted, and sent.

**Personas:**

* **developer:** Can understand typical request latency and identify higher-latency requests with the AJO Inbound Latency graph. Where: "AJO Inbound Latency".
* **admin:** Can monitor the overall volume of inbound requests handled by the gateway with the AJO Gateway Throughput graph. Can compare inbound traffic across locations with the AJO Inbound Throughput Breakdown graph. Where: "AJO Gateway Throughput".
* **marketer:** Can compare activity across inbound channels with the AJO Inbound Proposition Events Throughput by Channel graph. Can identify which proposition-event outcomes contribute to overall activity with the AJO Inbound Proposition Events Throughput by Event Type graph. Where: "AJO Inbound Proposition Events Throughput by Channel".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** In Data Management > Monitoring > Edge, select AJO throughput from the drop-down menu.

+++

<!-- ai-section-version: 1 | source-hash: dfa90f1b -->
