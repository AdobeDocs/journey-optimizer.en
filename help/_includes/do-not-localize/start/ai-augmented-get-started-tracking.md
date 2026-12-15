---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains what Journey Optimizer tracks automatically, what you must set up for each channel, and where to find tracking, deliverability, and system health data.

**Intents:**

* Find where tracking data lives: Live reports, all-time reports (Customer Journey Analytics), and Query Service and datasets.
* Check what each channel needs before you build so that its interactions are tracked: Email, Web, Push, In-app, Mobile messages, Code-based experiences, Content cards, and Landing pages.
* Measure overall journey and campaign performance with success metrics, journey step events, custom action monitoring, and the global campaign and journey reports.
* Track optimization (experiments, targeting rules, journey path optimization with the Optimize activity) and decisioning.
* Control how tracked data is used with governance labels and policies.
* Monitor deliverability and system health with the suppression list, delivery errors, alerts, and audit logs.

**Glossary:**

* **Triggered (in-app message)** *(product-specific)*: An in-app message is triggered when its conditions are met.
* **Displayed (in-app message)** *(product-specific)*: An in-app message is displayed only when the user actually sees it.
* **Journey step events** *(product-specific)*: Events that Journey Optimizer automatically streams to Adobe Experience Platform for every step a profile takes in a journey. They show entry and exit points, path selection, and drop-off.
* **Decision event** *(product-specific)*: An event that Journey Optimizer automatically captures whenever a decision item is selected for a profile.
* **Mirror page** *(product-specific)*: A web version of the email. Enabling the mirror page option lets you track who views it.
* **Audit logs**: Logs that automatically record user actions on resources, which helps you troubleshoot issues and demonstrate compliance.

**Guardrails:**

* Push action buttons: on Android, you can add up to three buttons. On iOS, buttons are defined by a notification category that is preconfigured in your app.
* Mobile messages: native keyword handling is supported with Sinch and Infobip only.
* Mobile messages: two-way messaging requires at least one prior one-way message to the number, and alphanumeric sender IDs cannot receive replies.
* The journey step event schemas and datasets are read-only.
* Mail privacy features, such as Apple Mail Privacy Protection, can prevent tracking pixels from recording opens.
* Gmail, Apple iCloud, and corporate Microsoft 365 do not return per-recipient spam complaints, so complaints from those providers do not appear on the suppression list.
* Journey Optimizer checks data governance policies when you build journeys and campaigns, and blocks publication if data is used in violation of a policy.
* Send-Time Optimization is not a tracking feature. It is available for the Email and Push channels and the Wait activity in journeys (not campaigns), and must be enabled by Adobe.

**Prerequisites and permissions:**

* Push tracking requires the Adobe Experience Platform Mobile SDK in your app.
* In-app tracking requires app integration with the SDK.
* Content cards require the Adobe Experience Platform Web or Mobile SDK in your app or website.
* Mobile message link tracking: configure an SMS subdomain first, and add URLs to your mobile content with the URL helper function.
* Code-based experience tracking works only after your implementation sends interaction events to Adobe Experience Platform: a datastream configured for Adobe Experience Platform, event collection implemented with the Web SDK or Mobile SDK, and display and interaction events sent when content is shown or clicked.
* Decisioning in code-based experiences: you implement proposition display events and proposition click events, sent to Adobe Experience Platform with the Web SDK or Mobile SDK.
* Web tracking requires explicit configuration: when you author a web page, select the buttons, images, links, or other interactive elements you want to track.
* Audit logs: you need the View User Activity Log permission to view and export them.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP
* Canonical name: Customer Journey Analytics — Acronym: CJA
* Canonical name: Send-Time Optimization — Acronym: STO
* Canonical name: Clickthrough rate — Acronym: CTR — variants: click-through rate
* Canonical name: Mobile message — variants: SMS

**FAQ:**

* **Which channels are tracked by default?** In the channel table, Email and Landing pages are marked On by default. Journey Optimizer tracks email opens, clicks, and unsubscribes by default, and landing pages track visits, conversions, bounce rate, and trends with no setup.
* **Where can I see near-real-time delivery and engagement?** In Live reports, which cover the last 24 hours.
* **Can mail privacy features affect email open tracking?** Yes. Mail privacy features, such as Apple Mail Privacy Protection, can prevent tracking pixels from recording opens. Use clicks as your primary engagement signal.
* **What is the difference between a triggered and a displayed in-app message?** A message is triggered when its conditions are met, and displayed only when the user actually sees it.
* **Do I need extra code to track clicks on a web page?** No. When you author the web page, select the elements to track. Journey Optimizer then captures click events and associates them with profiles, without extra code.
* **Why do spam complaints from Gmail not appear on the suppression list?** Gmail, Apple iCloud, and corporate Microsoft 365 do not return per-recipient spam complaints, so complaints from those providers do not appear on the suppression list.

**Best practices:**

* Email: use clicks as your primary engagement signal, because mail privacy features, such as Apple Mail Privacy Protection, can prevent tracking pixels from recording opens.
* Push: make sure the push opening and interaction tracking options are enabled in your journey or in your campaign.
* Deliverability: follow deliverability best practices, including reducing complaint rates, IP warmup, and DMARC.

**Related pages:**

* For near-real-time delivery and engagement for the last 24 hours: [Live report](/help/using/reports/live-report.md)
* For all-time campaign and journey performance, by channel: [Reporting overview](/help/using/reports/gs-reports.md)
* For custom analysis of journey step events: [Journey step events](/help/using/reports/journey-step-events-overview.md)
* For delivery errors with Query Service and datasets: [Message feedback event dataset](/help/using/data/datasets-query-examples.md)
* To track custom KPIs aligned with your business objectives: [Configure success metrics](/help/using/building-journeys/success-metrics.md)
* To make sure your messages reach customer inboxes: [Monitor deliverability](/help/using/reports/deliverability.md)
* To choose whether to track opens, clicks, or both at the message level: [Track your messages](/help/using/email/message-tracking.md)
* To add tracking parameters to all email links: [Configure URL tracking](/help/using/email/url-tracking.md)
* For web tracking: [Monitor your web experiences](/help/using/web/monitor-web-experiences.md)
* To integrate the Mobile SDK for push tracking: [Learn how to integrate your mobile app](/help/using/push/push-configuration.md)
* To configure in-app messages: [Learn how to configure in-app messages](/help/using/in-app/create-in-app.md)
* To configure an SMS subdomain for link tracking: [Configure subdomains for Mobile message](/help/using/mobile/mobile-subdomains.md)
* For code-based experience tracking: [Learn more about reporting prerequisites](/help/using/code-based/code-based-prerequisites.md)
* To compare performance across channels: [campaign report (reports/campaign-global-report-cja.md) and journey report](/help/using/reports/journey-global-report-cja.md)
* To review decisioning KPIs, compare decision items, and monitor AI model performance: [decisioning reports](/help/using/experience-decisioning/cja-reporting.md)
* To control how tracking data is used: [Data Governance](/help/using/action/action-privacy.md)
* To review the suppression list: [Suppression list](/help/using/reports/suppression-list.md)
* To subscribe to notifications for journey errors and custom action failures: [Access and subscribe to system alerts](/help/using/reports/alerts.md)
* To review audit logs: [Audit actions on Journey Optimizer resources](/help/using/privacy/audit-logs.md)
* To monitor custom actions: [Monitor your custom actions](/help/using/action/reporting.md)

**Personas:**

* **marketer:** Can use the channel table to see what each channel needs before building. Can track opens, clicks, or both at the message level for email. Can select the buttons, images, links, or other interactive elements to track when authoring a web page. Can add up to three push action buttons on Android, each tracked independently. The page states that mail privacy features, such as Apple Mail Privacy Protection, can prevent tracking pixels from recording opens. Where: "Track customer interactions by channel".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Use the channel table to see what each channel needs before you build.
* **Previous:** Push tracking requires the Adobe Experience Platform Mobile SDK in your app: [Learn how to integrate your mobile app](/help/using/push/push-configuration.md); Code-based experience tracking works only after you configure your implementation to send interaction events to Adobe Experience Platform: [Learn more about reporting prerequisites](/help/using/code-based/code-based-prerequisites.md)

+++

<!-- ai-section-version: 1 | source-hash: a17eac26 -->
