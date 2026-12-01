---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page gives sample vendor configurations for Adobe Journey Optimizer Integrations, with prerequisites and a configuration procedure for each vendor pattern, and limitations and sample integration fields for most of them.

**Intents:**

* Find the sample configuration of a vendor through the Quick navigation groups: Content management system; Loyalty and rewards; Templates, personalization and recommendations; Data, weather, and operations; Reviews, consent, and social.
* Create an integration for a vendor in Journey Optimizer from Configurations > Manage, by selecting Create Integration.
* Configure the endpoint, HTTP method, authentication and parameters of a vendor integration, paste a sample JSON response so fields can be detected and mapped, and select the fields required for personalization.
* Use the Sample integration fields of a vendor (URL, HTTP method, path parameters, headers, query parameters, authentication) as example values for the integration request, and confirm those values with the vendor documentation for your environment.
* After you activate the Adobe Target Recommendations integration, add the integration in content authoring and use Adobe Target data in message templates.

**Glossary:**

* **Sample integration fields:** The tables that list example values for a vendor integration request. *(product-specific)*
* **Response Payload:** In the Sample integration fields, the field where you select and configure the desired response fields for use during authoring, based on the API response. *(product-specific)*
* **Policy:** In the Sample integration fields, the field where you configure policy level details as per your need. *(product-specific)*
* **Contentful:** A headless CMS for structured entries and assets over REST or GraphQL, so Journey Optimizer can pull content at send or open time.
* **Salsify:** A PIM with APIs for products, channels, and digital assets.
* **Contentstack:** A headless CMS; REST delivery is typical for JSON field mapping in Journey Optimizer.
* **Akeneo PIM:** Exposes REST APIs for products, attributes, and media.
* **Voucherify:** Provides promotions and loyalty REST APIs (campaigns, vouchers, loyalty programs).
* **Talon.One:** A promotion and loyalty rules engine with REST APIs for sessions, effects, and profiles.
* **Antavo:** An enterprise loyalty platform with REST APIs for members, rewards, and events.
* **Stensul:** An email creation platform for approved templates; Journey Optimizer can consume template metadata and structured regions through its API.
* **AccuWeather:** Exposes forecast and location REST APIs so messages can include weather-aware snippets.
* **RevenueCat:** Provides subscription status and entitlements APIs for apps.
* **Bynder:** A DAM with REST APIs; integrations commonly use OAuth 2.0 for read-only metadata or asset URLs.

**Guardrails:**

* Customers are responsible for ensuring that their use of the AJO Integrations feature and any associated third-party vendors or integrations complies with all applicable laws and regulations, such as HIPAA.
* Each third-party vendor configuration example was independently tested by Adobe as an example pattern and is not maintained by or formally supported by that vendor. The Adobe Target Recommendations configuration is an illustrative pattern tested by the Adobe Journey Optimizer team.
* For Contentful, write-back or two-way synchronization is outside the scope of the example.
* For Sitecore, hostnames and paths vary by Sitecore product, and OAuth access tokens, refresh, and lifetimes must follow Sitecore security policy.
* For Salsify, attribute visibility can be limited by Salsify role permissions.
* For Contentstack, the pattern uses REST JSON for field mapping; GraphQL delivery follows a different integration path. Preview and published flows are not interchangeable.
* For Akeneo, write operations are outside the scope of typical read-only personalization examples.
* For Magnolia, REST delivery URLs depend on installed Magnolia modules and configuration.
* For Voucherify, application-level rate limits apply. Avoid exposing internal promotion or campaign identifiers in customer-facing errors or message content.
* For Talon.One, session-heavy flows may require careful mapping to the Integrations request model. Observe Talon.One rate limits and idempotency guidance.
* For Antavo, customer PII must be handled under Antavo agreements and your privacy policies.
* For Salesforce Loyalty, Salesforce API limits and OAuth token refresh must be designed into your integration, and field-level security and sharing rules govern which fields appear in API responses.
* For Capillary, authentication schemes and regional hosts vary by deployment.
* For Stensul, in-place WYSIWYG editing of Stensul templates inside Journey Optimizer is not covered on this page, and large or complex HTML in template payloads may require security review and sanitization.
* For Marigold, endpoints vary by Marigold product, and personal data in responses must comply with your DPA and retention policies.
* For AccuWeather, observe AccuWeather rate limits and recommended caching. Resolving `locationKey` often requires a separate geolocation or city-search request before forecast calls.
* For ShipStation, do not expose ShipStation API keys in message content; keep credentials in the integration configuration only.
* For RevenueCat, protect secret API keys and follow your rotation policies. Subscription and entitlement data is sensitive: meet privacy and consent requirements.
* For Bynder, pagination and OAuth token refresh must follow Bynder's API rules.
* For Trustpilot, use of Trustpilot data must comply with Trustpilot branding and data-use policies, and rate limits apply to review summary and related endpoints.
* For Bazaarvoice, display of ratings and reviews must follow Bazaarvoice content policies, and rate limits and caching rules apply per API key.
* For OneTrust, consent and preference data are highly regulated, and API paths and payloads differ by OneTrust product.
* For Meta, short-lived access tokens require a renewal or long-lived strategy suited to server-side integrations. Comply with Meta Platform Terms; do not log tokens or other secrets in message payloads.
* For Aprimo, Aprimo field-level security must align with the attributes you map in Journey Optimizer.
* For Epsilon (Epsilon3), endpoints and hosts are customer-specific. Do not deploy without documentation from your Epsilon account team.

**Prerequisites and permissions:**

* Admin access in Journey Optimizer is listed as a prerequisite in every vendor pattern except Capillary.
* Contentful: a Contentful space with Delivery API access and a read-oriented API key, and clear content types and field IDs.
* Contentstack: stack API key, delivery token, environment name, and content type UIDs.
* Akeneo: PIM base URL and OAuth client, and a product UUID or identifier strategy.
* Voucherify: application ID and secret (per region/cluster).
* Salesforce Loyalty: a Salesforce instance, a connected app or integration user, and OAuth appropriate to your org.
* Capillary: API host and authentication, and program identifiers for your endpoint.
* Stensul: a Stensul account with API access and published templates with defined tokens.
* AccuWeather: an API subscription and key, and a location key or a city search flow.
* Adobe Target Recommendations: Target with Recommendations, and IMS org and supported authentication.
* OneTrust: API credentials and regional base URL, and legal approval for fields used in messaging.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Target — Acronym: AT — variants: Target
* Canonical name: Contentful Content Delivery API — Acronym: CDA
* Canonical name: Epsilon (Epsilon3) — variants: Epsilon, Epsilon3

**FAQ:**

* **Are the vendor configurations on this page supported by the vendors?** No. Each third-party vendor configuration example was tested by Adobe as an example pattern and is not maintained by or formally supported by that vendor; the Adobe Target Recommendations configuration is an illustrative pattern tested by the Adobe Journey Optimizer team. Confirm current API details with the vendor documentation.
* **Can Journey Optimizer Integrations be used with a platform that is not listed on this page?** Yes. The page explains how to use Journey Optimizer Integrations with any external platform that exposes a compatible API.
* **How do I authenticate the Contentful integration?** Set the `access_token` query parameter to your Content Delivery API token. Contentful also accepts the same token in an `Authorization: Bearer` header; use whichever your integration fields support.
* **Which headers does the Contentstack sample use for authentication?** Both `api_key` and `access_token`. Contentstack expects both keys as headers for delivery requests. The procedure also includes the `environment` query parameter.
* **Which query parameter is required in the Salesforce Loyalty sample?** At least one of `membershipNumber`, `membershipId` and `posMemId` is required.
* **Which HTTP method does the Adobe Target Recommendations sample use?** The sample uses `POST`; delivery calls are often POST with a JSON body. Configure OAuth per Target authentication.
* **Which Marigold endpoint do I use?** Marigold uses 2 endpoints based on the geographical area for which the customer instance is active: Europe (`https://{{customername}}.module.slgnt.eu`) and USA (`https://{{customername}}.module.slgnt.us`).

**Examples:**

* Contentful endpoint (Content Delivery API): `https://cdn.contentful.com/spaces/{space_id}/environments/{environment_id}/entries/{entry_id}` with the GET method.
* AccuWeather endpoint (Daily Forecasts API): `https://dataservice.accuweather.com/forecasts/v1/daily/{days}day/{locationKey}`, with the `apiKey` query parameter for authentication.
* Adobe Target Recommendations sample URL: `https://{{client}}.tt.omtrdc.net/rest/v1/delivery` with the `POST` method and a request payload.

**Best practices:**

* For Contentful, broad listing or paginated APIs are a poor fit for the pattern; prefer retrieval calls that target a specific entry or asset.
* For Salsify, prefer single-product retrieval over bulk catalog calls; with very large catalogs, avoid bulk list endpoints if Integrations expects per-entity retrieval.
* For Akeneo, PIM responses can be large: map only the attributes required for personalization.
* For ShipStation, paginated list endpoints may be a poor fit for Integrations; prefer single-resource GETs when possible.
* For Databricks, prefer narrow read paths; for SQL-driven personalization, prefer the statement execution API pattern your workspace supports.
* For Bynder, with large paginated responses, map only the fields required for personalization.
* For Aprimo, with large HAL or JSON payloads, restrict mapped fields to the minimum required set.
* For Marigold, use a least-privilege API user when possible.

**Related pages:**

* To follow the integration setup referenced in the vendor procedures (all except Stensul): Work with Integrations (integrations/integrations.md)
* After you activate the Adobe Target Recommendations integration, to add it to content: add the integration in content authoring (integrations/integrations-personalization.md)
* After you activate the Adobe Target Recommendations integration, to use its data in templates: use Adobe Target data in message templates (integrations/integrations-personalization.md)

**Personas:**

* **marketer:** Can create an integration for a vendor in Journey Optimizer from Configurations > Manage by selecting Create Integration. Can paste a sample JSON response so fields can be detected and mapped, and select the fields required for personalization. Can test the connection, then activate the integration. Can add the Adobe Target Recommendations integration in content authoring and use Adobe Target data in message templates after activating it. Where: "Intents".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** In Journey Optimizer, go to Configurations > Manage, then select Create Integration.
* **Previous:** As the first step of each vendor procedure except Stensul, follow the integration setup: Work with Integrations (integrations/integrations.md)
* **Next:** After you activate the Adobe Target Recommendations integration, to add it in content authoring: add the integration in content authoring (integrations/integrations-personalization.md); After you activate the Adobe Target Recommendations integration, to use Adobe Target data in message templates: use Adobe Target data in message templates (integrations/integrations-personalization.md)

+++

<!-- ai-section-version: 1 | source-hash: 0e7077bc -->
