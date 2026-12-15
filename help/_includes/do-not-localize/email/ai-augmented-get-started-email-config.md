---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page lists the configuration steps you need to go through to be able to send emails through journeys and campaigns in Journey Optimizer, from subdomain delegation and IP pools to channel configurations, execution fields and retries.

**Intents:**

* Delegate to Adobe the subdomains you are going to use to send your emails with Journey Optimizer.
* Create IP pools.
* Create channel configurations with the Email channel selected, and configure in each email channel configuration the technical parameters required to deliver emails.
* Complete an email channel configuration with advanced parameters such as enabling BCC, defining URL tracking for analytics, or adding one-click unsubscribe links.
* Determine which execution fields to use in priority for your recipients when several addresses are available in Adobe Experience Platform.
* Manage the number of days during which retries are performed before sending email addresses to the suppression list.

**Glossary:**

* **Subdomain delegation** *(product-specific)*: delegating to Adobe the subdomains you are going to use to send your emails with Journey Optimizer, to ensure optimal deliverability and protect your reputation. These subdomains determine elements such as the web pages to be tracked and the mirror page URLs.
* **IP pool** *(product-specific)*: a group of IP addresses provisioned with your instance.
* **Email channel configuration** *(product-specific)*: a channel configuration with the Email channel selected. It is where you select the subdomain to use to send the emails and the IP pools to associate with the configuration.
* **From email prefix and Error email prefix**: they use the currently selected delegated subdomain.
* **Sender name and Sender email**: optionally, they can identify a different transmitting party (full Sender address, not tied to the suffix of the currently selected delegated subdomain).
* **List-unsubscribe** *(product-specific)*: adds an unsubscribe link to the email header so recipients can opt out in one click. It complements the opt-out link in the message content.
* **Execution fields** *(product-specific)*: you determine which execution fields to use in priority for your recipients when several addresses are available in Adobe Experience Platform.
* **Retries**: you manage the number of days during which retries are performed before email addresses are sent to the suppression list.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform

**FAQ:**

* **What do you need to do to be able to send emails through journeys and campaigns in Journey Optimizer?** You need to go through a number of configuration steps: delegating subdomains, creating IP pools, creating email channel configurations and setting their parameters, determining execution fields and managing retries.
* **Where do you select the subdomain and the IP pools used to send emails?** In each email channel configuration, where you configure the technical parameters required to deliver emails.
* **Can the Sender email differ from the delegated subdomain?** Yes. The From email prefix and Error email prefix use the currently selected delegated subdomain, while Sender name and Sender email can optionally identify a different transmitting party, with a full Sender address not tied to that subdomain suffix.
* **Does List-unsubscribe replace the opt-out link in the message content?** No. List-unsubscribe complements the opt-out link in the message content.
* **What do the delegated subdomains determine?** Elements such as the web pages to be tracked and the mirror page URLs.

**Related pages:**

* To delegate the subdomains used to send emails: [Subdomain delegation in Journey Optimizer](/help/using/configuration/about-subdomain-delegation.md)
* To create IP pools: [Create IP pools](/help/using/configuration/ip-pools.md)
* To create channel configurations: [Set up channel configurations](/help/using/configuration/channel-surfaces.md)
* To configure the technical and advanced parameters of an email channel configuration: [Configure settings](/help/using/email/email-settings.md)
* To set up sender and reply email addresses: [Set up header parameters](/help/using/email/header-parameters.md)
* To include one-click unsubscribe URLs in email headers: [Set up List Unsubscribe](/help/using/email/list-unsubscribe.md)
* For the opt-out link in the message content: [Manage email opt-out](/help/using/email/email-opt-out.md)
* To determine the execution fields to use in priority: [Change the execution addresses](/help/using/configuration/primary-email-addresses.md)
* To manage the number of days of retries before the suppression list: [Manage the suppression list](/help/using/configuration/manage-suppression-list.md)
* To measure the effectiveness of email campaigns with URL tracking parameters: [Set up URL tracking](/help/using/email/url-tracking.md)
* To set up dynamic subdomains and personalized headers: [Configure personalized email](/help/using/email/surface-personalization.md)

**Personas:**

* **admin:** Can delegate to Adobe the subdomains used to send emails with Journey Optimizer, and create IP pools to group together IP addresses provisioned with the instance. Can create channel configurations with the Email channel selected, and select in each one the subdomain to use and the IP pools to associate. Can complete an email channel configuration with advanced parameters such as enabling BCC, defining URL tracking or adding one-click unsubscribe links. Can determine which execution fields to use in priority when several addresses are available in Adobe Experience Platform. Can manage the number of days during which retries are performed before sending email addresses to the suppression list. Where: "Intents".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Delegate to Adobe the subdomains you are going to use to send your emails with Journey Optimizer.

+++

<!-- ai-section-version: 1 | source-hash: 8b443aeb -->
