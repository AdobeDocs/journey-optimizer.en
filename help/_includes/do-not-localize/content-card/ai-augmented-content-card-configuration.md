---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to create a Content card channel configuration and define its surface so you can deliver content cards to the right web or app location.

**Intents:**

* Create a channel configuration with the Content card channel selected from the Channels > General settings > Channel configurations menu.
* Understand how a surface URI is built from its Type, Property and Container sections.
* Specify a Page URL to apply changes to a single web page, or create a Pages matching rule to target multiple URLs that match the rule.
* Enter or select the App id, Location or path inside the app and Preview URL for iOS and Android.
* Select Marketing action(s) to associate consent policies to the messages using the configuration.
* Assign custom or core data usage labels to the configuration by selecting Manage access.

**Glossary:**

* **Content card experience configuration** *(product-specific)*: Any entity designed for user or system interaction, which is uniquely identified by a URI.
* **Surface URI** *(product-specific)*: The URI of a surface, composed of a Type (for example web, mobileapp, atm, kiosk, tvcd or service), a Property (page URL or app bundle) and a Container (location on the page or app activity).
* **Wildcard surface** *(product-specific)*: A surface that matches a variety of client-surface definitions, for example a hero image location on every page of a website (`web://mydomain.com/*#hero_image`).
* **Pages matching rule** *(product-specific)*: A rule that targets multiple URLs that match the specified rule, for example to update a hero banner across all pages of a website.
* **Location or path inside the app** *(product-specific)*: A field to enter or select for iOS and Android, together with the App id and Preview URL.

**Guardrails:**

* Configuration names must begin with a letter (A-Z) and can only contain alpha-numeric characters, plus the underscore `_`, dot `.` and hyphen `-` characters.
* For iOS and Android, the Location or path inside the app value must match the location string the app passes to the Mobile SDK when it requests content cards (for example, in the `updatePropositionsForSurfaces` call).
* Journey Optimizer delivers the card only if both surface URIs match.

**Terminology:**

* Canonical name: Object level access control — Acronym: OLAC — variants: Object Level Access Control

**FAQ:**

* **Which sections make up a surface URI?** A surface URI is composed of a Type, a Property (page URL or app bundle) and a Container (location on the page or app activity).
* **How can a content card configuration target several pages of a website?** For Web, create a Pages matching rule to target multiple URLs that match the specified rule, instead of a Page URL that applies changes to a single page exclusively.
* **How is the surface URI of a mobile app built?** The Mobile SDK combines the location string your app passes when it requests content cards with your app bundle ID, for example `mobileapp://com.vendor.bundle/#home_banner`.
* **What happens when a marketing action is selected in the configuration?** All consent policies associated with the marketing action are leveraged in order to respect the preferences of your customers.
* **Which characters can a configuration name contain?** Names must begin with a letter (A-Z) and can contain alpha-numeric characters, underscore `_`, dot `.` and hyphen `-` characters.

**Examples:**

* Web surface URI: `web://domain.com/path/page.html#element` represents an individual element within a specific page of a specific domain, such as hero_banner, top_nav, menu or footer.
* iOS app surface URI: `mobileapp://com.vendor.bundle/activity#element` represents a specific element within a native app activity, such as a button or other view element.
* Android app surface URI: `mobileapp://com.vendor.bundle/#element` represents a specific element within a native app.
* Wildcard web surface URI: `wildcard:web://domain.com/*#element` represents an individual element in each of the pages under a specific domain; `wildcard:web://*domain.com/*#element` represents it in each of the pages under all domains that end with "domain.com".
* Other device types: `desktop://com.vendor.bundle/#element`, `tvcd://com.vendor.bundle/#element`, `service://servicename/#element`, `kiosk://location/screen#element` and `atm://location/screen#element`.

**Related pages:**

* To assign custom or core data usage labels to the configuration: [Learn more about Object Level Access Control (OLAC)](/help/using/administration/object-based-access.md)
* To associate consent policies to messages through marketing actions: [Work with consent policies](/help/using/action/consent.md#surface-marketing-actions)
* To create a Pages matching rule for Web: [Configure your web experiences](/help/using/web/web-configuration.md)

**Personas:**

* **admin:** Can create a channel configuration with the Content card channel selected from the Channels > General settings > Channel configurations menu. Can assign custom or core data usage labels to the configuration by selecting Manage access. Can select Marketing action(s) to associate consent policies to the messages using this configuration. Can specify a Page URL or create a Pages matching rule for Web. Can enter or select the App id, Location or path inside the app and Preview URL for iOS and Android. The page states that names must begin with a letter (A-Z) and can only contain alpha-numeric characters, plus underscore, dot and hyphen characters. Where: "Create a content card configuration".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Access the Channels > General settings > Channel configurations menu, then select Create channel configuration.
* **Success check:** You can now select your configuration when creating your Content card experience.

+++

<!-- ai-section-version: 1 | source-hash: 951a90f6 -->
