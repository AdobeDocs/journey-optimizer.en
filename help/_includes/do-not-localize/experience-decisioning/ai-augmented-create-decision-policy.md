---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to add a decision policy to your content in a campaign or journey, configure the items to return and the selection strategy to use, add fallback offers, review and save the policy, and assign a placement for emails.

**Intents:**

* Add a decision policy to the content of a Code-based Experience, Email, Mobile message, Push notification, Custom channel or Direct Mail message.
* Provide a name for a decision policy and select a catalog.
* Set up a strategy sequence with selection strategies and decision items, and arrange or combine selection strategies to control their evaluation order.
* Add fallback offers to display if none of the decision items or selection strategies are qualified.
* Review, save, edit or delete a decision policy.
* Assign a placement to the email component associated with a decision policy.

**Glossary:**

* **Decision policy** *(product-specific)*: Added to your content in a campaign or journey to present the best dynamic offer and experience to your customers, with the items to return and the selection strategy to use.
* **Strategy sequence** *(product-specific)*: The section of the decision policy configuration where you select the decision items and set up the selection strategies to present with the decision policy. The first object added to the sequence is evaluated first, and so on.
* **Selection strategy** *(product-specific)*: Leverages collections associated with eligibility constraints and ranking methods to determine the items to be shown. You can select one or multiple existing selection strategies, or create a new one with the Create selection strategy button.
* **Decision item (in a strategy sequence)** *(product-specific)*: A single decision item selected without having to run through a selection strategy. Any eligibility constraints set for the item apply.
* **Group of selection strategies** *(product-specific)*: Selection strategies combined so they are evaluated together and not separately. Strategies combined within the same group have the same priority.
* **Fallback offers** *(product-specific)*: Items to display if none of the selected decision items or selection strategies are qualified. The list displays all the decision items created on the current sandbox. If no selection strategy is qualified, the fallback is displayed to the user no matter the dates and eligibility constraint applied to the selected item.
* **Reuse decision output** *(product-specific)*: Lets you reuse a decision policy that has already been created in the same email, for example to show the same offer in the header and the footer.
* **Number of items** *(product-specific)*: The field that defines the number of decision items to return with the decision policy. For example, if you select 2, the best 2 eligible offers are presented for the current configuration.

**Guardrails:**

* A single email supports a maximum of 10 decision policies (hard limit).
* A decision policy supports up to 10 selection strategies and decision items combined.
* The catalog of a decision policy is currently limited to the default Offers catalog.
* For the Mobile message and Push channels, only 1 decision item can be returned per action.
* To return multiple items for the Email channel, the decision policy must be added within a Repeat Grid component. The maximum number of items you can select is limited by the number of tiles defined in the Repeat Grid component.
* In Code your own mode in the Email Designer, you can only return one decision item per policy, because the Repeat Grid component is not available.
* Inserting decision policies in Code your own mode is in Limited Availability.
* Enabling decisioning in an email clears existing email content. If you have already designed your email, be sure to save your content as a template beforehand.
* When the same offer can be selected by more than one decision policy in the email body, the engine deduplicates offers: each placement receives a different offer, so the same offer does not appear in both places.
* In a strategy sequence, you can only select one decision item at a time.
* Only selection strategies can be dragged and dropped within a sequence. To change the position of a decision item, remove it and add it back with the Add button after adding the other items you want to evaluate before.
* Decision items cannot be grouped together with other items or selection strategies.
* Up to the number of requested items can be selected as fallback offers.
* Once a decision policy is created, any changes made to it can take up to 15 minutes to propagate across all data regions, and up to 30 minutes for Canada. This includes adding a new decision item to a collection, changing a rule in an item, changing item content, or updating a formula.

**Prerequisites and permissions:**

* Experience Decisioning with push notifications requires a specific version of the Mobile SDK. Check the Mobile SDK release notes to identify the required version and upgrade accordingly before implementing this feature.

**Applicability:**

* Decision policies: available to all customers for the Code-based Experience, Email, Push notification, Mobile message, Custom channels, and Direct Mail channels.
* Assign a placement: applies to the Email channel only.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Mobile message — variants: SMS
* Canonical name: Push notification — variants: Push, push notifications
* Canonical name: Direct Mail — variants: Direct mail, direct mail
* Canonical name: Code-based Experience — variants: Code-based experience, code-based experiences
* Canonical name: Email Designer — variants: Email designer
* Canonical name: Fallback offers — variants: fallback

**FAQ:**

* **How many decision policies can a single email contain?** A single email supports a maximum of 10 decision policies.
* **How do I return multiple decision items in an email?** Add the decision policy within a Repeat Grid component and specify the number of items in the Number of items field. The maximum is limited by the number of tiles defined in the Repeat Grid component.
* **How many decision items can a Mobile message or Push decision policy return?** Only 1 decision item can be returned per action for the Mobile message and Push channels.
* **How do I display the same offer in multiple placements of an email?** Use Reuse decision output to reuse the output of an existing decision policy in the email.
* **What is displayed if no item is eligible?** If no selection strategy is qualified, the fallback is displayed. If none are eligible and no fallback is set, nothing is displayed.
* **How long do changes to a decision policy take to apply?** Changes can take up to 15 minutes to propagate across all data regions, and up to 30 minutes for Canada.
* **Where can I edit or delete a decision policy?** You can edit or delete a decision policy at any time with the ellipsis button in the personalization editor, or in the Decisioning menu within the component properties pane.

**Examples:**

* Selection strategies in sequential order: strategy A has two eligible offers, strategy B has three, and two decision items are requested. If the strategies are not combined (1 and 2), the top two eligible offers from the first strategy are returned. If there are not two eligible offers for the first strategy, the decision engine moves on to the next strategy in sequence to find as many offers as are still needed, and ultimately returns a fallback if needed.
* Selection strategies evaluated at the same time: with the same two strategies, the five offers are stack ranked together based on the value determined by the respective ranking methods, and the top two eligible offers from these five offers are returned.
* Multiple groups: Strategy 1 (Offer 1, Offer 2, Offer 3) and Strategy 2 (Offer 3, Offer 4, Offer 5) are combined in Group 1 with Priority 1, and Strategy 3 (Offer 5, Offer 6) is in Group 2 with Priority 0. In iteration 1, the Group 1 offers are evaluated together; Offer 3 scores 30 from Strategy 1 and 45 from Strategy 2, and the highest (45) is taken into account, giving the ranked list Offer 5, Offer 3, Offer 4, Offer 2, Offer 1. In iteration 2, Offer 5 is not evaluated since it already exists in the result, and Offer 6 (60) is added, giving Offer 5, Offer 3, Offer 4, Offer 2, Offer 1, Offer 6.
* Direct Mail: in the decision policy configuration screen, set the Number of items field to 2 to export the top 2 eligible offers for each profile.

**Related pages:**

* To work with the Custom channels where decision policies are available: Custom channels (custom-channel/get-started-custom-channel.md)
* To add decision policies in Code your own mode: Learn how to code your own email content (email/code-content.md)
* To add a decision policy in a custom channel payload: Learn how to author custom channel content (custom-channel/create-custom-experience.md)
* To add a decision policy from a direct mail extraction file: Learn how to create a direct mail message (direct-mail/create-direct-mail.md)
* To continue with personalization in direct mail extraction file columns: personalization (experience-decisioning/use-decision-policy.md)
* To create a new selection strategy: Learn how to create selection strategies (experience-decisioning/selection-strategies.md)
* For the decision policy limits: Learn more about Decisioning guardrails & limitations (experience-decisioning/decisioning-guardrails.md)
* To assign a placement in an email: Learn how to work with placements (experience-decisioning/placements.md)
* To use a decision policy after creating it: Learn how to use decision policies in messages (experience-decisioning/use-decision-policy.md)

**Personas:**

* **marketer:** Can add a decision policy to the content of a Code-based Experience, Email, Mobile message, Push notification, Custom channel or Direct Mail message. Can provide a name for the decision policy and select a catalog. Can define the Number of items field for the Email, Code-based experience and Direct mail channels. Can set up a strategy sequence with selection strategies and decision items, and add fallback offers. Can edit or delete a decision policy at any time with the ellipsis button in the personalization editor or in the Decisioning menu. The page states that a single email supports a maximum of 10 decision policies. Where: "Create decision policies".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Access a configured channel action in your journey or campaign, and edit the content of your message.
* **Next:** Once you have created a decision policy, to use it in Journey Optimizer channels to deliver offers: Learn how to use decision policies in messages (experience-decisioning/use-decision-policy.md)

+++

<!-- ai-section-version: 1 | source-hash: 91113527 -->
