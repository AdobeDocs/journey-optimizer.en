---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to configure the Web In-app channel by setting up the Adobe Experience Platform Web SDK tag extension and rules in Adobe Experience Platform Data Collection, and by creating an In-app web configuration.

**Intents:**

* Configure a Sent data to Platform rule in Adobe Experience Platform Data Collection with a Library Loaded (Page Top) event from the Core extension and a Send event action from the Adobe Experience Platform Web SDK extension.
* Configure a Manual rule in Adobe Experience Platform Data Collection with a Click event from the Core extension and an Evaluate rulesets action from the Adobe Experience Platform Web SDK extension.
* Add a newly created rule to a new or existing Library from the Publishing flow menu and select Save & Build to development.
* Create an In-app web configuration from Channels > General settings > Channel configurations, with In-app messaging selected in the Select channel drop-down.
* Target one page with a Page URL, or multiple pages that follow the same pattern with a Pages matching rule.

**Glossary:**

* **Personalization Storage:** An option of the Adobe Experience Platform Web SDK tag extension. This configuration is essential for storing event histories on the client, a prerequisite for implementing Frequency Rules in the Rules builder.
* **Decision Context:** A section of the Action configuration of a rule where you define the Key and Value pairs that determine which experience to deliver.
* **Pages matching rule** *(product-specific)*: An App configuration of an In-app web configuration used to target multiple pages that follow the same pattern, by defining criteria for the Domain and Page fields.
* **Marketing action** *(product-specific)*: Selected in a configuration to associate consent policies to the messages using this configuration. All consent policies associated with the marketing action are leveraged in order to respect the preferences of your customers.

**Guardrails:**

* Configuration names must begin with a letter (A-Z).
* Configuration names can only contain alpha-numeric characters, plus the underscore `_`, dot `.` and hyphen `-` characters.

**Prerequisites and permissions:**

* Ensure you are using the latest version of the Adobe Experience Platform Web SDK tag extension.
* Install the Adobe Experience Platform Web SDK tag extension in your Tag properties and enable the Personalization Storage option.

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Object level access control — Acronym: OLAC — variants: Object Level Access Control
* Canonical name: Web In-app channel

**FAQ:**

* **Which event and action does the Sent data to Platform rule use?** The event uses the Core extension with the Library Loaded (Page Top) Event Type, and the action uses the Adobe Experience Platform Web SDK extension with the Send event Action Type. In the Personalization section, enable the Render visual personalization decisions option.
* **Which event and action does the Manual rule use?** The event uses the Core extension with the Click Event Type, where you define the Selector that will be evaluated. The action uses the Adobe Experience Platform Web SDK extension with the Evaluate rulesets Action Type, with the Render visual personalization decisions option enabled.
* **Why enable the Personalization Storage option?** This configuration is essential for storing event histories on the client, a prerequisite for implementing Frequency Rules in the Rules builder.
* **How do I target multiple pages that follow the same pattern?** Create a Pages matching rule: define your criteria for the Domain and Page fields in the Edit configuration rule window, and select Add another page rule to create another rule if needed.
* **Where is a Pages matching rule displayed after I save it?** The rule is displayed in the Create campaign screen.
* **Which characters can a configuration name contain?** Names must begin with a letter (A-Z) and can only contain alpha-numeric characters, plus underscore, dot and hyphen characters.

**Examples:**

* Pages matching rule: to edit elements that are displayed on all the sales product pages of your Luma website, select Domain > Starts with > luma and Page > Contains > sales.

**Related pages:**

* To assign custom or core data usage labels to the configuration: [Learn more about Object Level Access Control (OLAC)](/help/using/administration/object-based-access.md)
* To associate consent policies to messages through marketing actions: [Work with consent policies](/help/using/action/consent.md#surface-marketing-actions)
* To create a web In-app inside a campaign after submitting the configuration: [create a web In-app](/help/using/in-app/create-in-app-web.md)

**Personas:**

* **marketer:** Can create an In-app web configuration from Channels > General settings > Channel configurations, with In-app messaging selected in the Select channel drop-down. Can target one page by entering its Page URL. Can target multiple pages that follow the same pattern with a Pages matching rule, defining criteria for the Domain and Page fields. Can select Marketing action(s) to associate consent policies to the messages using this configuration. The page states that names must begin with a letter (A-Z). Where: "Create an In-app web configuration".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Install the Adobe Experience Platform Web SDK tag extension in your Tag properties and enable the Personalization Storage option.
* **Success check:** After you save a Pages matching rule, the rule is displayed in the Create campaign screen.
* **Next:** After you submit your In-app web configuration, create a web In-app inside a campaign: [create a web In-app](/help/using/in-app/create-in-app-web.md)

+++

<!-- ai-section-version: 1 | source-hash: 4eb2606d -->
