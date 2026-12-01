---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page lists the configuration steps you need to go through to be able to send messages with Journey Optimizer: channel-specific configurations, channel configurations, and other steps that depend on the channels you are using, your environments and your needs.

**Intents:**

* As an Adobe Journey Optimizer system administrator, define the channel-specific configurations for Email, Mobile message, Push notification, Direct mail, In-app, Web, Code-based experience and Content cards, and for the additional channels iOS Live activities, WhatsApp and LINE.
* Once the channel-specific configurations are defined, configure all the technical parameters required to deliver messages by creating channel configurations.
* Configure and delegate subdomains for your channels, such as emails, mobile message, landing pages, and web experiences.
* Set up IP warmup plans for optimal deliverability, and define an allowed list for email sending.
* Manage the number of days during which retries are performed before sending email addresses to the suppression list, and determine which email address and/or phone number to use in priority for your recipients when several addresses or numbers are available in Adobe Experience Platform.
* Enable the BCC email option or Message Export to keep a copy of messages sent to individuals and meet compliance requirements such as GDPR and HIPAA, use seed lists to monitor email deliveries and ensure campaign assurance, and configure business rules to avoid over-soliciting your recipients.

**Glossary:**

* **Channel configurations** *(product-specific)*: What you create to configure all the technical parameters required to deliver messages.
* **Guided channel setup** *(product-specific)*: For mobile channels, a setup that facilitates the expeditious configuration of marketing channels, ensuring all required resources are readily available within Experience Platform, Journey Optimizer, and Data Collection, so that your marketing team can start with campaign and journey creation.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Experience Platform, Platform
* Canonical name: Mobile message — variants: SMS

**FAQ:**

* **What is provisioned when accessing Journey Optimizer for the first time?** You are provisioned a production sandbox and allocated a certain number of IPs depending on your contract.
* **What do I need to do to be able to send messages?** Go through the configuration steps listed on the page: define your channel-specific configurations as an Adobe Journey Optimizer system administrator, then create channel configurations, and perform the other steps that depend on the channels you are using, your environments and your needs.
* **Which steps depend on the channels I use, my environments and my needs?** Subdomain configuration and delegation, IP warmup plans, an allowed list for email sending, the retry days before sending email addresses to the suppression list, the BCC email option or Message Export, seed lists, business rules, and the email address and/or phone number to use in priority.
* **Is there a faster way to configure mobile channels?** For mobile channels, the Guided channel setup facilitates the expeditious configuration of marketing channels.
* **How can I keep a copy of messages sent to individuals?** Enable the BCC email option or Message Export, to keep a copy of messages sent to individuals and meet compliance requirements such as GDPR and HIPAA.

**Related pages:**

* For the role that defines the channel-specific configurations: [Adobe Journey Optimizer system administrator](/help/using/start/path/administrator.md)
* To set up the Email channel-specific configuration: [Email](/help/using/email/get-started-email-config.md)
* To set up the Mobile message channel-specific configuration: [Mobile message](/help/using/mobile/mobile-configuration.md)
* To set up the Push notification channel-specific configuration: [Push notification](/help/using/push/push-configuration.md)
* To set up the Direct mail channel-specific configuration: [Direct mail](/help/using/direct-mail/direct-mail-configuration.md)
* To set up the In-app channel-specific configuration: [In-app](/help/using/in-app/inapp-configuration.md)
* To set up the Web channel-specific configuration: [Web](/help/using/web/web-configuration.md)
* To set up the Code-based experience channel-specific configuration: [Code-based experience](/help/using/code-based/code-based-configuration.md)
* To set up the Content cards channel-specific configuration: [Content cards](/help/using/content-card/content-card-configuration-prereq.md)
* For the iOS Live activities channel: [iOS Live activities](/help/using/mobile-live/mobile-live-configuration.md)
* For the WhatsApp channel: [WhatsApp](/help/using/whatsapp/whatsapp-configuration.md)
* For the LINE channel: [LINE](/help/using/line/line-configuration.md)
* To configure mobile channels with the guided setup: [Guided channel setup](/help/using/configuration/set-mobile-config.md)
* To learn about channel configurations: [Learn more about channel configurations](/help/using/configuration/channel-surfaces.md)
* For subdomain configuration and delegation for emails: [emails](/help/using/configuration/about-subdomain-delegation.md)
* For subdomain configuration and delegation for mobile message: [mobile message](/help/using/mobile/mobile-subdomains.md)
* For subdomain configuration and delegation for landing pages: [landing pages](/help/using/landing-pages/lp-subdomains.md)
* For subdomain configuration and delegation for web experiences: [web experiences](/help/using/web/web-delegated-subdomains.md)
* To set up IP warmup plans: [Get started with IP warmup plans](/help/using/configuration/ip-warmup-gs.md)
* To define an allowed list for email sending: [Set up an allowed list](/help/using/configuration/allow-list.md)
* To manage the retry days before sending email addresses to the suppression list: [Manage the suppression list](/help/using/configuration/manage-suppression-list.md)
* For message archiving: [Get started with message archiving](/help/using/configuration/archiving-overview.md)
* To archive emails using BCC: [archive emails using BCC](/help/using/configuration/archiving-support.md)
* To use seed lists: [Use seed lists](/help/using/configuration/seed-lists.md)
* To configure business rules: [Work with rule sets](/help/using/conflict-prioritization/rule-sets.md)
* To determine which email address or phone number to use in priority: [Manage the default execution fields](/help/using/configuration/primary-email-addresses.md)
* To set up the technical building blocks required for journey orchestration: [Configure journeys: Data Sources, Events, and Actions](/help/using/configuration/about-data-sources-events-actions.md)
* To understand how to delegate subdomains to Adobe for email deliverability and branding: [Subdomain delegation](/help/using/configuration/delegate-subdomain.md)

**Personas:**

* **admin:** Can define, as an Adobe Journey Optimizer system administrator, the channel-specific configurations for Email, Mobile message, Push notification, Direct mail, In-app, Web, Code-based experience and Content cards. Can configure and delegate subdomains, set up IP warmup plans, define an allowed list for email sending and configure business rules. Can manage the number of days during which retries are performed before sending email addresses to the suppression list. The page states that on first access, you are provisioned a production sandbox and allocated a certain number of IPs depending on your contract. Where: "Get started with channels configuration".
* **developer:** Can configure all the technical parameters required to deliver messages by creating channel configurations. Can determine which email address and/or phone number to use in priority for your recipients when several are available in Adobe Experience Platform. Can use the Guided channel setup for mobile channels, which ensures all required resources are readily available within Experience Platform, Journey Optimizer, and Data Collection. Where: "Glossary".

**Onboarding:**

* **Level:** Intermediate, Experienced
* **First minimal step:** Define your channel-specific configurations as an Adobe Journey Optimizer system administrator.

+++

<!-- ai-section-version: 1 | source-hash: 8ff29fec -->
