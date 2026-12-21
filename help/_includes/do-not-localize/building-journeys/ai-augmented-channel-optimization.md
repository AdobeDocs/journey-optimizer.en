---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Channel optimization lets you add multiple outbound channels (Email, Push, Mobile message) to a single journey or campaign action and have Journey Optimizer automatically select the best one for each customer at send time, using manual ranking, profile preferences, or AI-powered propensity scores.

**Intents:**

* Use channel optimization in a journey or a campaign.
* Set the channel optimization method in the Channel optimization section: Manual priority, Customer profile attribute, or AI optimized.
* Set the fallback channel order for the manual ranking and customer preference methods by dragging and dropping the channels into the desired order.
* Understand how Journey Optimizer selects one channel for each customer at send time: it ranks the channels with the method you chose, checks the top-ranked channel, and falls back to the next one if it is not available.
* Understand when a channel is considered unavailable and which channel Journey Optimizer falls back to in each mode.
* Check the guardrails and limitations of channel optimization, such as supported channels, quiet hours, Send-Time Optimization and reaction events.

**Glossary:**

* **Channel optimization** *(product-specific)*: Instead of choosing one channel upfront or messaging customers across all channels at once, the system picks the highest-ranked channel each customer is opted into and falls back gracefully when that channel is unavailable.
* **Manual priority** *(product-specific)*: The default channel optimization mode. You define the preferred channel order directly in the action, and Journey Optimizer delivers through the first channel in your list that the customer is opted into and is not frequency-capped.
* **Customer profile attribute** *(product-specific)*: The mode in which Journey Optimizer reads the customer's declared preferred channel from their profile, using the `preferred` attribute in the Consents and Preferences XDM field group. Supported values are `email`, `push`, and `sms`.
* **AI optimized** *(product-specific)*: The mode in which Journey Optimizer uses a machine learning model that computes a per-channel propensity score for each customer based on their historical engagement (opens, clicks). Scores are stored in the customer's profile and the channel with the highest predicted propensity is selected at send time. When a customer has insufficient engagement history, the system falls back to a randomly available channel.
* **Fallback** *(product-specific)*: Regardless of the optimization mode, Journey Optimizer falls back to the next available channel when the top-ranked channel cannot be used. A channel is considered unavailable when any of the following conditions apply: the customer is not opted into the channel, the channel is not configured in the action, the channel has reached its frequency cap, or the customer's profile preference or AI model score for that channel is not populated. Under the Manual priority and Customer profile attribute modes, fallback follows the marketer's configured channel priority list. Under AI optimized, fallback selects a random available channel.

**Guardrails:**

* **Supported channels:** Only native Email, Push, and Mobile message channels are supported. Other outbound channels such as WhatsApp are not supported. Channel optimization requires the use of Journey Optimizer's native email, push, and mobile messaging capabilities; execution through custom actions is not supported.
* You can add up to three outbound channels (Email, Push, Mobile message) to a single journey action or campaign.
* Only one action per channel type is supported in a single multi-channel action. For example, you cannot add two separate actions for the Email channel with different configurations.
* **AI optimization metric:** The AI model optimizes for engagement (clicks) only. It does not optimize for orders, revenue, or other business metrics. If optimization for orders or revenue is required, a custom model can be trained offline by your data science team and applied via the customer profile attribute feature.
* **Click tracking required for AI ranking:** When using AI model-based ranking, click tracking must be enabled for all configured channels. The model relies on click data to compute propensity scores; if tracking is disabled, the AI ranking mode cannot function correctly.
* **Quiet hours:** When multiple channels are combined in a single action, quiet hours are applied based on channel priority: Mobile messaging takes precedence, followed by Push, then Email. To use different quiet hours settings per channel, create separate journey actions rather than combining channels in a single action. Support for per-channel quiet hours settings is planned for the General Availability release.
* **Send-Time Optimization incompatibility:** Currently Send-Time Optimization and channel optimization cannot be used together; choose one or the other. The UI prevents enabling both features simultaneously on the same action.
* **Reaction events:** Reaction events on the journey canvas currently reference only the first channel in a multi-channel action. Support for selecting any valid reaction event when multiple channels are present is planned for the General Availability release.

**Prerequisites and permissions:**

* Channel optimization is currently available to a limited set of organizations (Limited Availability). To gain access, contact your Adobe representative.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Send-Time Optimization — Acronym: STO
* Canonical name: Experience Data Model — Acronym: XDM
* Canonical name: Mobile message — variants: Mobile messaging, SMS
* Canonical name: Manual priority — variants: Manual ranking
* Canonical name: Customer profile attribute — variants: Customer preference
* Canonical name: AI optimized — variants: AI model-based ranking, AI ranking

**FAQ:**

* **Which channels can I combine with channel optimization?** Only native Email, Push, and Mobile message channels are supported. Other outbound channels such as WhatsApp are not supported, and execution through custom actions is not supported.
* **Which channel optimization method should I use?** Use Manual priority when you have a clear, consistent channel preference and do not need per-profile personalization. Use Customer profile attribute when customers have explicitly stated their preferred communication channel. Use AI optimized to let AI infer the most effective channel for each customer without any manual configuration.
* **How does Journey Optimizer choose the channel for each customer?** At send time, Journey Optimizer ranks the channels of the action for each customer with the method you chose: in the order you set for Manual priority, the customer's preferred channel first and then your order for Customer profile attribute, and the channel with the highest predicted engagement first for AI optimized. It checks the top-ranked channel and sends the message on it if it is available, so each customer receives the message on one channel only.
* **What happens when the top-ranked channel is not available for a customer?** Journey Optimizer falls back to the next available channel. A channel is unavailable when the customer is not opted into it, it is not configured in the action, it has reached its frequency cap, or the customer's profile preference or AI model score for that channel is not populated. With Manual priority and Customer profile attribute, fallback follows your configured channel priority list. With AI optimized, the highest-scoring available channel is selected, and a random available channel is selected when the AI model score for that channel is not populated.
* **What happens if the preferred channel is unavailable with Customer profile attribute selected?** If the preferred channel is unavailable (not configured, not opted-in, or frequency-capped), Journey Optimizer falls back to the next channel in your configured fallback list.
* **Can the AI model optimize for orders or revenue?** No. The AI model optimizes for engagement (clicks) only. If optimization for orders or revenue is required, a custom model can be trained offline by your data science team and applied via the customer profile attribute feature.
* **Can I use Send-Time Optimization and channel optimization together?** No. Currently they cannot be used together, and the UI prevents enabling both features simultaneously on the same action.
* **How are quiet hours applied when multiple channels are combined in a single action?** Quiet hours are applied based on channel priority: Mobile messaging takes precedence, followed by Push, then Email. To use different quiet hours settings per channel, create separate journey actions.

**Related pages:**

* To enable click tracking in email for AI model-based ranking: [Learn how to enable click tracking in email](/help/using/email/message-tracking.md)
* For Send-Time Optimization: [Send-Time Optimization](/help/using/building-journeys/send-time-optimization.md)
* To start a journey with an event: [Event](/help/using/building-journeys/general-events.md)
* To start a journey with a Read Audience activity: [Read Audience](/help/using/building-journeys/read-audience.md)
* To create an Action campaign: [Create an Action campaign](/help/using/campaigns/create-campaign.md)
* To test a journey before publishing it: [testing](/help/using/building-journeys/choose-validation-method.md)
* To publish the journey: [publish the journey](/help/using/building-journeys/publish-journey.md)
* To review and activate a campaign: [review and activate](/help/using/campaigns/review-activate-campaign.md)

**Personas:**

* **marketer:** Can add up to three outbound channels (Email, Push, Mobile message) to a single journey action or campaign. Can set the channel optimization method to Manual priority, Customer profile attribute, or AI optimized in the Channel optimization section. Can set the fallback channel order for the manual ranking and customer preference methods by dragging and dropping the channels. Can select Customer profile attribute so Journey Optimizer reads the `preferred` attribute, with supported values `email`, `push`, and `sms`. The page states that Send-Time Optimization and channel optimization currently cannot be used together. Where: "Use channel optimization in a journey or a campaign".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Start your journey with an Event or a Read Audience activity, or create an Action campaign.
* **Success check:** For a journey, validation is current and passed after selecting Validate in the journey header and resolving any errors.
* **Previous:** To start a journey with an Event activity before adding the Action activity: [Event](/help/using/building-journeys/general-events.md); To create an Action campaign before navigating to its Actions tab: [Create an Action campaign](/help/using/campaigns/create-campaign.md)
* **Next:** When testing is complete and validation is current and passed for the journey: [publish the journey](/help/using/building-journeys/publish-journey.md); For a campaign, to review and activate it after the channel optimization steps: [review and activate](/help/using/campaigns/review-activate-campaign.md)

+++

<!-- ai-section-version: 1 | source-hash: a0e9a42c -->
