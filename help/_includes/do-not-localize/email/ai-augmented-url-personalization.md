---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The page explains how to personalize URLs in Journey Optimizer email messages with profile attributes, including complete or base URLs and per-link URL tracking parameters, while keeping links valid and trackable.

**Intents:**

* Personalize a URL in the Email Designer by inserting a link, selecting the personalization icon and adding profile attributes in the personalization editor.
* Use three curly braces (`{{{ ... }}}`) for the dynamic portion of a URL that contains personalization.
* Personalize the entire URL or the base domain of a URL.
* Add or remove accepted domains in Administration > Channels > Email settings > Allowed list - domains, to enable complete or base URL personalization.
* Personalize a URL tracking parameter for an individual link in the Email Designer, to append a recipient-specific parameter to that link.
* Verify the final URL of a link with a personalized tracking parameter by sending a proof.

**Glossary:**

* **Personalized URL:** A URL in a Journey Optimizer email message that uses profile attributes, such as a recipient-specific link or a link with appended dynamic parameters. Personalized URLs take recipients to specific pages of a website, or to a personalized microsite, depending on the profile attributes.
* **Raw output (`{{{ ... }}}`):** Output written with three curly braces, where the value is inserted as-is. It prevents escaping from altering special characters (for example `/` and `+`) in the dynamic portion of a URL.
* **Dynamically generated URLs:** URLs where the entire URL or base domain resolves from a profile attribute at send time.
* **Allowed list - domains** *(product-specific)*: The allowed list of accepted domains for complete or base URL personalization. It ensures that only approved domains are used in personalized URLs and helps prevent unsafe redirects.

**Guardrails:**

* Personalization is only available for External link, Unsubscription link and Opt-Out.
* When editing a personalized URL in the personalization editor, helper functions and audience membership are disabled for security reasons.
* Spaces are not supported in the personalization tokens used inside URLs.
* Only use raw output (`{{{ ... }}}`) with values you trust and that are intended to be URL-safe (for example, values you generate or validate upstream).
* When adding a domain to the allowed list, do not include `https://` or a trailing slash: this causes the domain to be rejected. For example, enter `www.example.com` or `example.com`, not `https://www.example.com/`.
* If you remove a domain that is already in use in a personalized URL, the safety of the link cannot be guaranteed. Make sure to update any personalized URLs that reference this domain before removing it from the allowed list.
* For dynamically generated URLs, Journey Optimizer cannot reliably track clicks, and click data may not appear in journey or campaign reports.
* For dynamically generated URLs, the resolved URL must start with `http` or `https` for every recipient. If it does not, tracking is silently skipped for that link.

**Prerequisites and permissions:**

* To enable complete or base URL personalization, you must first add your accepted domains to the allowed list.
* To view, add or remove domains from the allowed list, you need the Manage messages general settings and the View messages general settings permissions.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Triple curly braces — variants: three curly braces
* Canonical name: Complete or base URL personalization — variants: complete/base URL, personalizing the entire URL or the base domain of a URL
* Do not confuse: "URL tracking" (managed at the channel configuration level, applies to all URLs included in the message content) ≠ "personalized URL tracking parameters" (set for an individual link in the Email Designer).

**FAQ:**

* **Which link types support URL personalization?** Personalization is only available for External link, Unsubscription link and Opt-Out.
* **Why use triple curly braces in personalized URLs?** Three curly braces prevent escaping from altering special characters (for example `/` and `+`) and help avoid broken URLs, incorrect redirects, or tracking issues.
* **What must I do before personalizing a complete or base URL?** You must first add your accepted domains to the allowed list.
* **Why may click data not appear in journey or campaign reports for dynamically generated URLs?** The tracking redirect is applied at design time, before the final URL is known. When the resolved value differs per recipient, the redirect chain breaks and clicks go unrecorded.
* **How can I maintain reliable click tracking for personalized URLs?** Use a fixed base URL and append personalized parameters only, or pre-generate a personalized URL per recipient, store it as a profile attribute, and reference it in your email content.
* **How can I verify the final URL with a personalized tracking parameter?** You can send a proof and select the link in the content of the email once you receive the proof. The URL should display the tracking parameter, which is automatically appended to the end of the URL when the email is sent out.

**Examples:**

* Personalized URLs: `https://www.adobe.com/users/{{{profile.person.name.lastName}}}` and `https://www.adobe.com/users?uid={{profile.person.crmid}}&token={{context.token}}`.
* Triple curly braces in a personalized URL: `<a href="https://example.com/path/{{{profile.person.customSlug}}}?ref={{{context.system.source.id}}}">View details</a>`.
* Complete or base URL personalization: `<a href="{{profile.social.link}}" />`, `<a href="{{profile.social.baseUrl}}/profile" />` and `<a href="https://{{profile.social.baseUrl}}/profile" />`.
* Fixed base URL with a personalized parameter, for reliable click tracking: `https://www.example.com/page?uid={{profile.person.crmid}}`.

**Related pages:**

* To insert a link in the Email Designer: [insert a link](/help/using/email/message-tracking.md)
* For URL tracking managed at the channel configuration level: [URL tracking](/help/using/email/url-tracking.md)
* To select the profile attribute of a URL tracking parameter: [personalization editor](/help/using/personalization/personalization-build-expressions.md)
* To verify the final URL: [send a proof](/help/using/content-management/proofs.md)
* For the permissions needed to manage the allowed list of domains: [Built-in Roles](/help/using/administration/ootb-permissions.md)

**Personas:**

* **marketer:** Can personalize a URL in the Email Designer by inserting a link, selecting the personalization icon and adding profile attributes in the personalization editor. The page states that personalization is only available for External link, Unsubscription link and Opt-Out. Where: "Personalize a URL".

**Onboarding:**

* **Level:** Intermediate, Experienced
* **First minimal step:** In the Email Designer, select an element in the content and insert a link using the contextual toolbar.
* **Success check:** When you send a proof and select the link in the content of the email, the URL should display the tracking parameter.

+++

<!-- ai-section-version: 1 | source-hash: d2a15096 -->
