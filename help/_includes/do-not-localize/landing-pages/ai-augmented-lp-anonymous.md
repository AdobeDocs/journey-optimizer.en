---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Public landing pages are landing pages published on a public URL that anyone can open, so that anonymous visitors can fill in a form and submit data, preferably to a non-profile enabled dataset.

**Intents:**

* Create a public landing page by selecting Data Capture as the type of landing page and making sure the Require identified users option is disabled in the Access settings section.
* Embed a published form in a public landing page, preferably a form linked to a non-profile enabled dataset.
* Check that a published landing page is public by copying and pasting its URL into a browser window.
* Share the public URL anywhere, such as in emails, SMS messages, or on your website, and use it for external marketing campaigns.
* Add tracking parameters to the URL of a public landing page to track clicks from a message.

**Glossary:**

* **Public landing page** *(product-specific)*: A landing page published on a public URL that anyone can open. Visitors can fill in a form on the page and submit data.
* **Require identified users** *(product-specific)*: An option in the Access settings section of a landing page. When it is enabled, only identified profiles can access the page. When it is disabled, the page is accessible to anonymous visitors.
* **Data Capture landing page** *(product-specific)*: The type of landing page to select for a public landing page. Only Data Capture landing pages let you embed a specific form.

**Guardrails:**

* Reporting is not supported for public landing pages.
* Managing allowed IPs is not supported for subdomains used for public landing pages.
* As for other landing pages, public landing pages cannot be copied to another sandbox using Sandbox tooling.
* Because anonymous visitors are not identified, do not use personalization based on profile data in the content of a public landing page.
* The form must include all required root-level fields of the dataset schema so that ingestion succeeds in Adobe Experience Platform. Overriding these mandatory fields in the form configuration causes ingestion to fail.

**Prerequisites and permissions:**

* Before creating a public landing page, make sure that the subdomain you want to use for your landing pages has been migrated to Cloudflare. This applies when you reuse a landing page subdomain that you already configured.
* Before creating a public landing page, make sure that a landing page preset exists for that subdomain.
* Before creating a public landing page, make sure that a form preset linked to a dataset exists.
* Before creating a public landing page, make sure that a form has been created and published from that form preset.

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Do not confuse: "Public landing pages" ≠ "Landing pages for known profiles". Visitors typically open landing pages for known profiles from a personalized link, for example from an email, so that the visitor's profile can be identified, and submissions enrich existing profiles. Landing pages for known profiles use a subdomain delegated to Adobe, while public landing pages use a subdomain migrated to Cloudflare.
* Do not confuse: "Non-profile enabled dataset" ≠ "Profile-enabled dataset". With a non-profile enabled dataset, data submitted through a public landing page is stored in the dataset, is not added to any profile, and submissions do not create or enrich profiles.

**FAQ:**

* **Who can open a public landing page?** Once the landing page is published, anyone with the URL can open it.
* **How do I make a landing page accessible to anonymous visitors?** In the Access settings section, make sure the Require identified users option is disabled.
* **Where is the data submitted through a public landing page sent?** When visitors submit the form, the data is sent to the dataset defined in the form preset. With a non-profile enabled dataset, it is not added to any profile, and it is up to you to decide how to use this data outside of Journey Optimizer.
* **When is submitted form data available?** Allow up to 15 minutes for the data to be processed and available for use.
* **Is reporting available for public landing pages?** No. Reporting is not supported for public landing pages.
* **How long does publishing a public landing page take?** Publishing can take some time. You are notified when the landing page is published.

**Best practices:**

* Recommendation: Adobe strongly recommends using a non-profile enabled dataset for public landing pages. Public landing pages are not meant to create or enrich profiles. With a profile-enabled dataset, many lead profiles might be created unnecessarily and existing profiles might be corrupted.

**Related pages:**

* To migrate the subdomain of your landing pages to Cloudflare: migrated to Cloudflare (landing-pages/lp-subdomains.md)
* To create the landing page preset for the subdomain: landing page preset (landing-pages/lp-presets.md)
* To create a form preset, a form, and define what happens when visitors submit the form: form preset (landing-pages/lp-forms.md)
* For the only landing page type that lets you embed a specific form: Data Capture landing pages (landing-pages/get-started-lp.md)
* To design the content of the page: Learn more about the landing page designer (landing-pages/design-lp.md)
* To define a page expiry date and to test the page with Preview & test: Create a landing page (landing-pages/create-lp.md)
* To track clicks from a message: add tracking parameters (email/message-tracking.md)
* About managing allowed IPs, which is not supported for public landing page subdomains: Managing allowed IPs (configuration/waf-ip-allowlist.md)
* About copying objects to another sandbox with Sandbox tooling: copied to another sandbox (configuration/copy-objects-to-sandbox.md)
* For an overview of landing pages: Get started with landing pages (landing-pages/get-started-lp.md)
* For landing page subdomains: Configure landing page subdomains (landing-pages/lp-subdomains.md)

**Personas:**

* **marketer:** Can create a public landing page from Content Management > Landing pages by selecting Data Capture as the type of landing page. Can make sure the Require identified users option is disabled in the Access settings section, so that the page is accessible to anonymous visitors. Can select a published form in the Embed form section, preferably one linked to a non-profile enabled dataset. Can define in the Follow up type section what happens when visitors submit the form. Can save the page, test it with Preview & test, then publish it. The page states that only Data Capture landing pages let you embed a specific form. Where: "Create a public landing page".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Browse to Content Management > Landing pages from the left menu, then select Create landing page.
* **Success check:** You are notified when the landing page is published.
* **Previous:** When the landing page subdomain you already configured and want to reuse has not been migrated to Cloudflare: migrated to Cloudflare (landing-pages/lp-subdomains.md); When no landing page preset exists for the subdomain you want to use: landing page preset (landing-pages/lp-presets.md)

+++

<!-- ai-section-version: 1 | source-hash: 53f30298 -->
