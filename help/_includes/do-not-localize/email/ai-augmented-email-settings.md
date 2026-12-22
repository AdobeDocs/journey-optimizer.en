---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to define the email settings of an email channel configuration: email type, subdomain, IP pool, list unsubscribe, header parameters, BCC, sending to suppressed email addresses, seed list, retries, URL tracking and execution address.

**Intents:**

* Select the email type of the configuration in the Email Type section: Marketing or Transactional.
* Select the subdomain to use to send the emails and the IP pool to associate with the configuration.
* Enter the From, Reply to and Error values in the Header parameters section, and optionally set a different Sender name and email when the transmitting party should differ from the From author.
* Enable the BCC email optional feature to send an identical copy of emails sent by Journey Optimizer to a BCC inbox for compliance or archival purposes.
* Select a seed list in the Seed list section, adjust the retry time period in the Email retry parameters, and use URL tracking parameters to measure the effectiveness of your marketing efforts across channels.
* Change the default execution field at the email channel configuration level by editing the Delivery address field and selecting an item from the list of available email-type XDM fields.

**Glossary:**

* **Marketing (email type):** The email type for promotional email, such as weekly promotions for a retail store. These messages require user consent.
* **Transactional (email type):** The email type for non-commercial email, such as order confirmation, password reset notifications, or delivery information. These emails can be sent to profiles who unsubscribed from marketing communications, and these messages can only be sent in specific contexts.
* **Enable List-Unsubscribe:** The option that displays upon selecting a subdomain from the list. It is enabled by default and enables you to include a one-click unsubscribe URL into the email header.
* **BCC email:** An optional feature at the channel configuration level that sends an identical copy (or blind carbon copy) of emails sent by Journey Optimizer to a BCC inbox where they will be stored for compliance or archival purposes.
* **Suppression list:** The list into which all the email addresses that are marked as hard bounces, soft bounces, and spam complaints are automatically collected in Journey Optimizer. These addresses are excluded from sending in a journey or a campaign. *(product-specific)*
* **Send to suppressed email addresses:** The section where you can select the option to include email addresses suppressed due to spam complaint in your transactional message audience. This option is disabled by default. *(product-specific)*
* **Seed list:** A list that enables you to automatically include specific email seed addresses in your deliveries. When the configuration is used in a campaign or journey, the email addresses on the selected seed list are included at the delivery execution time and receive a copy of the delivery for assurance purposes. *(product-specific)*
* **Execution fields:** The sandbox-level setting whose specified address Journey Optimizer uses to determine which email address to use from the profile service in priority, when several email addresses may be available in the database for a targeted profile. *(product-specific)*
* **Delivery address:** The field of the email channel configuration that you edit to change the default execution field, by selecting an item from the list of available email-type XDM fields. *(product-specific)*

**Guardrails:**

* When creating a message, you must choose a valid channel configuration matching the category you selected for your email.
* You cannot proceed with configuration creation while the selected IP pool is under edition (Processing status) and has never been associated with the selected subdomain. In this case, save the configuration as draft and retry once the IP pool has the Success status.
* For non-production environments, Adobe does not create out-of-the-box test subdomains nor grant access to a shared sending IP pool. You need to delegate your own subdomains and use the IPs from the pool assigned to your organization.
* When defining the Bcc email address, make sure to use a subdomain that has a valid MX record configuration, otherwise the email configuration processing will fail.
* The Send to suppressed email addresses option is only available if you selected the Transactional email type.
* Only one seed list can be selected at a time.
* The retry time period is set to 84 hours by default (default). You must enter an integer value (in hours or minutes) within this range: for marketing emails, the minimum retry period is 6 hours (hard limit); for transactional emails, the minimum retry period is 10 minutes (hard limit); for both email types, the maximum retry period is 84 hours, or 5040 minutes (hard limit).

**Prerequisites and permissions:**

* Before creating an email channel configuration, you must first have created at least one IP pool.
* The option that creates a dedicated configuration for sending large volumes of transactional emails through API-triggered campaigns can be enabled if you purchased the High throughput transactional messaging add-on.

**Applicability:**

* Email configuration changes, batch journeys: do not apply to a batch execution that had already started before the email surface configuration is made. The change is picked up at the next recurrence or new execution.
* Seed lists: currently apply to the email channel only.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: blind carbon copy — Acronym: BCC — variants: BCC email, Bcc email
* Canonical name: Experience Data Model — Acronym: XDM
* Canonical name: email channel configuration — variants: email configuration, email surface configuration

**FAQ:**

* **When is a change to the email configuration picked up for transactional messages?** For transactional messages, the change is picked up immediately for the next communication (up to five-minute delay).
* **Do I need to update the journeys or campaigns that use an updated email configuration?** No. The updated email configuration settings are automatically picked up in the journeys or campaigns where the configuration is used.
* **When should I set up the subdomains I will use for sending emails?** Before creating an email configuration, to preserve your reputation and improve your deliverability.
* **Where can I see PTR information for an IP pool?** After an IP pool has been selected, PTR information is visible when hovering over the IP addresses displayed below the IP pool drop-down list. If a PTR record is not configured, reach out to your Adobe representative.
* **Can I send transactional messages to profiles whose email addresses are on the suppression list?** Yes, for addresses on the suppression list due to spam complaint by the user, if you select the corresponding option in the Send to suppressed email addresses section. Always make sure to manage opt-out preferences in accordance with deliverability best practices.
* **Can I include all the addresses on the suppression list in a specific delivery?** If you have a compliance requirement, a separate option at the email action level allows you to include all the addresses on your suppression list in a specific delivery, whatever the email type. This is not a recommended email practice, as it can damage your deliverability, and this capability is available in Limited Availability.

**Troubleshooting:**

* **An error upon submitting the email configuration (after entering a Bcc email address):** The MX record is not configured for the subdomain of the address you entered. Contact your administrator for configuring the corresponding MX record or use another address with a valid MX record configuration.

**Related pages:**

* To create channel configurations: [Learn how to create configurations](/help/using/configuration/channel-surfaces.md)
* To set up the subdomains used for sending emails: [Subdomain delegation in Journey Optimizer](/help/using/configuration/about-subdomain-delegation.md)
* To create the IP pool associated with the configuration: [Create IP pools](/help/using/configuration/ip-pools.md)
* For non-production environments, to delegate subdomains: [delegate your own subdomains](/help/using/configuration/delegate-subdomain.md)
* For the High throughput transactional messaging add-on: [Activate High throughput mode for API-triggered campaigns](/help/using/campaigns/api-triggered-high-throughput.md)
* To define dynamic subdomains: [Personalize email configuration settings](/help/using/email/surface-personalization.md)
* About PTR records: [Learn more about PTR records](/help/using/configuration/ptr-records.md)
* To include a one-click unsubscribe URL: [Configure List unsubscribe](/help/using/email/list-unsubscribe.md)
* To set the header parameters and the Sender header: [Configure email header parameters](/help/using/email/header-parameters.md)
* To enable the BCC email feature: [Archive emails using BCC in Journey Optimizer](/help/using/configuration/archiving-support.md)
* About the suppression list: [suppression list](/help/using/configuration/manage-suppression-list.md)
* To include suppressed addresses at the email action level: [Suppression list](/help/using/reports/suppression-list.md)
* To create and use a seed list: [Seed lists](/help/using/configuration/seed-lists.md)
* About the retry time period: [retry time period](/help/using/configuration/retries.md)
* To set URL tracking parameters: [Configure URL tracking](/help/using/email/url-tracking.md)
* To change the execution address: [Change the execution addresses](/help/using/configuration/primary-email-addresses.md)
* To inspect the settings of your email configurations with the Channel Operation skill: [Coworker for channels](/help/using/channels/channels-coworker-skills.md)

**Personas:**

* **admin:** Can select Marketing or Transactional in the Email Type section of the channel configuration. Can select the subdomain to use to send the emails. Can select the IP pool to associate with the configuration. Can enter the From, Reply to and Error values in the Header parameters section. Can enable the BCC email optional feature at the channel configuration level. Can adjust the retry time period, set to 84 hours by default, in the Email retry parameters. Can edit the Delivery address field to change the default execution field at the email channel configuration level. The page states that the minimum retry period is 6 hours for marketing emails and 10 minutes for transactional emails. Where: "Configure email settings".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** In the Email Type section, select the type of message for the configuration, Marketing or Transactional.

+++

<!-- ai-section-version: 1 | source-hash: 17ab61f1 -->
