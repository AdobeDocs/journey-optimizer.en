---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page gives examples of how to use Journey Optimizer landing pages to have customers subscribe to a service, opt out from communications, and trigger further actions from landing page submissions.

**Intents:**

* Set up an event registration landing page whose form updates a subscription list with the profiles who select the registration checkbox.
* Insert a link with the Landing page link type into an email sent in a journey, to drive traffic to a registration landing page or an opt-out landing page.
* Send the registration email from a journey or from a campaign, then publish the journey or activate the campaign.
* Send a confirmation email to registered recipients through a journey that uses an Audience Qualification activity with the subscription list selected in the Audience field.
* Configure an opt-out landing page that uses the Form component with an Opt-out checkbox set to update Channel (email).
* Check in Experience Platform that a profile's opt-out choice has been updated.
* Use landing page submission information in a journey through a rule-based unitary event based on the AJO Email Tracking Experience Event Schema.

**Glossary:**

* **Subscription list** *(product-specific)*: In the event registration use case, the list created to store the registered users; the users who register are added to it.
* **'Thank you' page** *(product-specific)*: A landing page subpage displayed to recipients once they submit the registration form.
* **Opt-out landing page** *(product-specific)*: A landing page, reached through the unsubscribe link of an email, that includes a button to confirm opting out.
* **Consent Service Dataset** *(product-specific)*: The dataset where the opt-out information is stored. Even if no batches have been added to this dataset, it still contains the opt-in/opt-out information.

**Guardrails:**

* Each subscription list can be used only once on a primary page: do not select the same list for another checkbox or for the additional update of the form button.
* To be able to send a message, make sure the landing page selected in the link is not expired yet.
* Providing the capability to recipients to unsubscribe from receiving communications from a brand is a legal requirement: you must always include an unsubscribe link in every email sent out to recipients.
* Selecting the unsubscribe link in the email only opens the opt-out landing page. The recipient must submit the form by selecting the opt-out button in the landing page to complete the unsubscription and update their profile consent.
* For an opt-out landing page, make sure you reference the confirmation subpage in the primary page's Call to action section of the Form component.
* If the merge method for the default Adobe Experience Platform Profiles merge policy is Dataset Precedence, make sure to enable the AJO Consent Service Dataset and to prioritize it in the merge policy.
* The `interactionType` field of a landing page submission event may not always precisely reflect the specific user action. To determine whether a user has opted out, subscribed, or performed another action, always verify the actual profile attributes (such as consent preferences) or form field values rather than relying solely on the event `interactionType`.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Experience Platform
* Canonical name: AJO Consent Service Dataset — variants: Consent Service Dataset

**FAQ:**

* **How are registered recipients added to the subscription list?** When designing the landing page content, you select the subscription list that you created to update it with the profiles who select the registration checkbox.
* **Can I send the registration email from a campaign instead of a journey?** Yes. Create a campaign and select Email as your action, then design the email and insert the landing page link. Activate the campaign instead of publishing the journey.
* **Can I create the confirmation journey directly from the landing page?** Yes. You can create the journey directly from the landing page by selecting the Create journey button.
* **Does selecting the unsubscribe link opt the recipient out?** No. It only opens the landing page; the recipient must submit the form by selecting the opt-out button.
* **What happens when a recipient checks the opt-out box and submits the form?** The recipient is redirected to the confirmation message screen, and the profile data is updated and will not receive communications from your brand unless subscribed again.
* **How do I check that a profile's opt-out choice has been updated?** In Experience Platform, access the profile by selecting an identity namespace and a corresponding identity value. In the Attributes tab, the value for choice has changed to no.
* **Where is the opt-out information stored?** In the Consent Service Dataset.

**Examples:**

* Event registration: you organize an event next month and launch an event registration campaign. You send an email including a link to a landing page that enables recipients to register for the event, and the users who register are added to the subscription list created for this purpose.
* Confirmation email: a journey with an Audience Qualification activity on the event registration subscription list sends a confirmation email to all the users who registered for the event.
* Landing page submission event: if a user subscribes to a given subscription list, you can leverage that information to send an email recommending other subscription lists to that user.

**Related pages:**

* To invite customers to subscribe to a service: [subscribe to a service](/help/using/landing-pages/subscription-list.md)
* To create the landing page: [Create a landing page](/help/using/landing-pages/create-lp.md)
* To design the landing page content: [landing page content](/help/using/landing-pages/design-lp.md)
* For the rule on using each subscription list once on a primary page: [Define landing page-specific content](/help/using/landing-pages/lp-content.md)
* To build the journey: [journey](/help/using/building-journeys/journey.md)
* To use a campaign instead of a journey: [create a campaign](/help/using/campaigns/create-campaign.md)
* To design the email: [Design the email](/help/using/email/get-started-email-design.md)
* To insert a landing page link into the message: [Insert a link](/help/using/email/message-tracking.md)
* To publish the journey: [Publish the journey](/help/using/building-journeys/publish-journey.md)
* To activate the campaign: [activate the campaign](/help/using/campaigns/review-activate-campaign.md)
* To use the Audience Qualification activity: [Audience Qualification events](/help/using/building-journeys/audience-qualification-events.md)
* To learn about managing recipients' consent and why it is important: [Manage opt-out](/help/using/privacy/opt-out.md)
* For datasets: [Learn more about datasets](/help/using/data/get-started-datasets.md)
* For other opt-out methods: [One-click opt-out](/help/using/email/email-opt-out.md)
* To create the event based on submission information: [rule-based unitary event](/help/using/event/about-creating.md)
* To use the submission event in a journey: [use this event in a journey](/help/using/building-journeys/general-events.md)

**Personas:**

* **marketer:** Can create a subscription list, a landing page with a registration form and a 'thank you' subpage, and publish the landing page. Can insert a link with the Landing page link type into an email to drive traffic to the registration landing page. Can send a confirmation email through a journey that uses an Audience Qualification activity with the subscription list selected in the Audience field. The page states that each subscription list can be used only once on a primary page. Where: "Subscribe to a service".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Create the event registration's subscription list, which will store the registered users.
* **Success check:** All the users who registered for your event will receive the confirmation email.

+++

<!-- ai-section-version: 1 | source-hash: 57e292b7 -->
