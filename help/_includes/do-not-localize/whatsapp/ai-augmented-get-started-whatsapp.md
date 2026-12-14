---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Journey Optimizer can send WhatsApp messages through Meta's Cloud API in journeys and campaigns; this page gives the use cases, the situations where another channel fits better, the prerequisites and the limitations of the WhatsApp channel.

**Intents:**

* Send WhatsApp messages in a journey: create a journey, add an Action activity with the WhatsApp channel selected, define basic settings, then browse to the Actions: WhatsApp right pane to create the content of the WhatsApp message.
* Send WhatsApp messages in a campaign: create a campaign, select WhatsApp as your action, define basic settings, then edit the message content to define the WhatsApp message to send.
* Decide whether WhatsApp fits a scenario, or whether to consider another channel.
* Check what Meta accounts, token and templates are required before integrating WhatsApp with Journey Optimizer.
* Understand the limitations of the WhatsApp channel, including the suspension of marketing template messages to United States phone numbers starting April 2025.

**Glossary:**

* **Cloud API** *(product-specific)*: Meta's API through which Journey Optimizer sends WhatsApp messages; messages are delivered through Meta's verified Cloud API with sender verification.
* **Actions: WhatsApp right pane** *(product-specific)*: In a journey, the right pane where you create the content for the WhatsApp message.
* **WhatsApp Flow templates** *(product-specific)*: Templates that let you build guided, multi-step interactions within the WhatsApp chat.
* **United States phone number**: For the marketing template message suspension, a number composed of a +1 dialing code and a US area code.

**Guardrails:**

* The WhatsApp channel in Adobe Journey Optimizer is HIPAA-ready, but third-party vendors are not covered under Adobe's BAA. Customers are responsible for their own compliance and vendor validation. HIPAA-ready services are the Adobe products designated for use with protected health information (PHI). To process PHI, you need the correct license and a signed Business Associate Agreement (BAA) with Adobe.
* Automated or predefined response messages are not yet supported in the WhatsApp channel.
* Starting April 2025, delivery of all marketing template messages to WhatsApp users who have a United States phone number has been temporarily suspended.
* The native integration functionality does not allow integration with a third-party Business Service Provider (BSP).

**Prerequisites and permissions:**

* A Meta Business Manager account.
* A WhatsApp Business Account with verified sender name and phone number.
* A user authorization token with appropriate permissions.
* Approved Meta templates.
* Acknowledgment of the WhatsApp content rules before proceeding with integration.
* Acknowledgment of compliance with Meta Policies before proceeding with integration.
* Acknowledgment of the 24 Hour conversation limits before proceeding with integration: Meta limits the number of unique users that your business can message outside of a customer service window within a moving 24-hour period.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Business Service Provider — Acronym: BSP — variants: third-party Business Service Provider
* Canonical name: Cloud API — variants: Meta's Cloud API, Meta's verified Cloud API

**FAQ:**

* **Where can I send WhatsApp messages in Journey Optimizer?** In journeys and in campaigns, including action campaigns, API-triggered campaigns and orchestrated campaigns.
* **What do I need before integrating WhatsApp with Journey Optimizer?** A Meta Business Manager account, a WhatsApp Business Account with verified sender name and phone number, a user authorization token with appropriate permissions, and approved Meta templates.
* **Can I integrate a third-party Business Service Provider (BSP)?** No. The native integration functionality does not allow integration with a third-party BSP.
* **Are automated or predefined response messages supported?** No, automated or predefined response messages are not yet supported.
* **Can marketing template messages be delivered to WhatsApp users with a United States phone number?** No. Starting April 2025, delivery of all marketing template messages to WhatsApp users who have a United States phone number has been temporarily suspended.
* **Is the WhatsApp channel HIPAA-ready?** Yes, but third-party vendors are not covered under Adobe's BAA, and customers are responsible for their own compliance and vendor validation.

**Examples:**

* High global engagement: reaching international audiences already active on WhatsApp.
* Rich, interactive messages with images, videos, buttons and quick replies: product catalogs, appointment confirmations with quick-reply options.
* Two-way conversational experiences, where recipients can reply within the same thread: customer support conversations, order tracking questions.
* Interactive multi-screen experiences with WhatsApp Flow templates: surveys, lead capture forms.
* Compliance and trust via the official API: brand-verified communications that build recipient trust.
* Integration with other channels: multi-channel journeys using WhatsApp as a complementary touchpoint.

**Best practices:**

* WhatsApp works best when your audience already uses the platform and you want to combine rich content with a genuinely two-way conversation.
* Consider another channel when your audience does not use WhatsApp, since adoption varies widely by region and demographic.
* Consider another channel when recipients have not given explicit opt-in, which is required by Meta's messaging policies.
* Consider another channel when the message is urgent and needs guaranteed delivery, which mobile messages or push handles better given WhatsApp's delivery and template review constraints.
* Consider another channel, such as email, when the content is lengthy or complex, since email offers more space and richer formatting.
* Consider another channel when real-time conversational support is not feasible on your side, since two-way WhatsApp threads set an expectation of a timely reply.

**Related pages:**

* To create a journey: [Create your first journey](/help/using/building-journeys/journey-gs.md)
* To create an action campaign: [an action campaign](/help/using/campaigns/campaign-action.md)
* To create an API-triggered campaign: [an API-triggered campaign](/help/using/campaigns/api-triggered-campaigns.md)
* To create an orchestrated campaign: [an orchestrated campaign](/help/using/orchestrated/create-orchestrated-campaign.md)

**Personas:**

* **marketer:** Can add an Action activity with the WhatsApp channel selected in a journey, define basic settings and create content in the Actions: WhatsApp right pane. Can create a campaign, select WhatsApp as the action, define basic settings and edit the message content to define the WhatsApp message to send. Can create action campaigns, API-triggered campaigns and orchestrated campaigns with WhatsApp. The page states that, starting April 2025, delivery of all marketing template messages to WhatsApp users with a United States phone number has been temporarily suspended. Where: "Get started with WhatsApp messages".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Create a journey, add an Action activity with the WhatsApp channel selected and define basic settings.

+++

<!-- ai-section-version: 1 | source-hash: b7e980a9 -->
