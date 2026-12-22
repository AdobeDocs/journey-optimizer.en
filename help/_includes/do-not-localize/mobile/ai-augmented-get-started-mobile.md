---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to get started with mobile messaging in Journey Optimizer to create, personalize, and send SMS, MMS, and RCS messages in journeys and campaigns, including provider support, configuration requirements, and RCS prerequisites.

**Intents:**

* Send mobile messages to customers across SMS, MMS, and RCS, and create, personalize, and preview the content from a single SMS/MMS/RCS editor.
* In a journey, add an Action activity with the Mobile message channel selected, define basic settings, then compose the content in the Mobile message Actions pane on the right.
* In a campaign, create a campaign, select Mobile message as the action, define basic settings, then edit the message content.
* Identify the use cases where SMS, MMS, and RCS work best, and the situations in which to consider another channel.
* Review the configuration requirements before sending Mobile messages, and the prerequisites required to use RCS in Journey Optimizer.
* Track campaign and journey performance with dedicated campaign reports and journey reports.

**Glossary:**

* **SMS (Short Message Service):** Text-only messages, supported across all mobile devices.
* **MMS (Multimedia Message Service):** Messages enriched with images, videos, audio clips, and GIFs, plus text.
* **RCS (Rich Communication Services):** Branded, interactive content delivered directly in the customer's native messaging app, with no additional app download required. RCS messages arrive from a branded, verified sender.
* **SMS/MMS/RCS editor** *(product-specific)*: The single editor of Journey Optimizer where you create, personalize, and preview SMS, MMS, and RCS content.
* **URL shortening** *(product-specific)*: Adds shortened, trackable URLs to Mobile messages to monitor engagement.
* **Opt-out management** *(product-specific)*: Built-in handling of standard opt-out keywords (STOP, QUIT, CANCEL, etc.) for Sinch and Infobip.

**Guardrails:**

* SMS messages are text-only messages of up to 160 characters.
* MMS messages support up to 1,600 characters of text.
* RCS Rich Media (Single) message types support up to 3,072 characters.
* Basic RCS message types are limited to 160 characters, matching the standard SMS limit.
* The native RCS designer in Journey Optimizer is not available when using third-party SMS providers such as Twilio or Infobip. For RCS, Twilio, Infobip, and other providers must use a custom provider integration.
* Recipients whose devices do not support RCS will not receive the message unless SMS fallback is available.
* RCS delivery is supported on Android and iOS devices. Carrier and regional availability varies, and RCS is not universally available globally.

**Prerequisites and permissions:**

* Before sending Mobile messages, you must choose an SMS provider: Sinch, Twilio, Infobip, or a custom provider.
* Before sending Mobile messages, you must set up API credentials: integrate your provider's API tokens and service IDs with Journey Optimizer.
* Before sending Mobile messages, you must create channel configurations: SMS configurations for marketing and transactional messages.
* Subdomain configuration is required only if you plan to use URL shortening in your Mobile messages.
* The configuration steps before sending Mobile messages are typically performed by a System Administrator.
* To use RCS, an administrator must configure API credentials for the Sinch RCS vendor (Project ID, App ID, and API Token).
* To use RCS, an administrator must create a Mobile message channel configuration with an RCS-enabled credential selected, so messages are delivered as RCS rather than SMS.
* Native RCS authoring requires Sinch RCS (Adobe resell or direct).

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Mobile message — variants: SMS, mobile messaging
* Canonical name: Short Message Service — Acronym: SMS
* Canonical name: Multimedia Message Service — Acronym: MMS
* Canonical name: Rich Communication Services — Acronym: RCS
* Canonical name: SMS fallback — variants: Fallback SMS

**FAQ:**

* **What should I check the first time I create mobile messages?** Make sure the Mobile message channel has been configured.
* **Which providers can Journey Optimizer connect with for Mobile messages?** Sinch, Twilio, Infobip, or any custom provider via API integration.
* **Is native RCS messaging available with Twilio or Infobip?** No. The native RCS designer in Journey Optimizer is not available when using third-party SMS providers such as Twilio or Infobip. RCS messages can, however, be sent via a custom provider integration.
* **Is native RCS messaging available for Sinch direct customers?** Yes. Customers using Sinch's Conversational API have access to native RCS authoring, including both Adobe resell and Sinch direct customers.
* **Is RCS available everywhere?** No. RCS is not universally supported across all carriers and regions. Regional availability and carrier support should be researched when planning RCS campaigns.
* **In which situations should I consider another channel than SMS, MMS, and RCS?** When cost is a concern at high sending volumes, since SMS and MMS are billed per message; when the content is long-form or complex and better suited to email; and when recipients have not explicitly opted in, which carries legal and compliance risk in most regions and messaging regulations.

**Examples:**

* Maximum reach and immediacy (no app or internet connection required to receive the message): reaching users without a smartphone app installed.
* Guaranteed visibility (SMS has open rates above 90%): OTP codes, appointment reminders, delivery notifications.
* Rich content via MMS/RCS (images, video, and interactive elements beyond plain text): branded promotions, product catalogs.
* Reach users without app access (works for recipients who have not installed or opened your app): re-engaging lapsed app users, onboarding non-app customers.
* High-urgency CTAs (delivered directly to a device users check frequently): flash sales, fraud alerts, service outage notices.
* Layering with other channels (complements push, email, and in-app messaging): multi-channel journeys with SMS as a fallback channel.

**Best practices:**

* For RCS, SMS fallback is strongly recommended.
* For SMS fallback with RCS, customers without existing SMS volume should purchase SMS and a short code.

**Related pages:**

* To configure the Mobile message channel: [SMS channel configuration overview](/help/using/mobile/mobile-configuration.md)
* To create SMS channel configurations: [Create SMS channel configurations](/help/using/mobile/mobile-configuration-surface.md)
* For MMS limitations: [Learn more about MMS limitations](/help/using/start/guardrails.md)
* To create a journey: [Learn how to create a journey](/help/using/building-journeys/journey-gs.md)
* To add SMS messages to journeys: [Add SMS messages to journeys](/help/using/building-journeys/journey-action.md)
* To create an action campaign: [an action campaign](/help/using/campaigns/campaign-action.md)
* To create an API-triggered campaign: [an API-triggered campaign](/help/using/campaigns/api-triggered-campaigns.md)
* To create an orchestrated campaign: [an orchestrated campaign](/help/using/orchestrated/create-orchestrated-campaign.md)
* To create SMS campaigns: [Create SMS campaigns](/help/using/campaigns/create-campaign.md)
* To configure the Sinch provider, including Sinch RCS API credentials: [Configure Sinch provider](/help/using/mobile/mobile-configuration-sinch.md)
* To configure the Twilio provider: [Configure Twilio provider](/help/using/mobile/mobile-configuration-twilio.md)
* To configure the Infobip provider: [Configure Infobip provider](/help/using/mobile/mobile-configuration-infobip.md)
* To configure a custom provider: [Configure custom SMS provider](/help/using/mobile/mobile-configuration-custom.md)
* To configure subdomains for URL shortening: [Configure SMS subdomains for URL shortening](/help/using/mobile/mobile-subdomains.md)
* For SMS fallback with RCS: [Create an SMS/RCS/MMS message](/help/using/mobile/design-mobile.md)
* To create the message content: [Create SMS/RCS/MMS messages](/help/using/mobile/create-mobile-message.md)
* To preview, test and send messages: [Preview, test and send messages](/help/using/mobile/send-mobile-message.md)
* For personalization: [Personalization in Mobile messages](/help/using/personalization/personalize.md)
* For dynamic content: [Dynamic content](/help/using/personalization/get-started-dynamic-content.md)
* To generate SMS content with AI: [Generate SMS content with AI](/help/using/content-management/generative-text.md)
* For opt-out keywords: [Opt-out management](/help/using/mobile/mobile-opt-out.md)
* For privacy and consent: [Privacy and consent](/help/using/privacy/opt-out.md)
* To track campaign performance: [SMS campaign reports](/help/using/reports/campaign-global-report-cja-sms.md)
* To track journey performance: [SMS journey reports](/help/using/reports/journey-global-report-cja-sms.md)

**Personas:**

* **marketer:** Can send mobile messages across three channels, SMS, MMS, and RCS, and create, personalize, and preview the content from a single SMS/MMS/RCS editor. Can send text-only SMS messages of up to 160 characters, supported across all mobile devices. Can enrich MMS messages with images, videos, audio clips, and GIFs, plus up to 1,600 characters of text. Can add an Action activity with the Mobile message channel selected to a journey, then compose the content in the Mobile message Actions pane. Can create a campaign, select Mobile message as the action, define basic settings, then edit the message content. Where: "Get started with Mobile messages".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** If this is your first time creating mobile messages, make sure the Mobile message channel has been configured.
* **Previous:** Before sending Mobile messages: [Get started with SMS configuration](/help/using/mobile/mobile-configuration.md)

+++

<!-- ai-section-version: 1 | source-hash: 0581bcf8 -->
