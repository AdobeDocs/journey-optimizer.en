---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to create and activate email campaigns dedicated to IP warmup, so that they can be scheduled and used within an IP warmup plan.

**Intents:**

* Create an email channel configuration for the domain and the IPs identified for an IP warmup plan, working with your deliverability consultant to identify them.
* Create a scheduled marketing campaign, select the Email action and select the configuration created for IP warmup.
* Select IP warmup plan activation from the Schedule section of the campaign.
* Optionally add targeting rules from the Optimization section of an IP warmup campaign to deliver different content to subsets of the audience based on profile attributes.
* Activate the IP warmup campaign so that its status changes to Live and the campaign is ready for use in an IP warmup plan.
* Retrieve all the IP warmup campaigns created on the current sandbox by filtering the Campaigns list on the IP warmup campaign option.

**Glossary:**

* **IP warmup campaign** *(product-specific)*: A campaign specifically designed for use in an IP warmup plan. Before creating the IP warmup plan itself in Journey Optimizer, you first need to create one or more of these campaigns.
* **IP warmup plan activation** *(product-specific)*: Selected from the Schedule section of the campaign. The campaign schedule is then driven by the IP warmup plan the campaign will be associated with, meaning that the schedule is not defined anymore in the campaign itself.

**Guardrails:**

* Do not edit the email channel configuration used for IP warmup after the IP warmup plan has started.
* Audiences allowed in an IP warmup campaign must be segment-based and created using the default merge policy.
* CSV upload audiences and Data Distiller audiences (audiences built using SQL queries) are not supported in IP warmup campaigns and result in an error upon campaign activation.
* Business rules should not be used on IP warmup plans. Applying business rules could hinder reaching the desired number of targeted profiles for campaigns.
* For a live campaign with IP warmup plan activated, the Delete button is available until the campaign is associated with an IP warmup plan. Once used in a plan, the campaign cannot be deleted anymore.
* An IP warmup campaign can only be used in one IP warmup plan. The same campaign can be used in one or more phases of the same IP warmup plan.
* When using targeting rules in an IP warmup campaign, the IP warmup campaign audience is evaluated once through the daily batch segmentation cycle. Profile membership is fixed at run activation and is not re-evaluated per run.
* When using targeting rules in an IP warmup campaign, profile attributes used in targeting rules are read at the time each run is executed, reflecting the most recently ingested batch profile data, not real-time profile updates.

**Terminology:**

* Canonical name: IP warmup campaign — variants: campaign with IP warmup plan activated, campaign specifically designed for use in an IP warmup plan
* Canonical name: Email channel configuration — variants: email configuration, configuration

**FAQ:**

* **Do I need to create the IP warmup campaign before the IP warmup plan?** Yes. Before creating the IP warmup plan itself, you first need to create one or more campaigns specifically designed for use in an IP warmup plan.
* **Where is the schedule of an IP warmup campaign defined?** When IP warmup plan activation is selected, the campaign schedule is driven by the IP warmup plan the campaign will be associated with. The schedule is not defined anymore in the campaign itself.
* **Which audiences can I use in an IP warmup campaign?** Audiences must be segment-based and created using the default merge policy. CSV upload audiences and Data Distiller audiences are not supported and result in an error upon campaign activation.
* **Can I use the same IP warmup campaign in several IP warmup plans?** No. An IP warmup campaign can only be used in one IP warmup plan, but the same campaign can be used in one or more phases of the same IP warmup plan.
* **Can I delete an IP warmup campaign?** For a live campaign with IP warmup plan activated, the Delete button is available until the campaign is associated with an IP warmup plan. Once used in a plan, the campaign cannot be deleted anymore.
* **What happens to the campaign status when the IP warmup plan is marked as completed?** When a live campaign is used in an IP warmup plan, after the plan is marked as completed, the status of that campaign changes to Stopped.

**Related pages:**

* To create the email channel configuration for the warmup domain and IPs: [configuration](/help/using/configuration/channel-surfaces.md)
* To select the domain and IPs in an email configuration: [Configure email settings](/help/using/email/email-settings.md)
* About when an IP warmup plan has started: [started](/help/using/configuration/ip-warmup-execution.md)
* To create a scheduled marketing campaign: [campaign](/help/using/campaigns/create-campaign.md)
* To select the Email action in the campaign: [Email](/help/using/email/create-email.md)
* About the campaign schedule: [schedule](/help/using/campaigns/campaign-schedule.md)
* To define the campaign audience: [audience](/help/using/audience/about-audiences.md)
* To define the email content: [content](/help/using/email/get-started-email-design.md)
* About segment-based audiences: [segment-based](/help/using/audience/creating-a-segment-definition.md)
* About CSV upload audiences: [CSV upload audiences](/help/using/audience/custom-upload.md)
* For more information on how to configure a campaign: [Get started with campaigns](/help/using/campaigns/get-started-with-campaigns.md)
* To add targeting rules from the Optimization section: [Use targeting in message optimization](/help/using/content-management/optimization-targeting.md)
* To activate the campaign: [Activate](/help/using/campaigns/review-activate-campaign.md)
* About business rules: [Business rules](/help/using/conflict-prioritization/rule-sets.md)
* To use the live campaign in an IP warmup plan, including in several phases: [Create an IP warmup plan](/help/using/configuration/ip-warmup-plan.md)
* About campaign statuses: [status](/help/using/campaigns/manage-campaigns.md)

**Personas:**

* **admin:** Can create an email channel configuration for the domain and the IPs identified for the warmup plan, and select it in a scheduled marketing campaign. Can select IP warmup plan activation from the Schedule section, so that the IP warmup plan drives the campaign schedule. Can filter the Campaigns list on the IP warmup campaign option to retrieve all the IP warmup campaigns created on the current sandbox. The page states that audiences allowed in an IP warmup campaign must be segment-based and created using the default merge policy. Where: "Create IP warmup campaigns".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Create an email channel configuration for the domain and the IPs that you have identified for your warmup plan.
* **Success check:** After you activate the campaign, its status changes to Live and the campaign is displayed in the Campaigns list.
* **Previous:** To create the email channel configuration for the domain and the IPs identified for the warmup plan, before creating the campaign: [configuration](/help/using/configuration/channel-surfaces.md)

+++

<!-- ai-section-version: 1 | source-hash: 0796c881 -->
