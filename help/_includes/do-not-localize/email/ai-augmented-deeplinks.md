---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to author deep links in email and Mobile message content, configure them in Journey Optimizer, and handle the tracked links in iOS and Android apps so recipients land on the intended in-app screen.

**Intents:**

* Insert a deep link in an email with the Email Designer or with the HTML snippet in the personalization editor (code).
* Insert a deep link in Mobile message content with the Url helper function in the personalization editor.
* Delegate the subdomain where deep linking is enabled and contact Adobe Customer Care or your Adobe representative to host the AASA and assetLinks.json files on it.
* Implement universal link handling in an iOS app and app link handling in an Android app that resolve the `mclick` URL and route to the final URL.
* Diagnose a deep link that does not open the app or does not navigate to the expected screen.

**Glossary:**

* **Deep link:** a link that takes recipients from an email or mobile message to a specific screen or piece of content in your mobile app, without routing them through a web browser or an app store.
* **Universal links (iOS) and app links (Android):** HTTPS-based deep links; in a typical HTTPS setup, a single URL can open a specific screen in the app when it is installed, or the website as a fallback when it is not installed.
* **Tracked URL (`/ee/v1/mclick/*`)** *(product-specific)*: the URL used by tracked deep link clicks, which Adobe hosts and resolves; Journey Optimizer uses it for iOS and Android deep linking to ensure compatibility and click tracking.
* **AASA file:** the file hosted on your delegated subdomain for iOS.
* **assetLinks.json file:** the file hosted on your delegated subdomain for Android.
* **`Location` header:** the response header the app reads after it performs a GET on the `mclick` URL; it carries the final URL used for routing.
* **Url helper function** *(product-specific)*: the personalization editor helper used to author deep links in Mobile message content.

**Guardrails:**

* The app must perform a GET on the `mclick` URL and read the `Location` header, then route based on the final URL (iOS); on Android, the app must call the `mclick` URL and use the `Location` header to determine the final destination.
* On iOS, do not simply open the `mclick` URL in Safari; that defeats the purpose of deep linking.
* For non-tracked links, the URL is not rewritten through Adobe systems: you must configure universal links or app links on your own domains and hosting so those links open your app as intended.

**Prerequisites and permissions:**

* Deep links will not work unless you have completed the configuration steps in Journey Optimizer and the mobile app implementation steps for iOS and Android.
* A delegated subdomain where deep linking is enabled.
* The AASA file (iOS) and the assetLinks.json file (Android) hosted on your subdomain: contact Adobe Customer Care or your Adobe representative with the delegated subdomain and the app bundle ID for iOS, and with the delegated subdomain, the app bundle ID and the SHA-256 certificate fingerprint for Android.
* For the Email Designer option, make sure link tracking is enabled.

**Applicability:**

* The configuration section applies when you use universal links (iOS) and app links (Android) (HTTPS-based deep links).
* Deep linking through Adobe infrastructure applies when link tracking is enabled for your message: in the email tracking settings, or in the Actions tracking section for Mobile campaigns.

**Terminology:**

* Canonical name: deep link — variants: Deeplink (the option you choose after Insert link in the Email Designer contextual toolbar), `DEEPLINK` (the value in the HTML snippet and in the Url helper syntax).
* Do not confuse: `/ee/v1/mclick/` URLs (tracked deep link clicks that the app resolves through the `mclick` flow) ≠ `/ee/v1/click/` URLs (open in the device's default web browser, standard click tracking behavior).
* Do not confuse: custom URL scheme (for example `appname://path`) ≠ universal link or app link (`https://`).

**FAQ:**

* **What happens if the app is not installed?** If the same HTTPS URL can be served by your website, the link can open a web page as a fallback; configure your web destination and routing accordingly.
* **I have one app but different subdomains for the organization. Should I request AASA and assetLinks.json for each subdomain?** Yes. If you want deep linking on every delegated subdomain, request AASA and `assetlinks.json` configuration for each subdomain that should support the feature.
* **Should the URL use a deep linking format such as `appname://path`?** You can use a custom URL scheme, but the recommended approach is a universal link or app link (`https://`), which matches the HTTPS-based setup on this page.
* **Will UTM parameters on the URL be available in the mobile app for analytics?** Yes. UTM parameters you configure in Journey Optimizer are included in the final URL returned in the `Location` header when your app performs a GET on the `mclick` URL.
* **How should we test end to end?** Create a proof with a deep link, select it on iOS and Android devices (installed and not installed scenarios), then validate the final email or mobile message link value (host/path/query), the OS-level association (if using universal links or app links) and the in-app routing outcome.
* **How do I safely include special characters in parameters?** URL-encode query parameter values. This reduces delivery and rendering issues and helps prevent parsing errors in your app.

**Troubleshooting:**

* **The app does not open when I tap the deep link.** Verify the URL matches the host and path patterns your app is registered to handle, including tracked click paths when link tracking is enabled (for example paths under `/ee/v1/mclick/`). For iOS universal links and Android app links, confirm domain association (AASA / `assetlinks.json`) is correctly configured and reachable. Test on a real device (simulators and emulators can behave differently for link association).
* **The app opens but does not navigate to the expected screen.** Confirm the app-side router correctly parses the URL path and query, check URL encoding (reserved characters should be URL-encoded), and validate that parameter names and values match what the router expects.

**Examples:**

* Email, personalization editor (code): an `<a>` tag with `class="arc-link"`, `data-nl-type="DEEPLINK"`, `data-tracking-type="DEEPLINK"` and `href="<<deeplink_url>>"`; replace `<<deeplink_url>>` with your deep link URL and use a unique `id` for each block to avoid conflicts.
* Mobile message: `{{url originalUrl='<<url>>' type='DEEPLINK' action='CLICK'}}`, with `<<url>>` replaced by your deep link URL.
* iOS: Associated Domains entries for your delegated subdomains, for example `applinks:www.mybusiness.com` and `applinks:data.email.mybusiness.com`; the handler only handles URLs whose host is `data.email.mybusiness.com` and whose path starts with `/ee/v1/mclick`.
* Android: an App Link intent filter with `android:autoVerify="true"`, `android:scheme="https"`, `android:host="data.email.mybusiness.com"` and `android:pathPrefix="/ee/v1/mclick"`.
* Routing: a final URL such as `https://www.mybusiness.com/dashboard/offers/coupons` is mapped to the coupons offers screen of the app.

**Best practices:**

* Use stable paths: prefer routes that are resilient to app UI changes (for example `/account/orders` instead of `/tab/3/view/2`).
* Account for tracked paths: when link tracking is enabled, the clicked link may use tracked path patterns (for example `/ee/v1/mclick/`); make sure your router can parse the final URL after resolving the tracked link.
* Keep parameters predictable: define a consistent parameter scheme (for example `?orderId=12345`).
* Avoid sensitive data in URLs: do not put secrets or personal data directly into the deep link URL.
* Test your deep link: send a proof and select the deep link on a device where the app is installed.
* Validate on real devices: universal links and tracked-link resolution behaviors are more reliable to validate on physical devices rather than simulators.
* Keep app initialization in mind: app links and universal links behavior is most reliable after the app has been installed and opened at least once.
* On Android, use `followRedirects(false)` so you control redirect handling and can log analytics accurately if needed.
* Routing logic is app-specific; define a clear mapping from URLs to screens.

**Related pages:**

* To enable link tracking for an email or insert links in the Email Designer: [link tracking is enabled](/help/using/email/message-tracking.md)
* To author deep links in Mobile message content with the helper function: [Url](/help/using/personalization/functions/helpers.md)
* To use tracked deep link clicks in content experiments run on the message: [content experiments](/help/using/content-management/content-experiment.md)

**Personas:**

* **marketer:** Can insert a deep link in an email by selecting a text, button or image, then Insert link and Deeplink in the Email Designer. Can author deep links in Mobile message content with the Url helper function, then send a proof and select the deep link on a device where the app is installed. The page states that for the Email Designer option, you make sure link tracking is enabled. Where: "Authoring deep links".
* **developer:** Can insert the deep link HTML snippet with data-nl-type and data-tracking-type set to DEEPLINK, and implement iOS and Android handlers for /ee/v1/mclick URLs. The page states that the app must perform a GET on the mclick URL, read the Location header, then route based on the final URL. Where: "Mobile app implementation".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** In Journey Optimizer, delegate the subdomain where deep linking is enabled.
* **Success check:** When recipients select the deep link, they are taken directly to the intended in-app content.
* **Previous:** Before inserting a deep link with the Email Designer, make sure link tracking is enabled: [link tracking is enabled](/help/using/email/message-tracking.md)

+++

<!-- ai-section-version: 1 | source-hash: 1bf0f249 -->
