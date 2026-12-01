---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to author deep links in email and Mobile message content, configure them in Journey Optimizer, and handle the tracked links in iOS and Android apps so recipients land on the intended in-app screen.

**Intents:**

* Insert a deep link in an email with the Email Designer, by selecting Insert link in the contextual toolbar and choosing Deeplink.
* Insert a deep link directly into the HTML of an email in the personalization editor (code) with an anchor that uses `data-nl-type="DEEPLINK"` and `data-tracking-type="DEEPLINK"`.
* Insert a deep link in Mobile message content with the Url helper function, using `type='DEEPLINK'` and `action='CLICK'`.
* Delegate the subdomain where deep linking is enabled and contact Adobe Customer Care or your Adobe representative to host the AASA file for iOS and the assetLinks.json file for Android on that subdomain.
* Implement Universal Links in an iOS app (Associated Domains in Xcode) and App Links in an Android app (an intent filter with `android:autoVerify="true"`), then resolve the tracked `mclick` URL and route to the final URL.

**Glossary:**

* **Deep link:** A link that takes recipients from an email or mobile message to a specific screen or piece of content in your mobile app, without routing them through a web browser or an app store.
* **Tracked deep link URL (`/ee/v1/mclick/*`)** *(product-specific)*: The URL used by tracked deep link clicks. Adobe hosts and resolves these URLs. Journey Optimizer supports deep linking for both iOS and Android using these tracked URLs to ensure compatibility and click tracking.
* **Universal links (iOS) and app links (Android):** HTTPS-based deep links. With them, a single URL can open a specific screen inside your mobile app when the app is installed, or open your website as a fallback when the app is not installed.
* **`Location` header:** The header the app reads from the response to a GET on the `mclick` URL to get the final URL to route to.
* **Url helper function** *(product-specific)*: The helper function of the personalization editor used to author deep links in Mobile message content.

**Guardrails:**

* The app must perform a GET on the `mclick` URL and read the `Location` header, then route based on the final URL. This applies to iOS and Android.
* Do not simply open the `mclick` URL in Safari; that defeats the purpose of deep linking.
* For non-tracked links, the URL is not rewritten through Adobe systems. You must configure universal links or app links on your own domains and hosting so those links open your app as intended.

**Prerequisites and permissions:**

* Deep links will not work unless you have completed the configuration steps in Journey Optimizer and the mobile app implementation steps for iOS and Android.
* For the Email Designer option, make sure link tracking is enabled.

**Applicability:**

* The configuration steps in Journey Optimizer apply when you use universal links (iOS) and app links (Android).
* Deep linking through Adobe infrastructure applies when link tracking is enabled for your message: in the email tracking settings, or in the Actions tracking section for Mobile campaigns.

**Terminology:**

* Canonical name: Deep link — variants: deeplink, Deeplink, DEEPLINK
* Canonical name: Mobile message — variants: SMS
* Canonical name: Universal links — variants: Universal Links
* Canonical name: App links — variants: App Links, App Link
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Do not confuse: `/ee/v1/mclick/` URLs ≠ `/ee/v1/click/` URLs. An `/ee/v1/click/` URL opens in the default web browser of the device (standard click tracking behavior), rather than being handled as an app deep link through the `mclick` flow.
* Do not confuse: a custom URL scheme (for example `appname://path`) ≠ a universal link or app link (`https://`). You can use a custom URL scheme, but the recommended approach is a universal link or app link.

**FAQ:**

* **What details do I send to Adobe to host the AASA and assetLinks.json files?** For iOS (AASA): the delegated subdomain and the app bundle ID. For Android (assetLinks.json): the delegated subdomain, the app bundle ID and the SHA-256 certificate fingerprint.
* **I have one app but different subdomains for the organization. Should I request AASA and assetLinks.json to be created for each subdomain?** Yes. If you want deep linking on every delegated subdomain, request AASA and `assetlinks.json` configuration for each subdomain that should support the feature.
* **What happens if the app is not installed?** If the same HTTPS URL can be served by your website, the link can open a web page as a fallback when the app is not installed.
* **Are deep link clicks tracked?** When link tracking is enabled for your message, Journey Optimizer continues to track these clicks, includes them in reporting, and can use them in content experiments if you run them on the message.
* **Will UTM parameters on the URL be available in the mobile app for analytics?** Yes. UTM parameters you configure in Journey Optimizer are included in the final URL returned in the `Location` header when your app performs a GET on the `mclick` URL.
* **How should we test end-to-end?** Create a proof with a deep link and click it on iOS and Android devices, with the app installed and not installed. Validate the final email or mobile message link value (host/path/query), the OS-level association (if using universal links or app links) and the in-app routing outcome.

**Troubleshooting:**

* **The app does not open when I tap the deep link:** Verify that the URL matches the host and path patterns your app is registered to handle, including tracked click paths when link tracking is enabled (for example paths under `/ee/v1/mclick/`). For iOS universal links and Android app links, confirm that domain association (AASA or `assetlinks.json`) is correctly configured and reachable. Test on a real device (simulators and emulators can behave differently for link association).
* **The app opens but does not navigate to the expected screen:** Confirm that the app-side router correctly parses the URL path and query. Check URL encoding: reserved characters should be URL-encoded. Validate that parameter names and values match what the router expects.

**Examples:**

* Mobile message deep link syntax: `{{url originalUrl='<<url>>' type='DEEPLINK' action='CLICK'}}`, where `<<url>>` is replaced with your actual deep link URL.
* Email deep link in the personalization editor (code): replace `<<deeplink_url>>` in the snippet with your actual deep link URL and use a unique `id` for each block to avoid conflicts.
* iOS Associated Domains entries for delegated subdomains: `applinks:www.mybusiness.com` and `applinks:data.email.mybusiness.com`.

**Best practices:**

* Recommended: use stable paths, routes that are resilient to app UI changes (for example `/account/orders` instead of `/tab/3/view/2`).
* Recommended: when link tracking is enabled, account for tracked path patterns (for example `/ee/v1/mclick/`) and make sure your router can parse the final URL after resolving the tracked link.
* Recommended: keep parameters predictable with a consistent parameter scheme (for example `?orderId=12345`).
* Recommended: do not put secrets or personal data directly into the deep link URL.
* Recommended: test your deep link by sending a proof and clicking the deep link on a device where the app is installed.
* Recommended: validate on real devices; universal links and tracked-link resolution behaviors are more reliable to validate on physical devices rather than simulators.
* Recommended: URL-encode query parameter values. This reduces delivery and rendering issues and helps prevent parsing errors in your app.
* Recommended: keep app initialization in mind; App Links and Universal Links behavior is most reliable after the app has been installed and opened at least once.
* Recommended: in Android, use `followRedirects(false)` so you control redirect handling and can log analytics accurately if needed, and define a clear mapping from URLs to screens.

**Related pages:**

* To enable link tracking for email: link tracking is enabled (email/message-tracking.md)
* To insert links in the Email Designer: Learn more on inserting links (email/message-tracking.md)
* To author deep links in Mobile message content: Url (personalization/functions/helpers.md)
* To add links to mobile content: Design a Mobile message (mobile/design-mobile.md)
* To delegate the subdomain where deep linking is enabled: Delegate a subdomain (configuration/delegate-subdomain.md)
* To use tracked deep link clicks in experiments: content experiments (content-management/content-experiment.md)

**Personas:**

* **marketer:** Can insert a deep link in an email with the Email Designer by selecting the text, button or image to link, then Insert link, then Deeplink. The page states that deep links will not work unless the configuration and mobile app implementation steps are completed. Where: "Email".
* **developer:** Can add Associated Domains entries for delegated subdomains in Xcode, for example `applinks:data.email.mybusiness.com`. Can handle Universal Links in the app and get the original link from the response header. The page states that the app must perform a GET on the `mclick` URL, read the `Location` header, then route based on the final URL. Where: "iOS (Universal Links)".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** In Journey Optimizer, delegate the subdomain where deep linking is enabled.
* **Success check:** When recipients click the deep link, they are taken directly to the intended in-app content.
* **Previous:** Before inserting a deep link with the Email Designer, make sure link tracking is enabled: link tracking is enabled (email/message-tracking.md)

+++

<!-- ai-section-version: 1 | source-hash: b5c49494 -->
