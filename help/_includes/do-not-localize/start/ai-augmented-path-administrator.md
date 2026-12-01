---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** As a System Administrator, you set up users, permissions, sandboxes, and channel configurations so that Data Engineers, Developers, and Marketers can start working with Adobe Journey Optimizer securely and efficiently.

**Intents:**

* Set up access management in Journey Optimizer: create sandboxes, understand roles, set permissions for roles, and optionally use object-level access control.
* Configure channel settings from the Channels menu of the ADMINISTRATION menu, including channel configurations, push notification settings, web push notifications, the Mobile channel, retries and message export.
* Delegate subdomains, create IP pools, and manage the suppression list and the allowed list to improve email deliverability.
* Set up the Data Sources, Events, and Actions that journey authors need before they can build and publish journeys.
* Consider advanced capabilities such as consent policies, data governance policies, IP warmup plans, and quiet hours.
* Collaborate with Data Engineers, Developers, and Marketers, then verify setup, monitor usage, and maintain permissions.

**Glossary:**

* **Sandbox** *(product-specific)*: a separate, isolated virtual environment used to partition your instances. Sandboxes are created in Journey Optimizer.
* **Role** *(product-specific)*: a set of unitary rights which allows users access to certain functionalities or objects in the interface.
* **Permission** *(product-specific)*: a unitary right that defines the authorizations assigned to a Role. Each permission is gathered under capabilities, for example Journey or Offers, which represent the different functionalities or objects in Journey Optimizer.
* **Object-level access control (OLAC)** *(product-specific)*: applying access labels to objects like journeys, campaigns, and channel configurations to control which users can access specific resources.
* **Channel configuration** *(product-specific)*: the definition of the technical parameters required for email, mobile messages, push, in-app, web, and other channels.
* **IP pool** *(product-specific)*: a group of IP addresses provisioned with your instance, created to improve email deliverability and reputation.
* **Suppression list**: email addresses that you want to exclude from your deliveries, because sending to these contacts could hurt your sending reputation and delivery rates.
* **Allowed list** *(product-specific)*: individual email addresses or domains that will be the only recipients or domains authorized to receive the emails you are sending from a specific sandbox.
* **Data Sources** *(product-specific)*: connect journeys to external systems to retrieve additional data at run time (for example, loyalty tier, reservation status).
* **Events** *(product-specific)*: the triggers that start or advance journeys when a customer action or business signal occurs.
* **Actions** *(product-specific)*: custom connections to third-party systems when using external message delivery platforms.
* **IP warmup plans** *(product-specific)*: a way to gradually increase email sending volumes to build sender reputation with email providers.
* **Quiet hours** *(product-specific)*: rule sets for time-based exclusions when messages should not be sent during specific periods.

**Guardrails:**

* Data, audiences, journeys, and settings do not carry across sandboxes.
* Channel configurations are set up per sandbox, so messages cannot be sent from a sandbox until you configure them there.

**Prerequisites and permissions:**

* These capabilities can be managed by Product administrators that have access to the Permissions product.
* As a System Administrator, if you cannot see the Sandboxes menu in Journey Optimizer, you need to update your permissions (update your role).
* As a System Administrator, if you cannot see the Channels menu in Journey Optimizer, update your permissions in the Permissions product.
* Users who need access to Assets Essentials must be added to the Assets Essentials Consumer Users or/and Assets Essentials Users roles.
* Create consent policies if your organization has purchased Healthcare Shield or Privacy and Security Shield.
* Message export, enabled at the channel configuration level to archive sent email and Mobile content when required, is an add-on offering.

**Terminology:**

* Canonical name: Object-level access control — Acronym: OLAC — variants: object-level access control
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform

**FAQ:**

* **In which order do the roles set up Journey Optimizer?** The Administrator sets up the environment first, followed by the Data Engineer, the Developer, and the Marketer. Data engineers, developers, and marketers depend on this work being complete before they can begin.
* **How many sandboxes should I plan?** Plan at least one development sandbox for building and testing, and one production sandbox for sending to customers.
* **What am I provisioned when accessing Journey Optimizer for the first time?** You are provisioned a production sandbox and allocated a certain number of IPs depending on your contract.
* **What is the first step for a new subdomain to be used in Journey Optimizer?** The first step is to delegate it. You can migrate subdomains from CNAME to custom delegation when needed.
* **Where do I define push notification settings?** In both Adobe Experience Platform and Adobe Experience Platform Data Collection.
* **Who typically configures Data Sources, Events, and Actions?** This configuration is typically performed by a Data Engineer or technical administrator in coordination with journey authors.

**Related pages:**

* For the Permissions product: Learn more about Permissions (administration/permissions.md)
* To learn how to update your role when the Sandboxes menu is not visible: Manage users & roles (administration/permissions.md)
* To create and manage sandboxes: Sandboxes (administration/sandboxes.md)
* For the five core concepts: Read the five core concepts (start/understanding-ajo.md)
* To understand roles: out-of-the-box roles (administration/ootb-product-profiles.md)
* To set permissions for roles: Permission levels (administration/high-low-permissions.md)
* To apply access labels to objects: Object-level access control (OLAC) (administration/object-based-access.md)
* To define push notification settings: Push notification data flow and components (push/push-gs.md)
* To configure web push notifications: Configure web push notification channel (push/push-configuration-web.md)
* To create channel configurations: Set up channel configurations (configuration/channel-surfaces.md)
* To configure the Mobile channel: Get started with Mobile configuration (mobile/mobile-configuration.md)
* To manage the number of days during which retries are performed: Manage the suppression list (configuration/manage-suppression-list.md)
* To enable message export: Export message content (configuration/message-export.md)
* To delegate subdomains: Subdomain delegation in Journey Optimizer (configuration/about-subdomain-delegation.md)
* To migrate subdomains from CNAME to custom delegation: Migrate an email subdomain from CNAME to custom delegation (configuration/custom-subdomain-migration.md)
* To create IP pools: Create IP pools (configuration/ip-pools.md)
* For the suppression list: suppression list (reports/suppression-list.md)
* For retries: retries (configuration/retries.md)
* For the allowed list: enable the allowed list (configuration/allow-list.md)
* For deliverability management: Get started with deliverability (reports/deliverability.md)
* For a step-by-step overview and configuration checklist of journey building blocks: Configure journeys: Data Sources, Events, and Actions (configuration/about-data-sources-events-actions.md)
* To understand the schemas, datasets, and data sources your data engineers need to configure: Get started with data management (data/gs-data.md)
* To create consent policies: Work with consent policies (action/consent.md)
* To apply data usage labels and policies: Data Governance (action/action-privacy.md)
* To gradually increase email sending volumes: Get started with IP warmup plans (configuration/ip-warmup-gs.md)
* To configure quiet hours: Set quiet hours (conflict-prioritization/quiet-hours.md)
* To choose the right approach: Journeys vs Campaigns (start/journeys-vs-campaigns.md)
* To choose the right journey type: Journey types: choose the right one (building-journeys/journey-types-selection.md)
* For the other role guides: Get started for data engineers (start/path/data-engineer.md), Get started for developers (start/path/developer.md), Get started for marketers (start/path/marketer.md)
* For the overview of roles: Roles and responsibilities overview (start/quick-start.md)

**Personas:**

* **admin:** Can create sandboxes, set permissions for roles, and assign team members to different roles. Can apply access labels to journeys, campaigns, and channel configurations with object-level access control. Can configure channel settings from the Channels menu, delegate subdomains, create IP pools, and manage the suppression and allowed lists. The page states that data, audiences, journeys, and settings do not carry across sandboxes. Where: "Set up access and permissions".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Create sandboxes to partition your instances into separate, isolated virtual environments.
* **Next:** After channels are configured, to set up the Data Sources, Events, and Actions that journey authors need: Configure journeys: Data Sources, Events, and Actions (configuration/about-data-sources-events-actions.md); Once the Administrator sets up the environment, the Data Engineer comes next in the implementation order: Data Engineer (start/path/data-engineer.md)

+++

<!-- ai-section-version: 1 | source-hash: 45246cc7 -->
