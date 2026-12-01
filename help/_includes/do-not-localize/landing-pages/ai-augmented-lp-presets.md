---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to access and create landing page presets, which you must select when creating a landing page to be able to build it and leverage it through Journey Optimizer.

**Intents:**

* Access the list of landing page presets from the Administration > Channels menu, under Landing page settings > Landing page presets.
* Open the details of an existing landing page preset by selecting its label.
* Create a landing page preset with a name, a description and a landing page subdomain.
* Use the landing page subdomain for the Tracking URL by checking Same as landing page subdomain.
* Confirm the landing page preset creation with Submit.

**Glossary:**

* **Landing page preset** *(product-specific)*: The preset that you must select when creating a landing page to be able to build the landing page and leverage it through Journey Optimizer. It includes the subdomain to use for the landing pages based on this preset.
* **Primary subdomain** *(product-specific)*: The first delegated subdomain. It is used for the Tracking URL when the landing page subdomain was created using the Add your own domain option.

**Guardrails:**

* A landing page preset name must begin with a letter (A-Z), and only contain alpha-numeric characters, underscore `_`, dot `.` and hyphen `-` characters.
* The selected landing page subdomain is used to specify the Tracking URL if that subdomain was created using an existing subdomain.

**Prerequisites and permissions:**

* Before creating a landing page preset, and to be able to select a subdomain, ensure you have previously configured at least one landing page subdomain.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Landing page preset — variants: preset

**FAQ:**

* **Why do I need a landing page preset?** When creating a landing page, you must select a landing page preset to be able to build the landing page and leverage it through Journey Optimizer.
* **What does a landing page preset include?** It includes the subdomain to use for the landing pages based on this preset.
* **Where do I find landing page presets?** In the Administration > Channels menu, under Landing page settings > Landing page presets.
* **Which subdomain is used for the Tracking URL when the landing page subdomain was created using the Add your own domain option?** The primary subdomain (the first delegated subdomain) is used instead.
* **How do I know that a new landing page preset can be used?** Once it has been created, it displays in the list with the Active status, and it is ready to be used for your landing pages.

**Examples:**

* Tracking subdomain in a landing page preset: if the landing page URL is 'pages.mail.luma.com' and the tracking URL is 'data.mail.luma.com', you can choose 'pages.mail.luma.com' to be used as the tracking subdomain.

**Related pages:**

* To create a landing page with a preset: creating a landing page (landing-pages/create-lp.md)
* To configure a landing page subdomain before creating a preset: Learn how to create a landing page subdomain (landing-pages/lp-subdomains.md)
* For details on tracking: Learn more about tracking (email/message-tracking.md)
* For landing page subdomains created using an existing subdomain: existing subdomain (landing-pages/lp-subdomains.md)
* For landing page subdomains created using the Add your own domain option: Add your own domain (landing-pages/lp-subdomains.md)
* For an overview of landing pages: Get started with landing pages (landing-pages/get-started-lp.md)

**Personas:**

* **admin:** Can access landing page presets from the Administration > Channels menu, under Landing page settings > Landing page presets. Can create a landing page preset with a name, a description and a landing page subdomain. Can select the landing page subdomain for the Tracking URL by checking the Same as landing page subdomain option. The page states that names must begin with a letter (A-Z), and only contain alpha-numeric characters, underscore `_`, dot `.` and hyphen `-` characters. Where: "Create a landing page preset".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Browse the Administration > Channels menu, then select Landing page settings > Landing page presets.
* **Success check:** Once the landing page preset has been created, it displays in the list with the Active status and is ready to be used for your landing pages.
* **Previous:** Before creating a preset, ensure you have previously configured at least one landing page subdomain: Learn how to create a landing page subdomain (landing-pages/lp-subdomains.md)
* **Next:** Once the landing page preset is created, you are ready to create landing pages in Journey Optimizer: create landing pages (landing-pages/create-lp.md)

+++

<!-- ai-section-version: 1 | source-hash: ff27c6ae -->
