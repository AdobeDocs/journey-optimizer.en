---
solution: Journey Optimizer
product: journey optimizer
title: Adobe Journey Optimizer packages and capabilities
description: Understand how Adobe Journey Optimizer is packaged and which capabilities are available based on your base offer, channel add-ons, and advanced capability add-ons, including a reference for legacy Select, Prime, and Ultimate packaging.
feature: Get Started
topic: Content Management
role: Admin, User
level: Beginner
keywords: journey optimizer, package, license, campaigns, journeys, channels, decisioning, outbound, mobile, web, modular, sms, mms, whatsapp, add-ons, select, prime, ultimate, legacy
hide: true
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: bb359667-ec7d-4d4b-8663-5850fc219d32
    internal-label: Administration
subfeature_v2:
  - id: e30b0a1a-b594-47b8-af94-1e3a2be6df11
    internal-label: Get started
role_v2:
  - id: c66ffd68-0f65-42bb-aa23-b4020f12e0bd
    internal-label: Admin
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
---

# Adobe Journey Optimizer packages and capabilities {#ajo-packages}

>[!BEGINSHADEBOX]

**On this page:** Learn how the modular Adobe Journey Optimizer packaging works across base offers, channel add-ons, and the Decisioning add-on, so you can choose the combination that fits your engagement use cases and budget.

>[!ENDSHADEBOX]

[!DNL Adobe Journey Optimizer] uses a modular packaging model. Start with the base offer that matches your primary use case, then add the channels and advanced capabilities you need.

Package availability and included capabilities may vary based on your agreement, selected add-ons, and regional availability. Contact your Adobe representative for details specific to your organization.

>[!TIP]
>
>**Not sure which model you are on?** If you purchased [!DNL Adobe Journey Optimizer] under the modular packaging model, the base offers and add-ons described on this page apply to you. If you see **Select**, **Prime**, or **Ultimate** referenced in your contract, you are on a legacy packaging model — contact your Adobe representative to confirm your current entitlements.

## Quick answers {#quick-answers}

Two questions most people have before reading further. The [full FAQ](#faq) is at the bottom of the page.

+++**Does every base offer include every channel?**

No. [!DNL Adobe Journey Optimizer] uses a modular model: the base offer determines your orchestration capability (Campaigns, Journeys, or both), and channel add-ons determine which messaging surfaces you can engage. You choose the combination that fits your use case and budget.

+++

+++**What is the difference between Campaigns and Journeys?**

**[Campaigns](../campaigns/get-started-with-campaigns.md)** are audience-based and marketer-planned — you define an audience, create a message, and schedule or trigger it as a batch send. They are best for promotional outreach, newsletters, and multi-step audience workflows.

**[Journeys](../building-journeys/journey-gs.md)** are real-time and event-driven — they react to individual customer behavior as it happens and orchestrate 1:1 experiences across touchpoints. They are best for onboarding flows, post-purchase sequences, and real-time triggered messages.

**Campaigns & Journeys** gives you both capabilities in a single license.

+++

## Step 1 — Identify your base offer {#base-offers}

>[!NOTE]
>
>**Evaluating Journey Optimizer?** This step is where you choose the base offer that fits your engagement strategy. **Already a customer?** This is how you confirm which base offer you have and what it does.

Three base offers are available. Each one matches a different way of engaging customers.

| Base offer | Best for | Core behavior |
|-----------|---------|--------------|
| **[Journey Optimizer – Campaigns](../campaigns/get-started-with-campaigns.md)** | Batch, marketer-planned outreach | Audience-based, scheduled orchestration. Single or multi-step campaign workflows for batch engagement and marketer-planned outreach. |
| **[Journey Optimizer – Journeys](../building-journeys/journey-gs.md)** | Real-time customer engagement | Event-driven, 1:1 orchestration. Supports both real-time and scheduled journey delivery. |
| **Journey Optimizer – Campaigns & Journeys** | Customers needing both | Combines audience-based campaign orchestration and real-time journey orchestration. |

>[!IMPORTANT]
>
>**Storage entitlements differ by package.** Your Total Data Volume entitlement depends on your base offer: **Campaigns** customers receive **15 KB** per addressable profile, while **Journeys** and **Campaigns & Journeys** customers receive **75 KB** per addressable profile. Factor this in when selecting or confirming your package.

### Campaigns vs Journeys — what's the difference? {#campaigns-vs-journeys}

| | Journey Optimizer – Campaigns | Journey Optimizer – Journeys | Journey Optimizer – Campaigns & Journeys |
|--|:-----------------------------:|:----------------------------:|:----------------------------------------:|
| [Audience-based batch orchestration](../campaigns/get-started-with-campaigns.md) | ✓ | Limited<sup>1</sup> | ✓ |
| [Real-time event-driven orchestration](../building-journeys/journey-gs.md) | — | ✓ | ✓ |
| Transactional messaging (email, push, mobile messages) | ✓ | ✓ | ✓ |
| [Channel add-ons available](#channel-addons) | ✓ | ✓ | ✓ |
| [Decisioning add-on available](#decisioning-addon) | ✓ | ✓ | ✓ |

<sup>1</sup> In **Journey Optimizer – Journeys**, audience-based orchestration is supported only within journey use cases, not as standalone batch campaigns.

## Step 2 — Add the channels you need {#channel-addons}

Channels are not bundled into the base offer. Select the channel add-on or add-on bundle that fits your engagement strategy.

>[!BEGINTABS]

>[!TAB ✉️ Outbound Delivery]

Reach audiences through outbound messaging channels.

**Includes:** [email](../email/get-started-email.md), [push notifications](../push/get-started-push.md), [direct mail](../direct-mail/get-started-direct-mail.md)

**Typical use cases:** promotional emails, transactional push alerts, physical mail campaigns

**Supported surfaces:** inbox, mobile device lock screen / notification tray, postal address

Includes Deliverability Fundamentals for IP warming support on new instances. For ongoing monitoring and consultant-led support, three **Deliverability Packages** (Essentials, Enhanced, and Plus) are available as separate add-ons. [Learn about deliverability](../reports/deliverability.md)

>[!TAB 📱 Mobile]

Engage app users with in-session and persistent mobile experiences.

**Includes:** [in-app messaging](../in-app/get-started-in-app.md), [push notifications](../push/get-started-push.md), [content cards](../../rp_landing_pages/content-card-landing-page.md), [code-based channels](../code-based/get-started-code-based.md) for mobile surfaces

**Typical use cases:** onboarding flows, feature announcements, loyalty nudges, real-time in-app offers

**Supported surfaces:** mobile app screens, notification tray, persistent content slots, custom app surfaces via SDK

>[!TAB 🌐 Web]

Personalize web experiences without deploying code.

**Includes:** [web channel](../web/get-started-web.md) (visual and non-visual editor), [code-based channels](../code-based/get-started-code-based.md) for web surfaces

**Typical use cases:** homepage banners, landing page personalization, A/B testing, headless web personalization via API

**Supported surfaces:** browser pages, single-page apps (SPA), headless web endpoints

>[!TAB 📦 All Channels]

The **All Channels** add-on bundles Outbound Delivery + Mobile + Web in a single purchase.

**Includes:** every channel from the three individual add-ons — [email](../email/get-started-email.md), [push notifications](../push/get-started-push.md), [direct mail](../direct-mail/get-started-direct-mail.md), [in-app messaging](../in-app/get-started-in-app.md), [content cards](../../rp_landing_pages/content-card-landing-page.md), [web channel](../web/get-started-web.md), and [code-based channels](../code-based/get-started-code-based.md)

**Typical use cases:** coordinated omnichannel programs that span outbound, mobile app, and web — for example, a campaign that follows up an email with an in-app message and a personalized web banner

**Supported surfaces:** all surfaces from the Outbound Delivery, Mobile, and Web add-ons

>[!NOTE]
>
>The **All Channels** bundle is typically more cost-effective than licensing Outbound Delivery, Mobile, and Web separately. If you expect to use all three, ask your Adobe representative to compare bundle pricing against individual add-ons.

>[!ENDTABS]

### Additional channels {#additional-channels}

Some channels are not tied to a single channel add-on. Their availability depends on your licensed configuration, agreement, and — for partner channels — a third-party business account.

**📲 Mobile messages** — Send text and multimedia messages to mobile phone numbers. Transactional SMS (real-time, event-triggered) is supported with every base offer; broader marketing use of Mobile messages depends on your licensed configuration. [Learn how to send mobile messages](../mobile/get-started-mobile.md)

**💬 WhatsApp** — Send messages through WhatsApp Business. Requires a WhatsApp Business account, and availability depends on your agreement and licensed configuration. [Learn how to use WhatsApp](../whatsapp/get-started-whatsapp.md)

>[!NOTE]
>
>Confirm Mobile messages and WhatsApp availability for your organization with your Adobe representative — these channels are not part of the standard Outbound Delivery, Mobile, or Web add-ons.

## Step 3 — Add advanced capabilities {#advanced-addons}

### Decisioning {#decisioning-addon}

The **Decisioning** add-on enables you to define, manage, and deliver the best offer, action, or experience for each profile in real time, across any channel.

**What it unlocks:**
- Real-time offer selection using eligibility rules, ranking logic, and constraints
- AI-powered ranking models to optimize offer performance automatically
- Decisioning policies usable in journeys, campaigns, and code-based experiences

**Available on:** all three base offers, subject to your license agreement. [Learn how to use decisioning](../experience-decisioning/gs-experience-decisioning.md) | [Learn about AI models](../offers/ranking/ai-models.md)

## Compare at a glance {#comparison-matrix}

Capabilities are split into two tables so each stays easy to scan: orchestration capabilities are determined by your **base offer**, while channels and advanced capabilities are unlocked by **add-ons**.

### Orchestration capabilities {#orchestration-capabilities}

Determined by your base offer.

| Capability | Campaigns | Journeys | Campaigns & Journeys |
|-----------|:---------:|:--------:|:--------------------:|
| Transactional messaging ([email](../email/get-started-email.md), [push](../push/get-started-push.md), [mobile message](../mobile/get-started-mobile.md)) | ✓ | ✓ | ✓ |
| [Batch campaigns](../campaigns/get-started-with-campaigns.md) | ✓ | — | ✓ |
| [Orchestrated campaigns](../orchestrated/gs-orchestrated-campaigns.md) _(email, mobile messages, push, direct mail, LINE, custom channels only)_ | ✓ | — | ✓ |
| [Automated journeys](../building-journeys/journey-gs.md) | — | ✓ | ✓ |
| [Real-time event triggers](../event/about-events.md) | — | ✓ | ✓ |

### Channels and advanced capabilities {#channel-capabilities}

Most channels are available on all three base offers and require the listed add-on. A few — such as Mobile messages and WhatsApp — depend on your licensed configuration.

| Capability | Availability | Add-on required |
|-----------|-------------|----------------|
| [Email](../email/get-started-email.md) | All base offers | Outbound Delivery |
| [Push notifications](../push/get-started-push.md) | All base offers | Outbound Delivery |
| [Direct mail](../direct-mail/get-started-direct-mail.md) | All base offers | Outbound Delivery |
| [Mobile messages](../mobile/get-started-mobile.md) | Based on your licensed configuration | Based on your licensed configuration |
| [In-app messaging](../in-app/get-started-in-app.md) | All base offers | Mobile |
| [Content cards](../../rp_landing_pages/content-card-landing-page.md) | All base offers | Mobile |
| [Web channel](../web/get-started-web.md) | All base offers | Web |
| [Code-based experiences](../code-based/get-started-code-based.md) | All base offers | Mobile or Web |
| [WhatsApp](../whatsapp/get-started-whatsapp.md) | Based on your licensed configuration | WhatsApp |
| [Decisioning](../experience-decisioning/gs-experience-decisioning.md) | Depends on license | Decisioning |
| [AI-powered ranking](../offers/ranking/ai-models.md) | Depends on license | Decisioning |

>[!NOTE]
>
>**Transactional messaging vs. channel add-ons.** Basic transactional messaging (event-triggered email, push, and mobile message) is included with every base offer. The **Outbound Delivery**, **Mobile**, and **Web** add-ons unlock full marketing and campaign use of those channels, along with the additional surfaces listed above.

## Frequently asked questions {#faq}

+++**Which channels are supported in Orchestrated campaigns?**

[Orchestrated campaigns](../orchestrated/gs-orchestrated-campaigns.md) (multi-step audience workflows using the Campaign Orchestration feature) support **email, mobile messages, push notifications, direct mail, LINE, and custom channels** only. Web, in-app, code-based, and content card channels are not supported in orchestrated campaign workflows. For the full list of channels by journey and campaign type, refer to [Channels in journeys & campaigns](../channels/gs-channels.md#channels).

+++

+++**Is Decisioning included in every configuration?**

No. Decisioning is a distinct advanced capability add-on and is not included in any base offer by default. Contact your Adobe representative to add Decisioning to your configuration.

+++

+++**I have heard of Select, Prime, or Ultimate. Are those still the current packaging model?**

[!DNL Adobe Journey Optimizer] is now offered through a modular packaging model built around base offers (Campaigns, Journeys, Campaigns & Journeys) and add-ons. If you are an existing customer using Select, Prime, or Ultimate terminology, see [Legacy packaging](#legacy-packaging) below for a capability reference, or contact your Adobe representative to confirm your current entitlements.

+++

## Legacy packaging — Select, Prime, and Ultimate {#legacy-packaging}

The sections above describe the current modular packaging model. If your agreement still uses the **Select**, **Prime**, or **Ultimate** terminology, expand the reference below to see what each legacy package includes. To move to the modular model, contact your Adobe representative.

+++**Show legacy packaging reference**

**Package summaries**

**Select** — Best suited for organizations getting started with batch and transactional messaging:

- Scheduled batch campaigns and transactional messaging
- Core campaign and journey execution
- Email, mobile, push, and custom action channel foundations
- Standard orchestration guardrails

**Prime** — Includes everything in Select, plus real-time orchestration and inbound channels:

- Real-time, event-triggered journey orchestration
- Inbound channels: web, in-app messaging, code-based experiences, content cards, and direct mail
- Advanced audience segmentation and targeting

**Ultimate** — Includes everything in Prime, plus decisioning and advanced optimization:

- Real-time offer decisioning and personalization
- AI-powered ranking and optimization models
- Advanced reporting and experimentation capabilities

**Legacy capability matrix**

| Capability | What you can do | Select | Prime | Ultimate | Learn more |
|-----------|----------------|:------:|:-----:|:--------:|-----------|
| **Email** | Design and send personalized email messages | ✓ | ✓ | ✓ | [Learn how to send email](../email/get-started-email.md) |
| **Mobile messages** | Send text and multimedia messages | ✓ | ✓ | ✓ | [Learn how to send mobile messages](../mobile/get-started-mobile.md) |
| **Push notifications** | Send mobile push alerts | ✓ | ✓ | ✓ | [Learn how to send push notifications](../push/get-started-push.md) |
| **Batch campaigns** | Schedule messages to an audience | ✓ | ✓ | ✓ | [Learn how to create campaigns](../campaigns/get-started-with-campaigns.md) |
| **Automated journeys** | Design event-triggered customer journeys | ✓ | ✓ | ✓ | [Learn how to build journeys](../building-journeys/journey-gs.md) |
| **Real-time journey triggers** | React to customer behavior as it happens | — | ✓ | ✓ | [Learn about journey events](../event/about-events.md) |
| **In-app messaging** | Display messages inside your mobile app | — | ✓ | ✓ | [Learn how to use in-app messaging](../in-app/get-started-in-app.md) |
| **Web channel** | Personalize web pages in real time | — | ✓ | ✓ | [Learn how to use the web channel](../web/get-started-web.md) |
| **Code-based experiences** | Personalize any surface via API or SDK | — | ✓ | ✓ | [Learn how to use code-based experiences](../code-based/get-started-code-based.md) |
| **Content cards** | Deliver persistent, non-intrusive in-product messages | — | ✓ | ✓ | [Learn how to use content cards](../../rp_landing_pages/content-card-landing-page.md) |
| **Direct mail** | Create and send physical mail pieces | — | Available with Prime and above | ✓ | [Learn how to use direct mail](../direct-mail/get-started-direct-mail.md) |
| **Decisioning** | Select the best offer for each customer in real time | — | — | ✓ | [Learn how to use decisioning](../experience-decisioning/gs-experience-decisioning.md) |
| **AI-powered ranking** | Optimize offer and content selection using machine learning | — | — | ✓ | [Learn about AI models](../offers/ranking/ai-models.md) |
| **WhatsApp** | Send messages via WhatsApp Business | Depends on your license and channel configuration | Depends on your license and channel configuration | Depends on your license and channel configuration | [Learn how to use WhatsApp](../whatsapp/get-started-whatsapp.md) |

+++

## Next steps {#next-steps}

Now that you understand how [!DNL Adobe Journey Optimizer] is packaged, here is where to go next:

- **Get started with the product** — Set up your environment and learn the core concepts. [Get started with Journey Optimizer](get-started.md)
- **Plan your implementation** — Follow the structured onboarding path for your project. [Onboarding project guide](onboarding-hub.md)
- **Check feature availability** — See which features are live, their lifecycle status (GA / LA / Beta), and when they shipped. [Feature availability](ajo-features-availability.md)
- **Find the right use case** — Map your engagement goals to the capabilities that support them. [Use case guide](ajo-use-case-guide.md)
- **Configure your channels** — Once you know which add-ons you have, set up the channels you need: [email](../email/get-started-email.md), [push notifications](../push/get-started-push.md), [Mobile messages](../mobile/get-started-mobile.md), [in-app messaging](../in-app/get-started-in-app.md), [content cards](../../rp_landing_pages/content-card-landing-page.md), [the web channel](../web/get-started-web.md), and [code-based experiences](../code-based/get-started-code-based.md).

{{$include /help/_includes/do-not-localize/start/ai-augmented-ajo-packages.md}}
