---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to manage unsubscriptions from journeys and campaigns, check the push opt-out status of a profile, and implement personalization consent in decision management and in campaigns.

**Intents:**

* Ensure that customers can unsubscribe from future communications when sending messages from journeys or campaigns.
* Verify the push consent status of a profile in Adobe Experience Platform, in the Push Notification Details field group of the Attributes tab of the profile.
* Manually enforce personalization consent for decision scopes used from a decisioning API request or an edge decisioning API request.
* Create an audience with the segment rule builder to filter out the profiles that have not given consent to personalization from your campaigns.
* Add a personalization consent check to an audience by adding a Split activity to a composition workflow.
* Control outgoing messages using suppression and allow lists with the Journey Optimizer Suppression REST API.

**Glossary:**

* **Push token** *(product-specific)*: Push opt-out for mobile apps is handled at the device level. When a user disables notifications on their device, the push token is removed from their profile. The presence of a push token on a profile is the indicator of implicit push consent.
* **`consents.marketing.push.val`:** The attribute from the Consents and Preferences field group to use for compliance use cases requiring explicit push consent tracking. A value of `y` indicates explicit opt-in. A value of `n` indicates explicit opt-out.
* **Consent schema:** In Journey Optimizer, consent is handled by the Experience Platform Consent schema. By default, the value for the consent field is empty and treated as consent to receive your communications. You can modify this default value while onboarding to one of the possible choice values, or use consent policies to override the default logic.
* **Non-personalized fallback offer** *(product-specific)*: A fallback offer that does not include personalized content, assigned to the decision to enforce personalization consent in decision management.
* **`profile.consents.personalize.content.val`:** The personalization consent attribute selected in the Attribute split of a Split activity. The value `n` signifies that users do not consent to the use of their data for personalization.
* **Path 1:** In the Split activity of a composition workflow that adds a personalization consent check, Path 1 will be the non-personalized audience.
* **Other profiles:** In the Split activity of a composition workflow, when turned on, Other profiles includes all other profiles that did not have a choice value of `n`.

**Guardrails:**

* Personalization preferences are not automatically implemented in decision scopes used from a decisioning API request or an edge decisioning API request. In this case, you need to manually enforce personalization consent.
* Decision scopes used in Journey Optimizer authored channels satisfy the personalization consent requirement from the journey or campaign they belong to.
* Consent for having profile data used in data modeling is not supported yet in Journey Optimizer.
* The personalization editor itself does not perform any consent checks or enforcement, as it is not involved in the delivery of messages.
* The Journey Optimizer campaign object itself does not perform any additional consent policy enforcement checks at this time.
* If you create an audience that has not given consent for personalization and you then select this audience in a campaign, the personalization tools remain available. It is up to your marketing users to understand that they should not use personalization tools with an audience that should not receive personalization.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Experience Platform
* Canonical name: Object level access control — Acronym: OLAC

**FAQ:**

* **Do push notifications require opt-out management on my side?** No. Push notifications do not require any action on your side, as recipients can unsubscribe through their devices themselves, for example when using your app, or through the notification settings of the mobile operating system.
* **What happens to profiles once they unsubscribe?** Once unsubscribed, the profiles are automatically removed from the audience of future marketing messages.
* **How do I know whether a profile has opted out of push notifications?** If a push token is present in the Push Notification Details field group, the profile has implicitly consented to receive push notifications. If no token is found, the user has opted out at the device level.
* **How is the consent policy enforced in Journey Optimizer campaigns?** You can include consent policy definitions as part of the audience creation so that the audience selected for the campaign has already filtered out profiles that do not match the consent criteria. Journey Optimizer also performs a general consent check at the channel level to ensure that profiles have opted in to receive marketing communications on the corresponding channel.
* **What offer does a profile receive when personalization consent is enforced in a decision?** If the user has consented for personalization, the decision scope determines the best offer for that profile. If the user has not consented, the profile is not eligible for any of the offers in the evaluation criteria and receives the non-personalized fallback offer.
* **How can I restrict which fields can be used for personalization?** The use of right-based access control labels allows you to restrict which fields can be used for personalization. The message preview and the email rendering service mask the fields identified with sensitive information.

**Related pages:**

* To manage opt-out in email: [Email opt-out management](/help/using/email/email-opt-out.md)
* To manage opt-out in mobile messages: [Mobile opt-out management](/help/using/mobile/mobile-opt-out.md)
* To override the default consent logic: [consent policies](/help/using/action/consent.md)
* To create a decision, add decision scopes, assign the fallback offer, and review and save the decision: [decision](/help/using/offers/offer-activities/create-offer-activities.md)
* For decisioning API requests: [decisioning](/help/using/offers/api-reference/offer-delivery-api/decisioning-api.md)
* For edge decisioning API requests: [edge decisioning](/help/using/offers/api-reference/offer-delivery-api/edge-decisioning-api.md)
* To create an audience that targets or excludes users based on personalization consent: [Adobe Experience Platform audience](/help/using/audience/about-audiences.md)
* To create a fallback offer that does not include personalized content: [fallback offer](/help/using/offers/offer-library/creating-fallback-offers.md)
* For data modeling: [data modeling](/help/using/offers/ranking/ai-models.md)
* For the personalization editor: [personalization editor](/help/using/personalization/personalization-build-expressions.md)
* For the message preview that masks sensitive fields: [message preview](/help/using/content-management/preview.md)
* For the email rendering service that masks sensitive fields: [email rendering service](/help/using/content-management/rendering.md)
* To learn more about OLAC: [Object level access control](/help/using/administration/object-based-access.md)
* To create a composition workflow: [Learn more about creating a composition workflow](/help/using/audience/get-started-audience-orchestration.md)

**Personas:**

* **marketer:** Can create an audience with the segment rule builder to filter out the profiles that have not given consent to personalization from campaigns. Can add a Split activity to a composition workflow, select Attribute split and the `profile.consents.personalize.content.val` attribute, with Path 1 as the non-personalized audience. Can assign a non-personalized fallback offer to a decision to enforce personalization consent in decision management. The page states that personalization tools remain available in a campaign that uses an audience that has not given consent for personalization. Where: "Implement personalization consent".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Create an audience using the Compose Audience option.
* **Success check:** One audience will be saved into Adobe Experience Platform for each path.

+++

<!-- ai-section-version: 1 | source-hash: c9aa7619 -->
