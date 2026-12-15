---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Before sending SMS, MMS or RCS, you configure your Adobe Journey Optimizer environment: integrate the provider settings, create a webhook, and create a Mobile configuration.

**Intents:**

* Integrate the settings of a provider (Infobip, Sinch, Twilio or a custom provider) with Journey Optimizer.
* Create a webhook as part of the Mobile channel configuration.
* Create a Mobile configuration.
* Configure an additional messaging provider using the custom provider configuration.
* View SMS usage metrics to reconcile MO and MT volume with vendor billing, if you purchase SMS through Adobe Journey Optimizer.

**Glossary:**

* **Custom provider configuration** *(product-specific)*: lets you configure additional messaging providers beyond the supported providers Sinch, Twilio and Infobip.

**Prerequisites and permissions:**

* The configuration steps must be performed by an Adobe Journey Optimizer System Administrator.
* Prior to Mobile channel configuration, you must create an account with one of the providers (Sinch, Twilio or Infobip) to get your API Token and Service ID, which you need to configure the connection between Adobe Journey Optimizer and the applicable provider.
* To access and edit SMS subdomains, you must have the Manage SMS Subdomains permission on the production sandbox.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Mobile message — variants: SMS, Mobile messaging

**FAQ:**

* **Which providers does Adobe Journey Optimizer integrate with for Mobile messaging?** Supported providers for Mobile messaging and MMS are Sinch, Twilio and Infobip. You can configure additional messaging providers using the custom provider configuration.
* **What do I need from my provider before configuring the Mobile channel?** An account with one of the providers, to get your API Token and Service ID, which you need to configure the connection between Adobe Journey Optimizer and the applicable provider.
* **Who must perform the configuration steps?** An Adobe Journey Optimizer System Administrator.
* **Who do I contact for issues with the mobile messaging services?** Contact your provider. Your use of Mobile messaging and MMS services is subject to additional terms and conditions from the applicable provider, and Adobe does not control, and is not responsible for, third-party products.
* **Which permission is needed to access and edit SMS subdomains?** The Manage SMS Subdomains permission on the production sandbox.

**Related pages:**

* To integrate Infobip settings with Journey Optimizer: [Infobip](/help/using/mobile/mobile-configuration-infobip.md)
* To integrate Sinch settings with Journey Optimizer: [Sinch](/help/using/mobile/mobile-configuration-sinch.md)
* To integrate Twilio settings with Journey Optimizer: [Twilio](/help/using/mobile/mobile-configuration-twilio.md)
* To configure additional messaging providers: [Custom provider](/help/using/mobile/mobile-configuration-custom.md)
* To create the webhook: [Create Webhook](/help/using/mobile/mobile-webhook.md)
* To create the Mobile configuration: [Create a Mobile configuration](/help/using/mobile/mobile-configuration-surface.md)
* To reconcile MO and MT volume with vendor billing: [view SMS usage metrics](/help/using/mobile/sms-usage-report.md)
* For the System Administrator role: [System Administrator](/help/using/start/path/administrator.md)
* For more about permissions: [Permission levels](/help/using/administration/high-low-permissions.md)

**Personas:**

* **admin:** Can integrate the provider settings of Infobip, Sinch, Twilio or a custom provider with Journey Optimizer, then create a webhook and a Mobile configuration. The page states that prior to Mobile channel configuration, you must create an account with Sinch, Twilio or Infobip to get your API Token and Service ID. The page states that to access and edit SMS subdomains, you must have the Manage SMS Subdomains permission on the production sandbox. Where: "Prerequisites".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Integrate the provider settings with Journey Optimizer.
* **Next:** After you integrate the provider settings with Journey Optimizer: [Create Webhook](/help/using/mobile/mobile-webhook.md); After you create the webhook: [Create a Mobile configuration](/help/using/mobile/mobile-configuration-surface.md)

+++

<!-- ai-section-version: 1 | source-hash: 3efed7fd -->
