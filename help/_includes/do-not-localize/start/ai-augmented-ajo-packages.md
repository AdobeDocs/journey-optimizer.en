---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The page explains the modular Adobe Journey Optimizer packaging model (base offers, channel add-ons, and the Decisioning add-on) and gives a capability reference for the legacy Select, Prime, and Ultimate packaging.

**Intents:**

* Identify which base offer (Journey Optimizer – Campaigns, Journey Optimizer – Journeys, or Journey Optimizer – Campaigns & Journeys) matches your primary use case.
* Select the channel add-on or add-on bundle (Outbound Delivery, Mobile, Web, or All Channels) that fits your engagement strategy.
* Compare which orchestration capabilities each base offer provides and which add-on each channel requires.
* Check whether Mobile messages, WhatsApp, and Decisioning are available for your organization.
* Determine whether your organization uses the modular packaging model or a legacy packaging model (Select, Prime, or Ultimate), and what each legacy package includes.

**Glossary:**

* **Modular packaging model** *(product-specific)*: The current packaging model of Adobe Journey Optimizer, built around base offers (Campaigns, Journeys, Campaigns & Journeys) and add-ons. You start with the base offer that matches your primary use case, then add the channels and advanced capabilities you need.
* **Base offer** *(product-specific)*: Determines your orchestration capability (Campaigns, Journeys, or both). Three base offers are available.
* **Journey Optimizer – Campaigns** *(product-specific)*: Base offer for batch, marketer-planned outreach. Audience-based, scheduled orchestration, with single or multi-step campaign workflows for batch engagement and marketer-planned outreach.
* **Journey Optimizer – Journeys** *(product-specific)*: Base offer for real-time customer engagement. Event-driven, 1:1 orchestration that supports both real-time and scheduled journey delivery. In this base offer, audience-based orchestration is supported only within journey use cases, not as standalone batch campaigns.
* **Journey Optimizer – Campaigns & Journeys** *(product-specific)*: Base offer that combines audience-based campaign orchestration and real-time journey orchestration in a single license.
* **Channel add-on** *(product-specific)*: Determines which messaging surfaces you can engage.
* **Outbound Delivery** *(product-specific)*: Channel add-on that includes email, push notifications, and direct mail. It includes Deliverability Fundamentals for IP warming support on new instances.
* **Deliverability Packages** *(product-specific)*: Three packages (Essentials, Enhanced, and Plus), available as separate add-ons, for ongoing deliverability monitoring and consultant-led support.
* **Mobile (add-on)** *(product-specific)*: Channel add-on to engage app users with in-session and persistent mobile experiences.
* **Web (add-on)** *(product-specific)*: Channel add-on to personalize web experiences without deploying code. It includes the web channel (visual and non-visual editor) and code-based channels for web surfaces.
* **All Channels** *(product-specific)*: Add-on that bundles Outbound Delivery, Mobile, and Web in a single purchase, including every channel from the three individual add-ons.
* **Transactional messaging** *(product-specific)*: Basic transactional messaging (event-triggered email, push, and mobile message), included with every base offer. The Outbound Delivery, Mobile, and Web add-ons unlock full marketing and campaign use of those channels, along with additional surfaces.
* **Decisioning add-on** *(product-specific)*: A distinct advanced capability add-on that enables you to define, manage, and deliver the best offer, action, or experience for each profile in real time, across any channel. It unlocks real-time offer selection using eligibility rules, ranking logic, and constraints; AI-powered ranking models to optimize offer performance automatically; and decisioning policies usable in journeys, campaigns, and code-based experiences.
* **Select (legacy package)** *(product-specific)*: Legacy package best suited for organizations getting started with batch and transactional messaging. It covers scheduled batch campaigns and transactional messaging, core campaign and journey execution, email, mobile, push, and custom action channel foundations, and standard orchestration guardrails.
* **Prime (legacy package)** *(product-specific)*: Legacy package that includes everything in Select, plus real-time, event-triggered journey orchestration, the channels web, in-app messaging, code-based experiences, content cards, and direct mail, and advanced audience segmentation and targeting.
* **Ultimate (legacy package)** *(product-specific)*: Legacy package that includes everything in Prime, plus real-time offer decisioning and personalization, AI-powered ranking and optimization models, and advanced reporting and experimentation capabilities.

**Guardrails:**

* Package availability and included capabilities may vary based on your agreement, selected add-ons, and regional availability.
* Channels are not bundled into the base offer.
* Total Data Volume entitlement depends on the base offer: Journey Optimizer – Campaigns customers receive 15 KB per addressable profile; Journey Optimizer – Journeys and Journey Optimizer – Campaigns & Journeys customers receive 75 KB per addressable profile.
* Batch campaigns and Orchestrated campaigns are available with Journey Optimizer – Campaigns and Journey Optimizer – Campaigns & Journeys, not with Journey Optimizer – Journeys.
* Automated journeys and Real-time event triggers are available with Journey Optimizer – Journeys and Journey Optimizer – Campaigns & Journeys, not with Journey Optimizer – Campaigns.
* Orchestrated campaigns support email, mobile messages, push notifications, direct mail, LINE, and custom channels only. Web, in-app, code-based, and content card channels are not supported in orchestrated campaign workflows.
* Code-based experiences require the Mobile or Web add-on.
* Transactional SMS (real-time, event-triggered) is supported with every base offer; broader marketing use of Mobile messages depends on your licensed configuration.
* Mobile messages and WhatsApp are not part of the standard Outbound Delivery, Mobile, or Web add-ons; their availability depends on your licensed configuration and agreement.
* Decisioning is not included in any base offer by default. It is available on all three base offers, subject to your license agreement.

**Prerequisites and permissions:**

* WhatsApp: requires a WhatsApp Business account.

**Applicability:**

* The base offers and add-ons described on the page apply to organizations that purchased Adobe Journey Optimizer under the modular packaging model.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Mobile message — variants: Mobile messages, SMS
* Canonical name: Code-based experiences — variants: code-based channels
* Canonical name: Journey Optimizer – Campaigns & Journeys — variants: Campaigns & Journeys
* Canonical name: AI-powered ranking — variants: AI-powered ranking models

**FAQ:**

* **Does every base offer include every channel?** No. The base offer determines your orchestration capability (Campaigns, Journeys, or both), and channel add-ons determine which messaging surfaces you can engage. You choose the combination that fits your use case and budget.
* **What is the difference between Campaigns and Journeys?** Campaigns are audience-based and marketer-planned: you define an audience, create a message, and schedule or trigger it as a batch send. Journeys are real-time and event-driven: they react to individual customer behavior as it happens and orchestrate 1:1 experiences across touchpoints. Campaigns & Journeys gives you both capabilities in a single license.
* **Which channels are supported in Orchestrated campaigns?** Email, mobile messages, push notifications, direct mail, LINE, and custom channels only.
* **Is Decisioning included in every configuration?** No. Decisioning is a distinct advanced capability add-on. Contact your Adobe representative to add Decisioning to your configuration.
* **Are Select, Prime, or Ultimate still the current packaging model?** Adobe Journey Optimizer is now offered through a modular packaging model built around base offers and add-ons. Existing customers using Select, Prime, or Ultimate terminology can use the legacy packaging reference of the page, or contact their Adobe representative to confirm their current entitlements. To move to the modular model, contact your Adobe representative.
* **Is the All Channels bundle more cost-effective than licensing Outbound Delivery, Mobile, and Web separately?** It is typically more cost-effective. If you expect to use all three, ask your Adobe representative to compare bundle pricing against individual add-ons.

**Examples:**

* Outbound Delivery typical use cases: promotional emails, transactional push alerts, physical mail campaigns.
* Mobile add-on typical use cases: onboarding flows, feature announcements, loyalty nudges, real-time in-app offers.
* Web add-on typical use cases: homepage banners, landing page personalization, A/B testing, headless web personalization via API.
* All Channels typical use case: a campaign that follows up an email with an in-app message and a personalized web banner.
* Campaigns are best for promotional outreach, newsletters, and multi-step audience workflows; Journeys are best for onboarding flows, post-purchase sequences, and real-time triggered messages.

**Related pages:**

* To learn about campaigns: [Journey Optimizer – Campaigns](/help/using/campaigns/get-started-with-campaigns.md)
* To learn about journeys: [Journey Optimizer – Journeys](/help/using/building-journeys/journey-gs.md)
* For Orchestrated campaigns: [Orchestrated campaigns](/help/using/orchestrated/gs-orchestrated-campaigns.md)
* For real-time event triggers in journeys: [Learn about journey events](/help/using/event/about-events.md)
* For deliverability: [Learn about deliverability](/help/using/reports/deliverability.md)
* For the Mobile messages channel: [Learn how to send mobile messages](/help/using/mobile/get-started-mobile.md)
* For the WhatsApp channel: [Learn how to use WhatsApp](/help/using/whatsapp/get-started-whatsapp.md)
* For the Decisioning add-on: [Learn how to use decisioning](/help/using/experience-decisioning/gs-experience-decisioning.md)
* For AI-powered ranking: [Learn about AI models](/help/using/offers/ranking/ai-models.md)
* To set up your environment and learn the core concepts: [Get started with Journey Optimizer](/help/using/start/get-started.md)
* To follow the structured onboarding path for your project: [Onboarding project guide](/help/using/start/onboarding-hub.md)
* To see which features are live and their lifecycle status: [Feature availability](/help/using/start/ajo-features-availability.md)
* To map engagement goals to capabilities: [Use case guide](/help/using/start/ajo-use-case-guide.md)
* To set up the email channel: [email](/help/using/email/get-started-email.md)
* To set up push notifications: [push notifications](/help/using/push/get-started-push.md)
* For the direct mail channel: [Learn how to use direct mail](/help/using/direct-mail/get-started-direct-mail.md)
* To set up in-app messaging: [in-app messaging](/help/using/in-app/get-started-in-app.md)
* To set up content cards: [content cards](/help/rp_landing_pages/content-card-landing-page.md)
* To set up the web channel: [the web channel](/help/using/web/get-started-web.md)
* To set up code-based experiences: [code-based experiences](/help/using/code-based/get-started-code-based.md)

**Personas:**

* **admin:** Can confirm which base offer the organization has: Journey Optimizer – Campaigns, Journey Optimizer – Journeys, or Journey Optimizer – Campaigns & Journeys. Can check the Total Data Volume entitlement, which depends on the base offer. The page states that Campaigns customers receive 15 KB per addressable profile, while Journeys and Campaigns & Journeys customers receive 75 KB per addressable profile. Where: "Step 1 — Identify your base offer".
* **marketer:** Can use the Orchestration capabilities table to see which base offer supports each orchestration capability. Can use the Channels and advanced capabilities table to see which add-on each channel requires. The page states that Orchestrated campaigns support email, mobile messages, push notifications, direct mail, LINE, and custom channels only. Where: "Compare at a glance".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Start with the base offer that matches your primary use case, then add the channels and advanced capabilities you need.
* **Next:** To set up your environment and learn the core concepts: [Get started with Journey Optimizer](/help/using/start/get-started.md); To follow the structured onboarding path for your project: [Onboarding project guide](/help/using/start/onboarding-hub.md)

+++

<!-- ai-section-version: 1 | source-hash: 6f3521fe -->
