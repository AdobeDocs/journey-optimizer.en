---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** A code-based experience configuration defines where content is delivered and consumed inside your application or web page, and you create it before building a code-based experience.

**Intents:**

* Create a code-based experience channel configuration from the Channels > General settings > Channel configurations menu with Create channel configuration.
* Assign custom or core data usage labels to the configuration with Manage access, and select Marketing action(s) to associate consent policies to the messages using this configuration.
* Select one or several platforms for the Code-based experience channel: Web, iOS and/or Android, or Other.
* For web platforms, choose Single page with a Page URL or Pages matching rule with one or more rules, and fill in the Location on page field.
* For mobile platforms (iOS and Android), enter the App id, the Location or path inside the app and the Preview URL.
* For other platforms, enter one or more surface URIs.
* Choose the format expected by the application for this particular location, then select Submit.

**Glossary:**

* **Code-based experience configuration** *(product-specific)*: The channel configuration in which you define where the content will be delivered and consumed inside your application. It must reference the surface.
* **Surface** *(product-specific)*: The location where you want to render your changes. According to the selected platform, you enter a location/path or the full surface URI.
* **Surface URI** *(product-specific)*: A unique identifier corresponding to the entity where you want to deliver your experience. It is entered in the Surface URI field for the Other platform.
* **Single page**: Web option to apply the changes to a single page exclusively, by entering a Page URL.
* **Pages matching rule**: Web option to target multiple URLs matching the same rule, by building one or more rules.
* **Location on page**: Web field that specifies the exact destination inside the page you want users to access, such as a particular section on a page within the site's navigation structure.
* **Location or path inside the app**: Mobile field that specifies the exact destination within the app you want users to access, such as a particular section or page deep within the app's navigation structure.
* **Preview URL** (mobile platforms): The field that enables on-device previews. It informs the preview service of the specific URL to use when triggering preview on device. It is a deep link configured by the app developer within your app, so that any URLs matching the deep link scheme open within the app instead of in a mobile web browser.
* **Default authoring and preview URL**: Web URL used to preview the experience in a browser when a pages matching rule is selected.

**Guardrails:**

* Configuration names must begin with a letter (A-Z). They can only contain alpha-numeric characters, plus the underscore `_`, dot `.` and hyphen `-` characters.
* For web platforms, the string or path entered in the Location on page field must match the one declared in your app or page implementation. This ensures that the content is delivered to the desired location inside the specified app or page.
* For web platforms, if a pages matching rule is selected, you must enter a Default authoring and preview URL. If a single page URL is entered, that URL is used for the preview and no other URL is needed.
* For other platforms, make sure you enter a surface URI that matches the one used in your own implementation. Otherwise, the changes cannot be delivered.
* For other platforms, you can add up to 10 URIs.
* Your app implementation team is responsible for making explicit API or SDK calls to fetch content for the surfaces defined in the selected code-based experience configuration.

**Terminology:**

* Canonical name: Object level access control — Acronym: OLAC — variants: Object Level Access Control
* Canonical name: code-based experience configuration — variants: code-based experience channel configuration

**FAQ:**

* **What happens when several code-based experience actions use the same channel configuration?** They run on the same surface, and the campaign or journey's Priority score determines what is delivered to the end-user if they qualify for more than one action.
* **Can I select several platforms in one configuration?** Yes. When choosing multiple platforms, the content is delivered to all the selected pages or apps.
* **When do I select the Other platform?** Select Other if your implementation is not for Web, iOS or Android, or if you need to target specific URIs, for example for video consoles, TV connected devices, smart TVs, kiosks, ATMs, voice assistants or IoT devices.
* **What happens when I add multiple surface URIs?** The content is delivered to all the listed components.
* **What is the format chosen in the configuration used for?** It is the format expected by the application for this particular location, and it is used when authoring the code-based experience in campaigns and journeys.
* **Where do I get the deep link scheme for the mobile Preview URL?** Contact your app developer to obtain the deep link scheme configured for your app.

**Examples:**

* Pages matching rule for web platforms: to edit elements displayed on all the women product pages of the Luma website, select Domain > Starts with > `luma` and Page > Contains > `women`.
* Location values for the Location on page field and the Location or path inside the app field: 'hero-banner' or 'product-rail'.

**Related pages:**

* To build the experience that uses this configuration: [building your experience](/help/using/code-based/create-code-based.md)
* For the surface and the location/path or full surface URI to enter per platform, the surface URI and URI composition: [Code-based experience surfaces](/help/using/code-based/code-based-surface.md)
* For priority scores when several actions use the same channel configuration: [Learn more on priority scores](/help/using/conflict-prioritization/priority-scores.md)
* To assign data usage labels with Manage access: [Learn more about Object Level Access Control (OLAC)](/help/using/administration/object-based-access.md)
* To associate consent policies through marketing actions: [Work with consent policies](/help/using/action/consent.md)
* For the different customer implementations that fetch content for the surfaces: [Code-based implementation methods samples](/help/using/code-based/code-based-implementation-samples.md)
* To build a rule that targets multiple URLs: [pages matching rule](/help/using/web/web-configuration.md)
* For preview on device with the preview URL: [Test code-based experiences](/help/using/code-based/test-code-based.md)

**Personas:**

* **admin:** Can create a code-based experience channel configuration from the Channels > General settings > Channel configurations menu, with a name and an optional description. Can assign custom or core data usage labels to the configuration with Manage access. Can select Marketing action(s) to associate consent policies to the messages using this configuration. Can select one or several platforms and choose the format expected by the application for this particular location. The page states that names must begin with a letter (A-Z) and can only contain alpha-numeric characters, plus underscore, dot and hyphen characters. Where: "Create a code-based experience configuration".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Access the Channels > General settings > Channel configurations menu, then select Create channel configuration.
* **Success check:** You can now select this configuration when creating a code-based experience in your campaigns and journeys.
* **Next:** After creating the code-based experience configuration, build your experience: [building your experience](/help/using/code-based/create-code-based.md)

+++

<!-- ai-section-version: 1 | source-hash: ff03fd63 -->
