---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The personalization editor lets you select, arrange, customize and validate data, such as profile attributes, audiences, offer decisions and contextual attributes, to add personalization to your content in Journey Optimizer.

**Intents:**

* Find where personalization can be added in Journey Optimizer, such as the Subject line field of messages, Email Designer text elements, URLs, email channel configurations and offer representations.
* Add an attribute to a personalization expression from the left navigation pane with the `+` button.
* Define default fallback text that displays when a string-type profile attribute is empty for a profile.
* Use the options of the central workspace, such as Find and replace, Auto complete, Word wrap and Pills, to write a personalization expression.
* Validate the syntax of a personalization expression and understand the common validation errors, including errors related to offers.
* Get help fixing a PQL syntax validation error with the Fix with AI option.

**Glossary:**

* **Personalization editor** *(product-specific)*: The centerpiece of personalization in Journey Optimizer, available in every context where you need to define personalization, like emails, push and offers. In its interface, you can select, arrange, customize and validate all the data to create a customized personalization for your content.
* **Profile attributes** *(product-specific)*: A personalization source that lists all the references associated to the profile schema described in the Experience Data Model (XDM) documentation of Adobe Experience Platform.
* **Target attributes** *(product-specific)*: A personalization source folder specific to Orchestrated campaigns. It contains attributes calculated directly within the campaign canvas.
* **Audiences** *(product-specific)*: A personalization source that lists all the audiences created in Adobe Experience Platform Segmentation service.
* **Offer decisions** *(product-specific)*: A personalization source that lists all the offers associated to a specific placement. You select the placement, then insert the offers in your content.
* **Contextual attributes** *(product-specific)*: A personalization source with attributes related to events and properties. They are available for personalization when a channel action activity (Email, push, mobile) is used in a journey or campaign. Custom action responses can also be used for personalization.
* **Insert with fallback text** *(product-specific)*: An item of the ellipsis menu next to an attribute. It defines default fallback text that displays if the value of a string-type profile attribute is empty for a profile.
* **Favorites** *(product-specific)*: A menu of the navigation pane that lists the attributes you have added to favorites with Add to favorites in the ellipsis menu, for quick access to your most frequently used items.
* **Auto complete** *(product-specific)*: Automatically suggests and completes code as you type. If it is disabled via the toggle, the editor provides native HTML code auto-completion instead.
* **HTML / JSON / Text**: Identify the format of your code, so that the system adapts the validation and the auto complete feature to the selected language.
* **Word wrap** *(product-specific)*: Enables or disables word wrapping in the editor. Off (Default) does not wrap lines, and long lines require horizontal scrolling. On wraps lines at the width of the editor. Word wrap column wraps lines when a line reaches 80 characters. Bounded wraps lines at either the editor width or at 80 characters, whichever is smaller.
* **Pills** *(product-specific)*: Display attributes as compact "pills" that hide long attribute paths to improve readability. Selecting an attribute displays its full path.
* **Helper functions** *(product-specific)*: Functions that perform operations on data, such as calculations, data formatting or conversions, and conditions, in the context of personalization.
* **Conditions** *(product-specific)*: Conditional rules created in the library that add dynamic content into your messages, to create multiple variants of your message based on conditions.
* **Fragments** *(product-specific)*: Expression fragments created or saved to the current sandbox. A fragment is a reusable component that can be referenced across Journey Optimizer campaigns and journeys.
* **Fix with AI** *(product-specific)*: An option that appears in the bottom pane when a PQL syntax validation error is detected. Selecting it opens the expression generation tool in the right rail to get help fixing the error.

**Guardrails:**

* Auto complete is available only for HTML and Text formats and supports Profile and Context attributes.
* The Pills option is only available for profile attributes, contextual attributes, and dynamic media.
* URL personalization is available for these types of links: External link, Unsubscription link and Opt-Out.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Experience Data Model — Acronym: XDM

**FAQ:**

* **Where can I add personalization in Journey Optimizer?** In every field with the add personalization icon, for example the Subject line field of messages, most text elements in the Email Designer, URLs, email channel configurations and text-type content in offers' representations.
* **Why does the attributes pane not show all attributes?** By default, the attributes pane shows only populated attributes. To display all attributes, select the settings icon above the search field and toggle off the Show only populated attributes option.
* **Can I display a default text when a profile attribute is empty?** Yes, for a string-type profile attribute. Select the ellipsis button next to the attribute, select Insert with fallback text, write the default text, then select Add.
* **When is my personalization expression validated?** Validation runs automatically when you select Add to close the editor window. You can also use the Validate button to check your personalization syntax.
* **How can I get help with a PQL syntax validation error?** Select the Fix with AI option that appears in the bottom pane to open the expression generation tool in the right rail.
* **Which personalization source contains attributes calculated in the campaign canvas?** The Target attributes folder, which is specific to Orchestrated campaigns.

**Troubleshooting:**

* **Path "XYZ" not found**: Occurs when trying to reference a field that is not defined in the schema, for example `{{profile.person.name.firstName1}}` when firstName1 is not defined as attribute in the profile schema.
* **Type mismatch for variable "XYZ". Expected array. Found string.**: Occurs when trying to iterate over a string instead of an array, for example with `{{each profile.person.name.firstName as |product|}}` when product is not an array.
* **Invalid handlebars syntax. Found `'[XYZ}}'`**: Occurs when invalid handlebars syntax is used, for example `{{[profile.person.name.firstName}}`. Handlebars expressions are surrounded with `{{expression}}`.
* **Invalid segment definition**: Listed as a common error, with the sample message `No segment definition found for 988afe9f0-d4ae-42c8-a0be-8d90e66e151`.
* **Offer errors**: Errors related to offers integration in an Email or Push message follow the pattern `Offer.<offerType>.[PlacementID].[ActivityID].<offer-attribute>`. They are validated during personalization content validation in the personalization editor.
* **Resource with id placementID and type OfferPlacement not found** / **Resource with id activityID and type OfferActivity not found**: Check if ActivityID and/or PlacementID are available.
* **Resource could not be validated.**: The componentType in the Placement should match the offerType offer.
* **The public URL is not present in offer offerId.**: The Image Offers (all Personalized and fallback associated with the decision and placement pair) should have public URL populated (deliveryURL should not be empty).
* **The decision contains non-profile attributes.**: Offers Model usage should contain only the profile attributes.
* **An error occurred while fetching the decision usage.**: This error could occur when the API is trying to fetch the offer model.
* **Offer Attribute offer-attribute is invalid.**: Check if the offer-attribute referenced in offer drp is valid. Valid attributes are deliveryURL and linkURL for Image, and content for Text and HTML.

**Examples:**

* In the personalization editor, you can select the profiles that have their birthday today, then complete the customization by inserting a specific offer corresponding to this day.
* For push notifications, personalization can be added in the Title, Body, Custom sound, Badges and Custom data fields.
* Personalized URLs take recipients to specific pages of a website, or to a personalized microsite, depending on the profile attributes.

**Related pages:**

* For personalization in push notification fields: [push notifications](/help/using/push/push-gs.md)
* For adding personalization when editing email content: [Email Designer](/help/using/email/get-started-email-design.md)
* For personalizing URLs in your messages: [Personalize URLs in emails](/help/using/email/url-personalization.md)
* For personalized values for subdomains, headers and URL tracking parameters in an email channel configuration: [Personalize email configuration settings](/help/using/email/surface-personalization.md)
* For personalization in offers' representations: [Learn how to create personalized offers](/help/using/offers/offer-library/creating-personalized-offers.md)
* For Target attributes in Orchestrated campaigns: [Learn how to add personalization in Orchestrated campaigns](/help/using/orchestrated/add-personalization.md)
* For complete documentation on how to manage offers: [Get started with Decision Management](/help/using/offers/get-started/starting-offer-decisioning.md)
* For an example of personalization with contextual attributes: [Personalization use case: order status notification](/help/using/personalization/personalization-use-case.md)
* For custom action responses in personalization: [Learn how to use custom action responses in native channels](/help/using/action/action-response.md)
* For enrichment attributes of an audience generated using a composition workflow: [Learn how to use audiences enrichment attributes](/help/using/audience/about-audiences.md)
* For saving an expression as an expression fragment: [Save content as fragment](/help/using/content-management/save-fragments.md)
* For the list of helper functions: [Learn more about available helper functions](/help/using/personalization/functions/functions.md)
* For dynamic content based on conditions: [Learn how to create dynamic content](/help/using/personalization/get-started-dynamic-content.md)
* For expression fragments in personalization: [Learn how to use expression fragments for personalization](/help/using/personalization/use-expression-fragments.md)
* For ready-to-use expressions such as date formatting, countdown timers, conditional fallbacks and time-only display: [Personalization recipes](/help/using/personalization/personalization-recipes.md)
* For editing, fixing or explaining existing code with AI: [editing, fixing, or explaining existing code](/help/using/content-management/generative-personalization-expressions.md)

**Personas:**

* **developer:** Can write a personalization expression in the central workspace with Find and replace, Undo and Redo, Auto complete, Word wrap and Pills. Can identify the format of the code as HTML, JSON or Text, so that the system adapts the validation and auto complete feature to the selected language. Can check the syntax of the expression with Validate, or save the expression as an expression fragment. The page states that Auto complete is available only for HTML and Text formats and supports Profile and Context attributes. Where: "Options for expression editing".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Locate an attribute in the left navigation pane and select the `+` button to add it into the expression.

+++

<!-- ai-section-version: 1 | source-hash: 7fbf98fd -->
