---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This guide is organized around business goals rather than product features: find the goal that matches your need, then follow the link to start with the recommended Adobe Journey Optimizer capability, without needing to know the feature name first.

**Intents:**

* Find the recommended Journey Optimizer capability for a business goal, such as setting up the environment, engaging customers as events happen, reaching audiences at scale, personalizing content, coordinating and governing delivery, or measuring and optimizing.
* Check what to have in place before building a welcome journey, an abandoned cart recovery, a re-engagement journey, a newsletter or promotion, or an offer decision.
* Follow a starter flow for a first project: welcome new customers, recover abandoned carts, send transactional messages, launch a campaign with content testing, or personalize offers per customer.
* Choose between a journey, a campaign and an orchestrated campaign.
* Choose a channel to deliver on: Email, Push, SMS/MMS/RCS, WhatsApp, In-app, Web, Code-based experience or Direct mail.
* Discover Use Case Playbooks for common marketing scenarios.

**Glossary:**

* **Use Case Playbooks** *(product-specific)*: Pre-built workflows that help you implement common marketing scenarios quickly. Each playbook includes ready-to-use journeys, messages, schemas, and segments.
* **Starter flow**: A short, outcome-oriented set of steps for a first project: what you will build, who it is for, and how to get there.
* **(AI) tag**: The tag in the tables of this guide that marks the capabilities with AI built in.

**Guardrails:**

* For an abandoned cart or browse recovery journey, the journey must include a condition to exit profiles who complete the purchase before the wait period ends.
* To re-engage inactive or lapsing customers, use a Read Audience journey entry, not an event.
* Coworker does not support schedule recurrence: if you create the re-engagement journey with Coworker, set the recurring schedule in Journey Optimizer afterward.
* To send a newsletter or promotion to a segment, scheduled campaigns are the right choice, not journeys, if this is a one-time or recurring send with no branching logic.

**Prerequisites and permissions:**

* Welcome a new customer or subscriber (event-triggered journey): make sure you have a journey entry event configured to capture the sign-up trigger, an email or push channel surface set up for your sandbox, and at least one test profile available to validate the journey before publishing.
* Recover an abandoned cart or browse session (event-triggered journey): you need a behavioral event that captures the cart or browse action from your web or mobile SDK, a wait activity strategy decided (typically 1–4 hours before the first nudge), and a channel surface ready for the follow-up message.
* Re-engage inactive or lapsing customers (journeys and audiences): you need an audience defined in Adobe Experience Platform that identifies inactive profiles (for example no purchase or login in 60 days), a decision on the re-engagement channel (email, push, or mobile), and a suppression rule or frequency cap to avoid contacting recently messaged profiles.
* Send a newsletter or promotion to a segment (scheduled campaign): you need a published audience segment in Adobe Experience Platform, an email channel surface with a verified sending domain, and any content fragments or templates you plan to reuse already published.
* Show the best offer for each customer (decisioning): decisioning requires a specific setup sequence. You need decision items (offers) created with eligibility rules and attributes, a selection strategy or ranking formula configured, and a decision policy attached to the surface where offers will appear.
* Use Case Playbooks: a sandbox with appropriate permissions, channel configurations for email, push, and/or mobile messages, and user permissions to create journeys and messages.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Experience Platform, Platform
* Canonical name: API-triggered campaign — variants: campaign triggered by an external system
* Do not confuse: "Journey" ≠ "Campaign" ≠ "Orchestrated campaign". Use a journey for behavior-driven, multi-step scenarios where each customer moves at their own pace; a campaign for a simple scheduled or API-triggered message to an audience; an orchestrated campaign for a complex batch workflow with multi-entity segmentation.
* Do not confuse: "Live reports" ≠ "Global reports". Live reports show performance metrics for a live journey or campaign; global reports cover full campaign or journey performance after it ends.

**FAQ:**

* **How do I find the right capability if I do not know the feature name?** Find the goal that matches your need in this guide, then follow the link to start with the recommended capability.
* **Which capabilities use AI?** Look for the (AI) tag in the tables. The conversational AI Assistant can also answer product questions and surface operational insights about your journeys at any time.
* **What if there is no end-to-end tutorial for my scenario?** Where an end-to-end tutorial is not available for a specific scenario, the link takes you to the best current starting point to learn the capability and begin.
* **Can I build a welcome or abandoned cart journey with Coworker?** Yes. You can also build these journeys with Coworker by describing them in natural language.
* **Should I use a journey or a scheduled campaign for a newsletter?** Scheduled campaigns are the right choice, not journeys, if this is a one-time or recurring send with no branching logic.
* **How are transactional messages sent?** With a campaign triggered by an external system: you design and personalize the message template, and your developer calls the campaign endpoint from your order or fulfillment system.

**Troubleshooting:**

* **First-time decisioning setup fails to return results:** the page states that skipping the decisioning setup sequence (decision items, selection strategy or ranking formula, decision policy) is the most common reason.

**Examples:**

* Delayed shipment recovery (unified profile and audience exclusion): a clothing store excludes the customers whose shipments are delayed from the scheduled customer satisfaction send and instead sends them a personalized email apologizing for the delay, with a discount code and product recommendations based on past purchases.
* Real-time in-store engagement (geofence triggering and push): a retailer sends a loyal customer who pulls into the store parking lot a push notification about a sweater that is back in stock in the customer's size.
* Cart abandonment recovery (event-triggered multi-step journey): the customer receives a personalized email reminding them of the items left behind; if they do not click through within 24 hours, a follow-up push notification personalized based on browsing history and loyalty status is sent.
* Streaming service welcome series (event-triggered welcome journey): the sign-up event starts a welcome journey with a welcome email; if no login activity is detected within 48 hours, a follow-up push notification with content recommendations based on the stated interests during sign-up is sent.
* Reservation reminder with directions (scheduled and location-aware messaging): a hospitality brand sends each guest a reminder one hour before the reservation, with the guest's name, reservation time and location-based directions assembled from the customer profile and booking data.
* Intelligent promotional campaign (content generation and experimentation): Generate Content produces subject line and body copy variations from a natural language prompt and uploaded brand guidelines, content experimentation identifies the best-performing variant among an initial audience sample, and the winning message is deployed to the remaining recipients.
* Maintenance alerts via mobile app (non-marketing journey orchestration): amusement park maintenance staff notify park visitors of rides currently closed due to maintenance.

**Related pages:**

* For step-by-step implementation samples: [Journey use cases library](/help/using/building-journeys/jo-use-cases.md)
* For the full set of intelligent features: [Work with AI](/help/using/start/ai-features.md)
* For the essentials when new to Journey Optimizer: [What is Journey Optimizer](/help/using/start/get-started.md)
* To configure email, mobile, or push channels before sending: [Get started with channel configuration](/help/using/configuration/get-started-configuration.md)
* To warm up a new IP address for email sending: [Get started with IP warmup](/help/using/configuration/ip-warmup-gs.md)
* To set up roles, permissions, and access control: [Get started with access control](/help/using/administration/permissions-overview.md)
* To work across multiple environments or regions: [Work with sandboxes](/help/using/administration/sandboxes.md)
* To start with an event-triggered journey: [Get started with journeys](/help/using/building-journeys/journey-gs.md)
* To react to in-app behavior: [Get started with In-app](/help/using/in-app/get-started-in-app.md)
* To send order, shipping, or appointment confirmations: [Work with API-triggered campaigns](/help/using/campaigns/api-triggered-campaigns.md)
* To re-engage inactive or lapsing customers: [Get started with profiles & audiences](/help/using/audience/get-started-profiles.md)
* To notify customers of an outage or service update, or to check how many profiles match an audience: [About audiences](/help/using/audience/about-audiences.md)
* To test a journey with real data before activating it: [Test your journey with dry run](/help/using/building-journeys/journey-dry-run.md)
* To pause a live journey to make edits without stopping in-flight profiles: [Pause and resume a journey](/help/using/building-journeys/journey-pause.md)
* To build or optimize a journey from a natural-language prompt: [Coworker for journeys](/help/using/building-journeys/journeys-coworker-skills.md)
* To send a newsletter or promotion to a segment: [Get started with campaigns](/help/using/campaigns/get-started-with-campaigns.md)
* To launch a product with an A/B test: [Get started with content experimentation](/help/using/content-management/experiment-accelerator-gs.md)
* To design a multi-step campaign with branching logic or coordinate messaging across many channels at scale: [Get started with orchestrated campaigns](/help/using/orchestrated/gs-orchestrated-campaigns.md)
* To target profiles that changed since the last orchestrated campaign run: [Build queries in orchestrated campaigns](/help/using/orchestrated/build-query.md)
* To send each message at the best time for each customer: [Send-time optimization](/help/using/building-journeys/send-time-optimization.md)
* To show the best offer for each customer: [Get started with offer decisioning](/help/using/offers/get-started/starting-offer-decisioning.md)
* To rank offers using a formula: [Ranking formulas](/help/using/experience-decisioning/ranking/ranking-formulas.md)
* To use external product or CRM data to personalize offers: [Use dataset lookup in decisioning](/help/using/experience-decisioning/context-data.md)
* To automatically rank and personalize offers: [AI models for decisioning](/help/using/experience-decisioning/ranking/ai-models.md)
* To tailor message content with profile data: [Personalize your content](/help/using/personalization/personalize.md)
* To generate copy, images, and message variations: [AI content generation](/help/using/content-management/gs-generative.md)
* To convert a design image into an editable email template: [Convert an image to an email template](/help/using/content-management/image-to-html.md)
* To control which parts of an email template a team can edit: [Lock content in email templates](/help/using/content-management/content-locking.md)
* To deliver always-on contextual content: [Get started with content cards](/help/using/content-card/get-started-content-card.md)
* To deliver personalized content via API to any app or surface: [Get started with code-based experience](/help/using/code-based/get-started-code-based.md)
* To prevent message fatigue across channels: [Set frequency capping by channel](/help/using/conflict-prioritization/channel-capping.md)
* To resolve conflicting or competing messages: [Identify potential conflicts](/help/using/conflict-prioritization/conflicts.md)
* To decide which journey takes priority: [Use formulas to rank journeys](/help/using/conflict-prioritization/journey-ranking-formulas.md)
* To respect quiet hours and consent: [Set quiet hours](/help/using/conflict-prioritization/quiet-hours.md)
* To enforce consent policies and data usage labels across channels: [Get started with privacy](/help/using/privacy/get-started-privacy.md)
* To get alerted when a journey has high error or discard rates: [Set up journey alerts](/help/using/reports/alerts.md)
* To monitor the health and latency of custom actions in journeys: [Use custom actions](/help/using/building-journeys/using-custom-actions.md)
* To send email newsletters, promotions, or transactional messages: [Get started with email](/help/using/email/get-started-email.md)
* To send mobile push notifications: [Get started with push notifications](/help/using/push/get-started-push.md)
* To send SMS, MMS, or RCS text messages: [Get started with SMS/MMS/RCS](/help/using/mobile/get-started-mobile.md)
* To send WhatsApp messages via Meta Cloud API: [Get started with WhatsApp](/help/using/whatsapp/get-started-whatsapp.md)
* To deliver personalized web page content: [Get started with web channel](/help/using/web/get-started-web.md)
* To send physical mail pieces triggered from a journey: [Get started with direct mail](/help/using/direct-mail/get-started-direct-mail.md)
* To see performance metrics for a live journey or campaign: [Live reports](/help/using/reports/live-report.md)
* To report on full campaign or journey performance after it ends: [Get started with reporting](/help/using/reports/gs-reports.md)
* For a detailed comparison of journeys and campaigns with a decision tree and feature tables: [Journeys vs Campaigns: choose the right approach](/help/using/start/journeys-vs-campaigns.md)
* To pick between unitary event, read audience, audience qualification, and business event journeys: [Journey types: choose the right one](/help/using/building-journeys/journey-types-selection.md)
* To clarify an unfamiliar term behind a capability: [Journey Optimizer key terminology](/help/using/start/terminology.md)

**Personas:**

* **marketer:** Can find the goal that matches a need, then follow the link to start with the recommended capability, such as Event-triggered journey, Scheduled campaign, Decisioning or Content experimentation. Can follow a starter flow to welcome new customers, recover abandoned carts, send transactional messages, launch a campaign with content testing, or personalize offers per customer. The page states that the abandoned cart or browse journey must include a condition to exit profiles who complete the purchase before the wait period ends. Where: "Starter flows".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Find the goal that matches your need, then follow the link to start with the recommended capability.
* **Previous:** If you are new to Journey Optimizer, for the essentials: [What is Journey Optimizer](/help/using/start/get-started.md); If your goal maps to a term you are unfamiliar with, to clarify the concepts behind each capability: [Journey Optimizer key terminology](/help/using/start/terminology.md)
* **Next:** For a detailed comparison of journeys and campaigns, with a decision tree and feature tables: Journeys vs Campaigns: [choose the right approach](/help/using/start/journeys-vs-campaigns.md); For step-by-step implementation samples: [Journey use cases library](/help/using/building-journeys/jo-use-cases.md)

+++

<!-- ai-section-version: 1 | source-hash: bae1f8a4 -->
