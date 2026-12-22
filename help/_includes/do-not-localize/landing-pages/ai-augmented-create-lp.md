---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to create a landing page in Journey Optimizer, configure its primary page and subpages, test it with test profiles, check its alerts and publish it.

**Intents:**

* Create a landing page from Content Management > Landing pages with a title, a preset and a landing page type (Subscription/Unsubscription or Data Capture).
* Configure the primary page: its name, its content in the content designer, its URL, the Pre-fill form fields with profile information option and an optional expiry date.
* Add subpages, such as a 'thank you' page or an error page, and define their name, content and URL.
* Define what recipients see or where they go after the primary page, when the form is submitted, when an error occurs or when the page expires: a text, a redirect URL or a subpage.
* Preview the landing page with one or more test profiles from Simulate content, then Open preview.
* Check the warnings and errors displayed while you create the landing page, then publish it.
* Create, from the landing page, a journey that will send a confirmation message to users when they submit the form.

**Glossary:**

* **Primary page** *(product-specific)*: the page that is immediately displayed to the users after they click the link to your landing page, such as from an email or a website. Its default name is Primary page.
* **Subpage** *(product-specific)*: an additional page of the landing page, with its own name, URL and content. Its default name is Subpage 1.
* **Preset** *(product-specific)*: specifies the subdomain that hosts your landing pages and other channel settings. You select a preset when you create the landing page.
* **Subscription/Unsubscription** *(product-specific)*: the landing page type for subscription or unsubscription use cases.
* **Data Capture** *(product-specific)*: the landing page type for data capture use cases.
* **Pre-fill form fields with profile information** *(product-specific)*: an option of the primary page that preloads the form data that is already available. When it is enabled, if a profile has already opted in or out or was already added to a subscription list, their choices are reflected upon displaying the landing page.
* **Redirect URL** *(product-specific)*: an action upon page expiry; users are redirected to the URL you enter when the page expires.
* **Custom page** *(product-specific)*: an action upon page expiry; you configure a subpage and select it from the drop-down list that displays.
* **Browser error** *(product-specific)*: an action upon page expiry; the error text you type is displayed instead of the page.
* **Simulate content** *(product-specific)*: the button that gives access to the test profile selection. It is available from the landing page interface and from the content designer.
* **Open preview** *(product-specific)*: opens the preview of your landing page in a new tab, where personalized elements are replaced by the selected test profile data.
* **Warnings** *(product-specific)*: alerts that refer to recommendations and best practices.
* **Errors** *(product-specific)*: alerts that prevent you from publishing the landing page as long as they are not resolved.
* **Published** *(product-specific)*: the status of a landing page in the landing page list once it is published. A published landing page is live and ready to be used in a Journey Optimizer message that will be sent through a journey.

**Guardrails:**

* You can add up to 2 subpages.
* The landing page URL must be unique, for the primary page and for each subpage.
* You cannot access your landing page by simply copy-pasting its URL into a web browser, even if published. You can test it using the preview function instead. This does not apply to public landing pages, which are publicly accessible once published.
* You cannot access a subpage by simply copy-pasting its URL into a web browser, even if published. You can test it using the preview function instead.
* If you define an expiry date for the primary page, you must select an action upon page expiry: Redirect URL, Custom page or Browser error.
* A subpage selected as the Custom page upon page expiry cannot contain contextual attributes of the primary page.
* You must resolve all error alerts before publication.

**Prerequisites and permissions:**

* Before creating your first landing page, complete the configure landing pages setup: configure a subdomain to host your landing pages and define at least one preset that specifies the subdomain and other channel settings.
* The first part of the landing page URL requires that you previously set up a landing page subdomain as part of the preset you selected.
* To test landing pages, you must have the Publish Messages permission.
* To publish landing pages, you must have the Publish Messages permission.
* You must have test profiles available to be able to preview your messages and send proofs.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Object level access control — Acronym: OLAC — variants: Object Level Access Control
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform

**FAQ:**

* **Why can I not open my published landing page by copy-pasting its URL into a web browser?** You cannot access a landing page this way, even if published. Test it using the preview function instead. Public landing pages are publicly accessible once published.
* **How many subpages can I add to a landing page?** You can add up to 2 subpages, for example a 'thank you' page and an error page.
* **Which permission do I need to test or publish a landing page?** You must have the Publish Messages permission.
* **What can happen when the primary page expires?** You select an action upon page expiry: Redirect URL, Custom page or Browser error.
* **Where can recipients go after the primary page?** Depending on the situation, recipients can see a text, be redirected to another URL or be sent to a subpage: when the form is submitted, when an error occurs or when the page expires. You define the first two in the Call to action section of the Form component, and the last one in the primary page settings.
* **Can I link to the primary page from a subpage?** Yes. You can insert a link to the primary page from any subpage of the same landing page.
* **What happens once my landing page is published?** It is added to the landing page list with the Published status, and it is ready to be used in a Journey Optimizer message that will be sent through a journey.

**Examples:**

* Subpages: you can create a 'thank you' page that will display once the users submit the form, and you can define an error page that will be called if a problem occurs with the landing page.
* Pre-fill form fields with profile information: if a profile has opted in to receive communications about future events, the corresponding checkbox is already selected the next time the landing page is displayed to that profile.
* Link to the primary page: to redirect users who made a mistake and want to subscribe again, you can add a link from the confirmation subpage to the subscription primary page.

**Related pages:**

* To assign custom or core data usage labels to the landing page: [Learn more about Object Level Access Control (OLAC)](/help/using/administration/object-based-access.md)
* To categorize your landing page with Adobe Experience Platform tags: [Search, filter, organize](/help/using/start/search-filter-categorize.md)
* To create landing page presets: [Define landing page presets](/help/using/landing-pages/lp-presets.md)
* For subscription or unsubscription use cases, and to build a journey that sends a confirmation message: [Landing page use cases](/help/using/landing-pages/lp-use-cases.md)
* For data capture use cases: [Get started with landing pages](/help/using/landing-pages/get-started-lp.md)
* To define landing page content: [Design a landing page](/help/using/landing-pages/design-lp.md)
* To define what happens when the form is submitted or when an error occurs: [Define landing page-specific content](/help/using/landing-pages/lp-content.md)
* For the landing page subdomain used in the URL: [Configure landing page subdomains](/help/using/landing-pages/lp-subdomains.md)
* To insert links in a subpage: [Track your messages](/help/using/email/message-tracking.md)
* To create a journey from the landing page: [create a journey](/help/using/building-journeys/journey-gs.md)
* To create test profiles: [create test profiles](/help/using/audience/creating-test-profiles.md)
* For the steps to select test profiles: [Select test profiles](/help/using/content-management/test-profiles.md)
* For landing pages that are publicly accessible once published: [public landing pages](/help/using/landing-pages/lp-anonymous.md)
* To use the published landing page in a Journey Optimizer message sent through a journey: [Get started with journeys](/help/using/building-journeys/journey.md)
* To monitor your landing page impacts through specific reports: [Landing page live report](/help/using/reports/lp-report-live.md)
* If a landing page returns an error code: [Landing page errors](/help/using/landing-pages/landing-page-errors.md)

**Personas:**

* **marketer:** Can create a landing page from Content Management > Landing pages with a title, a preset and the Subscription/Unsubscription or Data Capture type. Can configure the primary page name, content, URL, the Pre-fill form fields with profile information option and an expiry date. Can add up to 2 subpages, such as a 'thank you' page or an error page. Can preview the landing page with test profiles from Simulate content and Open preview, then publish it. The page states that all error alerts must be resolved before publication. Where: "Create a landing page".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Browse to Content Management > Landing pages from the left menu.
* **Success check:** Once your landing page is published, it is added to the landing page list with the Published status.

+++

<!-- ai-section-version: 1 | source-hash: f5d050cf -->
