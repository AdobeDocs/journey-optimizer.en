---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to create, monitor, edit, deactivate and tag channel configurations in Adobe Journey Optimizer, which define the technical parameters used to send messages from a journey or a campaign.

**Intents:**

* Create a channel configuration that defines the technical parameters required for messages, so that it can be selected when creating messages from a journey or a campaign.
* Select marketing actions in a channel configuration to associate consent policies with the messages using this configuration.
* Monitor channel configurations by status, and identify the failure reason when a channel configuration creation fails.
* Edit a channel configuration and, for an Active channel configuration, check the details of its update on the Recent update screen.
* Deactivate an Active channel configuration to make it unavailable to create new messages.
* Add Adobe Experience Platform tags to a channel configuration to categorize it for improved search, then filter channel configurations on tags.

**Glossary:**

* **Channel configuration** *(product-specific)*: A configuration that defines all the technical parameters required for messages, such as email type, sender email and name, reply and error routing, mobile apps and mobile message configuration.
* **Marketing action** *(product-specific)*: Selected in a channel configuration to associate consent policies with the messages using this configuration. All consent policies associated with the marketing action are leveraged in order to respect the preferences of customers.
* **Guided channel setup** *(product-specific)*: A unified experience that automates and validates channel setup, speeding up the process of getting started with Journey Optimizer.
* **Draft (channel configuration status)**: The channel configuration has been saved as a draft and has not been submitted yet. Open it to resume the configuration.
* **Processing (channel configuration status)**: The channel configuration has been submitted and is going through several verification steps.
* **Active (channel configuration status)**: The channel configuration has been verified and can be selected to create messages.
* **Failed (channel configuration status)**: One or several checks have failed during the channel configuration verification.
* **Deactivated (channel configuration status)**: The channel configuration is deactivated and cannot be used to create new messages.
* **Checks (channel configuration verification)**: Configuration and technical tests performed by the Adobe team while a new channel configuration has the Processing status. They include SPF validation, DKIM validation, MX record validation, Check IPs denylisting, Helo host check, IP pool verification, A/PTR record and t/m/res subdomain verification, and FBL registration. The FBL registration check is performed only the first time an email configuration is created for a given subdomain.
* **Processing (update status)**: The channel configuration update has been submitted and is going through several verification steps. If you edit a configuration that was already active, its status remains Active during the validation process, the Recent update icon displays next to its name in the channel configurations list, and the messages configured using this configuration still use the older version of the configuration.
* **Success (update status)**: The updated channel configuration has been verified and can be selected to create messages. The new version of the configuration is automatically used in all messages using this configuration, but you may have to wait a few minutes before it is consumed by the unitary messages, and until the next batch for it to be effective in batch messages.
* **Failed (update status)**: One or several checks have failed during the channel configuration update verification. The older version of the configuration is still used, and the configuration becomes editable again so that you can update the settings that need to be fixed.
* **Recent update icon** *(product-specific)*: The icon displayed next to the name of an Active channel configuration that was updated. It opens the Recent update screen, which shows information such as the update status and the list of requested changes.
* **SPF (Sender Policy Framework)**: An email authentication protocol that allows specifying the authorized IPs that can send emails from a given subdomain.
* **DKIM (DomainKeys Identified Mail)**: Allows the recipient server to verify that the received message was sent by the genuine sender of the associated domain and that the content of the original message was not altered on its way.

**Guardrails:**

* A channel configuration name must begin with a letter (A-Z) and can only contain alpha-numeric characters. The underscore (`_`), dot (`.`) and hyphen (`-`) characters can also be used.
* You cannot proceed with email configuration creation while the selected IP pool is under edition (Processing status) and has never been associated with the selected subdomain. Save the configuration as draft and wait until the IP pool has the Success status to resume configuration creation.
* When creating an email configuration for a new subdomain, the process for creating the first channel configuration can take 10 min to 10 days.
* When creating an email configuration in a non-production sandbox, or with a subdomain already used in another approved channel configuration, the process takes only up to 3 hours.
* The processing time of a channel configuration edition can take up to 3 hours.
* Edits limited to the Description, Email type and/or Email retry parameters fields of a channel configuration take effect instantly, with no processing delay.
* You cannot edit the Push notification settings of a channel configuration. A channel configuration that is only configured for the Push notification channel is not editable.
* When editing an email configuration, you cannot add new profile attributes to header parameters. You must create a new channel configuration.
* When a channel configuration has the Active status, the Name, Select channel and Subdomain fields are read-only and cannot be modified.
* You cannot modify a channel configuration while its update is in progress. Its name can still be selected, but all the fields are greyed out.
* You cannot deactivate a channel configuration that is referenced by any live journey: the attempt results in an error. Ensure that all live journeys using this configuration are closed or stopped before deactivating it.
* You cannot deactivate a channel configuration while an update to it is processing. You must wait until the update is successful or has failed.
* Deactivated channel configurations cannot be deleted, to avoid any issue in journeys using these configurations to send messages. Their names remain reserved and cannot be reused for new channel configurations.
* You cannot directly edit a deactivated channel configuration. You can duplicate it and edit the copy to create a new version, or activate it again and wait until the update is successful to edit it.

**Prerequisites and permissions:**

* To create, edit and delete channel configurations, you must have the Manage messages presets permission.
* You must perform the Email configuration, Push configuration, Mobile configuration, In-app configuration, Code-based configuration, Web configuration and Direct mail configuration steps before creating channel configurations.
* Consent policies are currently only available for organizations that have purchased the Healthcare Shield and Privacy and Security Shield add-on offerings.

**Terminology:**

* Canonical name: channel configuration — variants: message presets, configuration
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Object level access control — Acronym: OLAC — variants: Object Level Access Control
* Canonical name: Sender Policy Framework — Acronym: SPF
* Canonical name: DomainKeys Identified Mail — Acronym: DKIM
* Canonical name: Mail eXchange — Acronym: MX
* Do not confuse: Processing (channel configuration status: a new channel configuration is going through verification) ≠ Processing (update status: a channel configuration update is going through verification, while an already active configuration keeps the Active status).
* Do not confuse: Failed (channel configuration status: one or several checks have failed during the channel configuration verification) ≠ Failed (update status: one or several checks have failed during the update verification, and the older version of the configuration is still used).

**FAQ:**

* **Which permission is needed to create, edit and delete channel configurations?** You must have the Manage messages presets permission.
* **How long does processing take when creating an email configuration for a subdomain?** For new subdomains, creating the first channel configuration can take 10 min to 10 days. For non-production sandboxes, or if the subdomain is already used in another approved channel configuration, it takes only up to 3 hours.
* **Which version of an active channel configuration do messages use while its update is being validated?** During the validation process, the messages configured using this configuration are still using the older version of the configuration.
* **Why can a channel configuration not be deactivated?** You cannot deactivate a channel configuration if it is referenced by any live journey, or while an update to it is processing.
* **Can a deactivated channel configuration be deleted or edited?** It cannot be deleted and cannot be directly edited. You can duplicate it and edit the copy, or activate it again and wait until the update is successful to edit it.
* **What should I do if a channel configuration creation fails?** Check the failure reason and contact Adobe Customer Care to get assistance.

**Troubleshooting:**

* **SPF validation failed**: The IP addresses in the SPF record do not match the IP addresses used for sending emails to the mailbox providers. Contact Adobe Customer Care to get assistance.
* **DKIM validation failed**: The receiving mail servers are unable to verify the authenticity of the message content and its association with the sending domain. Contact Adobe Customer Care to get assistance.
* **MX record validation failed**: The mail servers responsible for accepting inbound emails on behalf of a given subdomain are not correctly configured. Contact Adobe Customer Care to get assistance.
* **Deliverability configurations failed**: This failure can happen due to any of the following reasons: blocklisting of the allocated IPs, invalid `helo` name, emails being sent from IPs other than the ones specified in the IP pool of the corresponding configuration, or inability to deliver emails to inboxes of major ISPs. Contact Adobe Customer Care to get assistance.

**Related pages:**

* For the permission required to create, edit and delete channel configurations: [Manage messages presets](/help/using/administration/high-low-permissions.md)
* To perform the email configuration steps before creating channel configurations: [Email configuration](/help/using/email/get-started-email-config.md)
* To perform the push configuration steps before creating channel configurations: [Push configuration](/help/using/push/push-configuration.md)
* To perform the mobile configuration steps before creating channel configurations: [Mobile configuration](/help/using/mobile/mobile-configuration.md)
* To perform the in-app configuration steps before creating channel configurations: [In-app configuration](/help/using/in-app/inapp-configuration.md)
* To perform the code-based configuration steps before creating channel configurations: [Code-based configuration](/help/using/code-based/code-based-configuration.md)
* To perform the web configuration steps before creating channel configurations: [Web configuration](/help/using/web/web-configuration.md)
* To perform the direct mail configuration steps before creating channel configurations: [Direct mail configuration](/help/using/direct-mail/direct-mail-configuration.md)
* To use the guided channel setup: [Set up mobile and web](/help/using/configuration/set-mobile-config.md)
* To assign custom or core data usage labels with Manage access: [Learn more about Object Level Access Control (OLAC)](/help/using/administration/object-based-access.md)
* To associate consent policies with marketing actions: [Work with consent policies](/help/using/action/consent.md)
* For an IP pool under edition (Processing status) that blocks email configuration creation: [Create IP pools, Edit an IP pool section](/help/using/configuration/ip-pools.md)
* To view, list, and inspect channel configurations in Coworker: [Channel Operation skill](/help/using/channels/channels-coworker-skills.md)
* For the profile attributes that cannot be added to header parameters: [profile attributes](/help/using/personalization/personalization-build-expressions.md)
* To close or stop live journeys before deactivating a channel configuration: [Learn how to end a journey](/help/using/building-journeys/end-journey.md)
* To categorize channel configurations with tags and filter them on tags: [Learn how to work with Unified Tags](/help/using/start/search-filter-categorize.md)

**Personas:**

* **admin:** Can create a channel configuration from the Channels > General settings > Channel configurations menu, and select the Marketing action to associate consent policies. Can select Manage access to assign custom or core data usage labels to the configuration. Can monitor channel configurations by status, edit them, and deactivate an Active channel configuration to make it unavailable to create new messages. The page states that the Manage messages presets permission is required to create, edit and delete channel configurations. Where: "Create a channel configuration".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Access the Channels > General settings > Channel configurations menu, then select Create channel configuration.
* **Success check:** Once the checks are successful, the channel configuration gets the Active status and is ready to be used to deliver messages.
* **Previous:** Before creating, editing or deleting channel configurations, get the required permission: [Manage messages presets](/help/using/administration/high-low-permissions.md); Before creating channel configurations, perform the email configuration steps: [Email configuration](/help/using/email/get-started-email-config.md)

+++

<!-- ai-section-version: 1 | source-hash: ab0f3688 -->
