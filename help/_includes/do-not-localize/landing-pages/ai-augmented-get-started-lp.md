---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page introduces landing pages in Journey Optimizer: when to use them, the setup steps and the sequence to create one, and how Data Capture landing pages capture data from known profiles and from anonymous visitors.

**Intents:**

* Let customers opt in or opt out of marketing communications or a specific service or newsletter from a link in an email or campaign, including subscription lists for targeted services.
* Collect consent before sending communications and send a confirmation email upon opt-in or opt-out.
* Capture or update profile data using forms on Data Capture landing pages, for progressive profiling, preferences, registrations, and similar scenarios.
* Publish a public landing page that anonymous visitors can open from a shared URL.
* Create and configure a landing page, design it, test and publish it, and add the landing page URL to an email, campaign, or journey action so customers can reach it.
* Redirect users to a dedicated web form without building an external page outside of Journey Optimizer, and build responsive landing pages using the Journey Optimizer content design capabilities.

**Glossary:**

* **Landing page** *(product-specific)*: A standalone web page that a user is directed to after clicking through from an email, a website, an ad, or any other digital location.
* **Landing page preset** *(product-specific)*: Defines the subdomain and other settings applied to your landing pages.
* **Data Capture landing page** *(product-specific)*: A landing page that lets you embed published forms so visitors can submit attributes that are written to your Adobe Experience Platform dataset through the streaming connection configured in your form preset.
* **Public landing page** *(product-specific)*: A landing page that anonymous visitors can open from a shared URL and use to submit data to a non-profile enabled dataset.

**Guardrails:**

* Public landing pages are in Limited Availability.
* For known profiles, data capture through landing page forms is supported for existing profiles identified in Adobe Experience Platform.

**Prerequisites and permissions:**

* Configure a subdomain dedicated to hosting your landing pages before creating a landing page.
* Create a landing page preset before creating a landing page.
* For subscription use cases, a subscription list is required if you want customers to subscribe to or unsubscribe from a specific service.
* For data capture use cases, a form is required when you want to embed a form on a Data Capture landing page and send submissions to Experience Platform.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Experience Platform, Platform

**FAQ:**

* **What is a landing page?** A standalone web page that a user is directed to after clicking through from an email, a website, an ad, or any other digital location.
* **What setup steps come before creating a landing page?** Configure a subdomain and create a landing page preset. Create a subscription list for subscription use cases, and create a form for data capture use cases.
* **Can a Data Capture landing page capture data from visitors who are not identified?** Yes. You can publish a Data Capture landing page on a public URL to capture data from visitors who are not identified.
* **How do customers reach a landing page?** Add the landing page URL to an email, campaign, or journey action so customers can reach it.
* **How quickly are preference center updates reflected in the profile?** For the preference center update use case, changes are typically reflected in the Experience Platform profile within about 15 minutes.

**Examples:**

* Progressive profile enrichment (known profiles): collect additional attributes from known customers, such as phone number, date of birth, or location, through a personalized landing page to enrich their existing Experience Platform profile for segmentation and personalization.
* Preference center update (known profiles): allow known subscribers to manage their communication preferences (channel, topic interests).
* Event or webinar registration (known profiles): capture event-specific data from known profiles on a registration page, update the profile with registration attributes, and trigger a confirmation journey.
* Loyalty or program enrollment (known profiles): let existing customers enroll in loyalty programs or membership tiers by submitting additional details, enriching the profile for downstream targeting.
* Competition or contest entry (known profiles): let known customers enter competitions or sweepstakes, and write entry-specific details (answers, preferences, or declarations) to the profile to support eligibility, winner selection, and follow-up journeys.
* Event or webinar sign-up (public landing pages): collect registrations from visitors who open a public link shared on your website, on social channels, or in a campaign.
* Survey or feedback collection (public landing pages): gather answers or feedback from visitors who are not necessarily identified in Experience Platform.
* Open competition entry (public landing pages): let anyone with the link enter a competition or sweepstakes, and collect the entry details in a dataset.

**Best practices:**

* For data capture from known profiles, the landing page should be opened from a personalized link (for example from an email campaign) so the profile identity can be resolved when the page loads.
* When a Data Capture landing page is published on a public URL for anonymous visitors, Adobe strongly recommends using a non-profile enabled dataset, so that the data does not create or enrich any profile.

**Related pages:**

* For step-by-step examples covering subscription management, confirmation emails, and data capture scenarios: [landing page use cases](/help/using/landing-pages/lp-use-cases.md)
* To publish a public landing page for anonymous visitors: [Learn more about public landing pages](/help/using/landing-pages/lp-anonymous.md)
* To configure a subdomain for hosting landing pages: [Configure landing page subdomains](/help/using/landing-pages/lp-subdomains.md)
* To create a landing page preset: [Define landing page presets](/help/using/landing-pages/lp-presets.md)
* To create a subscription list: [Create subscription lists](/help/using/landing-pages/subscription-list.md)
* To create and embed forms in a landing page: [Use forms in your landing pages](/help/using/landing-pages/lp-forms.md)
* To create, configure, test and publish a landing page: [Create landing pages](/help/using/landing-pages/create-lp.md)
* To design the page content and form: [Design a landing page](/help/using/landing-pages/design-lp.md)
* To add the landing page URL to a message: [Track your messages](/help/using/email/message-tracking.md)
* For landing page reporting: [Reporting](/help/using/reports/lp-report-live.md)

**Personas:**

* **marketer:** Can create and configure a landing page by selecting a preset, setting up the primary page, and adding any required subpages. Can design the page content and form using the Journey Optimizer drag-and-drop editor. Can preview the page, test form behavior, then publish it to make it live. Can add the landing page URL to an email, campaign, or journey action so customers can reach it. Where: "Create the landing page".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Configure a subdomain dedicated to hosting your landing pages.

+++

<!-- ai-section-version: 1 | source-hash: 89b98fd4 -->
