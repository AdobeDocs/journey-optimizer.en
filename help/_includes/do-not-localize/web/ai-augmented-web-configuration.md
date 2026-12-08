---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to create a web channel configuration in Adobe Journey Optimizer that targets either a single page URL or multiple pages through a pages matching rule, and lists the operators available to build that rule.

**Intents:**

* Create a web channel configuration from the Channels > General settings > Channel configurations menu.
* Assign custom or core data usage labels to a web channel configuration with Manage access.
* Associate consent policies to the messages that use a web channel configuration by selecting one or more marketing actions.
* Target a single page by entering a Page URL in the Web settings section.
* Target multiple URLs by building a pages matching rule with Domain and Page criteria and a Default authoring and preview URL.
* Combine several page rules with the Or or Exclude operators.

**Glossary:**

* **Web configuration** *(product-specific)*: A web property identified by a URL where the content is delivered. It can match a single page URL or multiple pages, so that modifications can be delivered across one or several web pages.
* **Single page** *(product-specific)*: The Web settings choice used to apply the changes to a single page only, by entering a Page URL.
* **Pages matching rule** *(product-specific)*: A rule built in a web or code-based experience configuration to target multiple URLs matching the same rule, so that the same content changes apply across multiple pages at once.
* **Default authoring and preview URL** *(product-specific)*: The URL entered for a pages matching rule that ensures the pages generated or matched by the rule have a designated URL for both content creation and preview purposes. For the web channel, this URL can contain query parameters.
* **Marketing action** *(product-specific)*: Selected in a channel configuration to associate consent policies to the messages using this configuration. All consent policies associated with the marketing action are leveraged in order to respect the preferences of your customers.
* **Exclude** *(product-specific)*: An operator between page rules, useful when one of the pages that match the rule defined should not be targeted.
* **Wildcard matching (Domain)** *(product-specific)*: A Domain operator that defines a wildcard match in the middle of the string, like `dev.*.example.com`.
* **Wildcard matching (Path)** *(product-specific)*: A Path operator that defines an internal wildcard inside the path, like `/products/*/detail`. The wildcard character `*` in the Path component matches any sequence of characters until the first `/` character is encountered; `/*/` matches any sequence of characters (including sub-paths).

**Guardrails:**

* Configuration names must begin with a letter (A-Z). They can only contain alpha-numeric characters, plus the underscore `_`, dot `.` and hyphen `-` characters.
* You can add up to 10 page rules.
* With the Domain Wildcard matching operator, the value must contain one and only one wildcard (asterisk).

**Terminology:**

* Canonical name: Web channel configuration — variants: web configuration
* Canonical name: Pages matching rule — variants: page matching rule, rule that matches multiple pages, page rule
* Canonical name: Object level access control — Acronym: OLAC — variants: Object Level Access Control

**FAQ:**

* **What is the difference between Single page and Pages matching rule?** Single page applies the changes to a single page only, with a Page URL. Pages matching rule targets multiple URLs matching the same rule and also needs a Default authoring and preview URL.
* **Can I use query parameters with a pages matching rule?** For the web channel, yes. The Default authoring and preview URL can contain query parameters, and Browse mode lets you navigate to any URL that contains query parameters, as long as it matches the pages matching rule. This does not apply to code-based experience configurations.
* **Which operators are available on the Domain?** Equals, Starts with, Ends with, Wildcard matching and Any.
* **Which operators are available on the Path?** Equals, Starts with, Ends with, Any, Wildcard matching and Contains.
* **What if my use case cannot be modeled using one rule?** You have the option to add multiple rules with Add another page rule, up to 10 rules, and use the Or or Exclude operators between the different rules.
* **Where can I use a web channel configuration once it is submitted?** You can select this configuration when using the Web channel in your campaigns or journeys.
* **Do the Starts with and Ends with Domain operators include sub-domains?** Yes. Starts with matches all the domains (including sub-domains) which start with the string entered, and Ends with matches all the domains (including sub-domains) which end with the string entered.

**Examples:**

* Pages matching rule use cases: apply the changes to a hero banner across a whole website, or add a top image that displays on all the product pages of a website.
* To edit elements displayed on all the women product pages of the Luma website: Domain > Starts with > `luma` and Page > Contains > `women`.
* Exclude: target all `luma.com` pages that contain `product`, excluding the page `https://luma.com/blogs/productinfo`.
* Domain Starts with `dev` matches domains such as dev.example.com, dev.products.example.com and developer.example.com.
* Domain Ends with `example.com` matches domains such as stage.example.com, prod.example.com and myexample.com.
* Domain Wildcard matching `dev.*.example.com` matches domains such as dev.products.example.com, dev.mytest.products.example.com and dev.blog.example.com.
* Path Wildcard matching `/products/*/detail` matches paths such as example.com/products/yoga/detail and example.com/products/yoga/pants/detail. `/prod*/detail` matches example.com/products/detail and example.com/production/detail, and does not match example.com/products/yoga/detail.
* Path Contains `product` matches paths such as example.com/products, example.com/yoga/perfproduct, example.com/surf/productdescription and example.com/home/product/page.

**Related pages:**

* To assign custom or core data usage labels with Manage access: [Learn more about Object Level Access Control (OLAC)](/help/using/administration/object-based-access.md)
* To associate consent policies through marketing actions: [Work with consent policies](/help/using/action/consent.md)
* For pages matching rules in code-based experiences: [code-based experience](/help/using/code-based/get-started-code-based.md)
* To configure a code-based experience with a pages matching rule: [code-based experience](/help/using/code-based/code-based-configuration.md)

**Personas:**

* **admin:** Can create a web channel configuration from the Channels > General settings > Channel configurations menu with Create channel configuration. Can assign custom or core data usage labels to the configuration with Manage access. Can select one or more marketing actions to associate consent policies to the messages using this configuration. Can select Single page with a Page URL, or Pages matching rule with a Default authoring and preview URL, in the Web settings section. The page states that names must begin with a letter (A-Z) and can only contain alpha-numeric characters, underscore, dot and hyphen characters. Where: "Create a web channel configuration".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Access the Channels > General settings > Channel configurations menu, then select Create channel configuration.
* **Success check:** You can now select this configuration when using the Web channel in your campaigns or journeys.

+++

<!-- ai-section-version: 1 | source-hash: 703b46af -->
