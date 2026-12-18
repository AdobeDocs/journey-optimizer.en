---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains what campaigns are in Adobe Journey Optimizer, compares the three campaign types, lists the prerequisites, and outlines the six-step campaign creation workflow.

**Intents:**

* Understand how campaigns differ from journeys.
* Choose between Orchestrated campaigns, Action campaigns and API triggered campaigns for a use case.
* Check the audiences, channel configurations and permissions needed before working with campaigns.
* Follow the campaign creation workflow from defining objectives to monitoring and analyzing results.
* Find the type-specific guides for properties, content, review, activation and reporting.

**Glossary:**

* **Campaigns** *(product-specific)*: coordinated marketing actions that deliver content to a specific audience across one or more channels, performed simultaneously, either immediately or on a defined schedule.
* **Orchestrated campaigns** *(product-specific)*: campaigns that provide a visual, drag-and-drop canvas to design and automate complex, multi-step marketing workflows, from audience segmentation to personalized message delivery across channels.
* **Action campaigns** *(product-specific)*: campaigns for straightforward, one-off or recurring batch communications that run at a specific time.
* **API triggered campaigns** *(product-specific)*: campaigns activated through API calls, enabling automated messaging directly from external systems, with personalization using profile attributes and real-time context data from the API payload.
* **Marketing (Action campaigns)**: the category for promotional offers, engagement campaigns, announcements, legal notices, or policy updates.
* **Transactional (Action campaigns)**: the category for disruptions, emergencies and cancellations.
* **Marketing (API triggered campaigns)**: the category for personalized marketing communications to targeted audiences.
* **Transactional (API triggered campaigns)**: the category for messages following individual actions, such as password resets or cart purchases.
* **Engageable Profiles** *(product-specific)*: the organization's license metric to which every profile engaged by a campaign counts, over a rolling 12-month window, counted once per sandbox.

**Guardrails:**

* Only audiences generated using segment definitions, custom upload, composition workflows, or Federated Audience Composition can be targeted.
* Active campaigns cannot be edited. To make changes, you must duplicate the campaign.
* Activating a campaign to a large or new audience can cause a significant increase in the Engageable Profiles count.

**Prerequisites and permissions:**

* Audiences must be available in Adobe Experience Platform before creating campaigns.
* Channel configurations (presets) must be created and available for the channels you want to use.
* You need appropriate permissions based on the campaign type. Contact your administrator if you cannot access campaign functionalities.
* Action campaigns and API triggered campaigns: Campaign administrator, Campaign approver, Campaign manager, Campaign viewer.
* Orchestrated campaigns: Orchestrated Campaign Administrator, Orchestrated Campaign Approver, Orchestrated Campaign Manager, Orchestrated Campaign Viewer.
* Permissions are assigned from the built-in campaign related Roles in the Permissions product.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Federated Audience Composition — Acronym: FAC
* Synonyms: "Action campaigns" = "Scheduled campaigns"
* Synonyms: "API triggered campaigns" = "API-triggered campaigns"
* Synonyms: "Channel configurations" = "presets"
* Do not confuse: "campaigns" ≠ "journeys". With journeys, actions execute in sequence; with campaigns, actions are performed simultaneously.
* Do not confuse: "Marketing" ≠ "Transactional". Marketing Action campaigns require recipients to be opted in; Transactional Action campaigns do not require opt-in.
* Do not confuse: "Campaign administrator" (Action campaigns and API triggered campaigns) ≠ "Orchestrated Campaign Administrator" (Orchestrated campaigns). The same split applies to the approver, manager and viewer roles.

**FAQ:**

* **What is the difference between campaigns and journeys?** In journeys, actions execute sequentially. In campaigns, actions are performed simultaneously, either immediately or on a defined schedule.
* **Which campaign type should I choose if I am not sure?** Start with Action campaigns for scheduled batch communications or API-triggered campaigns for real-time messaging. These cover most common use cases.
* **Do Transactional Action campaigns require opt-in?** No. Transactional Action campaigns do not require opt-in. Marketing Action campaigns require recipients to be opted in.
* **Can I edit an active campaign?** No. Active campaigns cannot be edited. You must duplicate the campaign to make changes.
* **Which audiences can a campaign target?** Only audiences generated using segment definitions, custom upload, composition workflows, or Federated Audience Composition.
* **Do campaign profiles count toward my license?** Yes. Every profile engaged by a campaign counts toward the Engageable Profiles license metric.

**Examples:**

* Orchestrated campaigns: multi-step customer engagement programs, complex segmentation and targeting strategies, cross-channel campaign orchestration, brand-initiated marketing at scale, advanced workflow automation with multiple decision points.
* Action campaigns: monthly newsletters to customer segments, time-sensitive promotional announcements, seasonal marketing campaigns, product launch communications, service disruption notifications.
* API triggered campaigns: password reset confirmations, cart abandonment recovery, order confirmations and shipping updates, account activity notifications, real-time personalized recommendations.

**Best practices:**

* Before starting, clarify the goal, the audience, the campaign type, the channels and when the campaign should execute.
* Always review your campaign before activation: preview content with test profiles, check targeting, verify schedule and activation settings, request approval if using the approval workflow, and test deliverability with seed lists.

**Related pages:**

* To create your first campaign or learn about Action campaigns: [Create your first campaign](/help/using/campaigns/create-campaign.md)
* To learn about Orchestrated campaigns: [Learn about Orchestrated campaigns](/help/using/orchestrated/gs-orchestrated-campaigns.md)
* To learn about API triggered campaigns and monitor them: [Learn about API-triggered campaigns](/help/using/campaigns/api-triggered-campaigns.md)
* To get started with audiences: [Get started with audiences](/help/using/audience/about-audiences.md)
* To check which audience types you can use: [Learn which audience types you can use](/help/using/audience/target-audiences.md)
* To monitor the Engageable Profiles count: [Monitor your Engageable Profiles count](/help/using/audience/license-usage.md)
* To set up channel configurations: [Set up channel configurations](/help/using/configuration/channel-surfaces.md)
* To learn about the built-in roles: [Learn about built-in roles](/help/using/administration/ootb-product-profiles.md)
* To see the supported channels by campaign type: [See supported channels by campaign type](/help/using/channels/gs-channels.md)
* To deliver an Action campaign message in batches over time: [send using waves](/help/using/delivery/send-using-waves.md)
* To configure Action campaign properties: [Action campaign properties](/help/using/campaigns/campaign-properties.md)
* To configure API triggered campaign properties: [API-triggered campaign properties](/help/using/campaigns/api-triggered-campaign-properties.md)
* To set up, design, review, activate and analyze Orchestrated campaigns: [Orchestrated campaign setup](/help/using/orchestrated/create-orchestrated-campaign.md)
* To design Action campaign content: [Action campaign content](/help/using/campaigns/campaign-content.md)
* To design API triggered campaign content: [API-triggered campaign content](/help/using/campaigns/api-triggered-campaign-content.md)
* To review, activate or set up approval for Action campaigns: [Review Action campaigns](/help/using/campaigns/review-activate-campaign.md)
* To review and activate API triggered campaigns: [Review API-triggered campaigns](/help/using/campaigns/review-activate-api-triggered-campaign.md)
* To view Action campaign reports: [Action campaign reports](/help/using/reports/campaign-global-report-cja.md)
* To schedule campaigns: [Learn about scheduling](/help/using/campaigns/campaign-schedule.md)
* To select the campaign audience: [Select campaign audience](/help/using/campaigns/campaign-audience.md)
* To avoid message delivery during specified time windows: [Configure quiet hours](/help/using/conflict-prioritization/quiet-hours.md)
* To use targeting rules and content experiments: [Optimize campaigns](/help/using/content-management/gs-message-optimization.md)

**Personas:**

* **marketer:** Can create Orchestrated campaigns, Action campaigns or API triggered campaigns, configure their properties, design content, review, activate and monitor them. The page states that active campaigns cannot be edited, and you must duplicate a campaign to make changes. Where: "Your campaign creation workflow".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Name and describe your campaign for easy identification.
* **Previous:** Audiences must be available in Adobe Experience Platform before creating campaigns: [Get started with audiences](/help/using/audience/about-audiences.md); Channel configurations (presets) must be created and available for the channels you want to use: [Set up channel configurations](/help/using/configuration/channel-surfaces.md)
* **Next:** When you are ready to start building: [Create your first campaign](/help/using/campaigns/create-campaign.md)

+++

<!-- ai-section-version: 1 | source-hash: ebded8de -->
