---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to use Adobe Journey Optimizer Integrations with any external platform that exposes a compatible API, with operational guardrails and illustrative vendor patterns.

**Intents:**

* Find the example pattern for a vendor by category: content management system; loyalty and rewards; templates, personalization and recommendations; data, weather, and operations; or reviews, consent, and social.
* Create an integration from Configurations > Manage by selecting Create Integration, then configure the endpoint, HTTP method, authentication and parameters.
* Paste a sample JSON response so fields can be detected and mapped, select the fields required for personalization, then test and activate the integration.
* Review the prerequisites and limitations of a vendor pattern before you configure it.
* Distribute Vibes mobile passes with a SmartLink and deliver pass updates and wallet messages through custom channels.

**Glossary:**

* **Integrations** *(product-specific)*: the Journey Optimizer feature that you can use with any external platform that exposes a compatible API.
* **Vendor pattern** *(product-specific)*: a configuration example for one vendor, with its prerequisites, limitations, procedure and sample integration fields.
* **Sample integration fields** *(product-specific)*: lists example values for the integration request: the URL and HTTP method and, depending on the vendor, Response payload, Policy, path parameters, headers, query parameters, authentication, and a request payload.
* **Response payload** *(product-specific)*: the field where you select and configure the desired response fields for use during authoring, based on the API response.
* **Policy** *(product-specific)*: the field where you configure policy level details as per your need.
* **Sample JSON response**: a response you paste in the integration so fields can be detected and mapped.
* **SmartLink** (Vibes): the wallet campaign link you add to an Email, SMS, or other supported message so recipients can install the pass. The wallet campaign ID is the campaign's SmartLink token.
* **Wallet item ID** (Vibes): the ID of a recipient's installed wallet item, available from Vibes passholder data, mapped to each recipient for pass updates.
* **Custom channel** (Vibes): the channel you create in Journey Optimizer for pass updates, and another one for wallet messaging.

**Guardrails:**

* **Compliance:** customers are responsible for ensuring that their use of the AJO Integrations feature and any associated third-party vendors or integrations complies with all applicable laws and regulations, such as HIPAA.
* **Request model:**
    * Contentful: broad listing or paginated Contentful APIs are a poor fit for this pattern; prefer retrieval calls that target a specific entry or asset.
    * Salsify: for very large catalogs, avoid bulk list endpoints if Integrations expects per-entity retrieval.
    * ShipStation: paginated list endpoints may be a poor fit for Integrations; prefer single-resource GETs when possible.
    * Talon.One: session-heavy flows may require careful mapping to the Integrations request model.
    * Contentstack: this pattern uses REST JSON for field mapping; GraphQL delivery follows a different integration path.
    * AccuWeather: confirm the JSON response shape for your subscription tier, because Integrations maps fields from JSON responses.
    * Adobe Target Recommendations: recommendation and delivery APIs require specific parameters (for example mbox or product identifiers). Follow Adobe Target documentation.
    * Salesforce Loyalty sample: at least one of the query parameters `membershipNumber`, `membershipId` and `posMemId` is required.
* **Response size:** Akeneo PIM responses can be large, so map only the attributes required for personalization. For Bynder large paginated responses, map only the fields required for personalization. For Aprimo large HAL or JSON payloads, restrict mapped fields to the minimum required set.
* **Out of scope:** Contentful write-back or two-way synchronization is outside the scope of this example. Akeneo write operations are outside the scope of typical read-only personalization examples. In-place WYSIWYG editing of Stensul templates inside Journey Optimizer is not covered.
* **Credentials and tokens:**
    * Sitecore: OAuth access tokens, refresh, and lifetimes must follow Sitecore security policy.
    * Salesforce Loyalty: Salesforce API limits and OAuth token refresh must be designed into your integration.
    * Bynder: pagination and OAuth token refresh must follow Bynder API rules.
    * ShipStation: do not expose ShipStation API keys in message content; keep credentials in the integration configuration only.
    * RevenueCat: protect secret API keys and follow your rotation policies.
    * Meta: short-lived access tokens require a renewal or long-lived strategy suited to server-side integrations. Comply with Meta Platform Terms; do not log tokens or other secrets in message payloads.
* **Identifiers:** avoid exposing internal Voucherify promotion or campaign identifiers in customer-facing errors or message content.
* **Rate limits and caching:**
    * Voucherify: application-level rate limits apply. Configure retries and caching per Voucherify guidance.
    * Talon.One: observe Talon.One rate limits and idempotency guidance.
    * AccuWeather: observe AccuWeather rate limits and recommended caching.
    * Trustpilot: rate limits apply to review summary and related endpoints.
    * Bazaarvoice: rate limits and caching rules apply per API key.
    * Adobe Target Recommendations: tune latency and caching for your send volume and use case.
* **Data use and privacy:**
    * Antavo: customer PII must be handled under Antavo agreements and your privacy policies.
    * Marigold: personal data in responses must comply with your DPA and retention policies.
    * RevenueCat: subscription and entitlement data is sensitive. Meet privacy and consent requirements.
    * OneTrust: consent and preference data are highly regulated. Coordinate with privacy and legal teams.
    * Trustpilot: use of Trustpilot data must comply with Trustpilot branding and data-use policies.
    * Bazaarvoice: the display of Bazaarvoice ratings and reviews must follow Bazaarvoice content policies.
    * Stensul: large or complex HTML in template payloads may require security review and sanitization.
* **Field visibility:** Salsify attribute visibility can be limited by Salsify role permissions. Salesforce field-level security and sharing rules govern which fields appear in API responses. Aprimo field-level security must align with the attributes you map in Journey Optimizer.
* **Endpoints and versions:**
    * Sitecore: hostnames and paths vary by Sitecore product. Use only endpoints your tenant exposes.
    * Magnolia: REST delivery URLs depend on installed Magnolia modules and configuration.
    * Capillary: authentication schemes and regional hosts vary by deployment. Confirm with Capillary for your stack.
    * Marigold: endpoints vary by Marigold product. Validate with Marigold support for your deployment.
    * OneTrust: API paths and payloads differ by OneTrust product. Use documentation for your subscription.
    * Antavo: confirm API versions and stable endpoints with Antavo for your environment.
    * Epsilon: endpoints and hosts are customer-specific. Do not deploy without documentation from your Epsilon account team.
* **Vibes mobile passes:**
    * Vibes handles pass design, signing, hosting, and wallet registration. Journey Optimizer handles audience selection, timing, and personalization.
    * Whether a wallet notification is visible depends on the operating system, user settings, and platform limits.
    * Inbound events, such as installation or removal callbacks, are not processed automatically. To update an Adobe Experience Platform profile or trigger a journey from them, set up a separate ingestion path.
    * If you omit filters for wallet messages, the message can go to every pass in the campaign.

**Prerequisites and permissions:**

* Admin access in Journey Optimizer (listed in the prerequisites of each vendor pattern except Capillary and Vibes mobile passes; the Contentful, Sitecore, Stensul and AccuWeather patterns add "to create integrations").
* The vendor credentials and identifiers listed in each vendor pattern, for example an API key, token or OAuth client, a base, tenant or instance URL, and the identifiers the endpoint needs.
* Contentful: a Contentful space with Delivery API access and a read-oriented API key, and clear content types and field IDs.
* Databricks: workspace host, token or OAuth per org policy, and a service principal with minimal scope.
* Salsify: product IDs resolvable from profile or context. RevenueCat: a stable mapping between profiles and RevenueCat customer IDs.
* Stensul: a Stensul account with API access and published templates with defined tokens.
* Adobe Target Recommendations: Target with Recommendations, IMS org and supported authentication.
* Trustpilot: an approved use case. OneTrust: legal approval for fields used in messaging.
* Vibes mobile passes:
    * A Vibes account with published wallet campaigns and Apple Wallet or Google Wallet templates.
    * Your Vibes API credentials, company key, campaign SmartLink token, and the API endpoints supported for your environment.
    * Access to Journey Optimizer to configure custom channels and the channels that distribute installation links.
    * Test devices with installed passes for each wallet platform you support.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO
* Canonical name: Integrations — variants: "AJO Integrations feature", "Adobe Journey Optimizer Integrations".
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: "Experience Platform".
* Canonical name: Content Delivery API (Contentful) — Acronym: CDA
* In the sample tables, the Mandatory column shows values such as "Yes (on)" and "No (off)"; an asterisk marks a condition stated under the table.
* Do not confuse: Contentstack preview flows ≠ published flows; they are not interchangeable (use production-appropriate delivery tokens).
* Do not confuse: Vibes expiring a pass ≠ removing it from the device. Expiring a pass does not guarantee that it is removed from the device; confirm the supported revocation mechanism with Vibes.
* Do not confuse: the public Vibes reference for updating a wallet item documents `PUT` ≠ the `POST` endpoint that Vibes provides for Journey Optimizer custom channels.
* Do not confuse: Vibes pass update (recipient selection by dynamic wallet-item ID) ≠ Vibes wallet message (recipient selection by Vibes-supported message filters).

**FAQ:**

* **Can I use Integrations with a vendor that is not on this page?** Yes. You can use Adobe Journey Optimizer Integrations with any external platform that exposes a compatible API.
* **Are these configurations supported by the vendors?** Each third-party configuration example was independently tested by Adobe as an example pattern; it is not maintained by or formally supported by the vendor. The Adobe Target Recommendations configuration is an illustrative pattern tested by the Adobe Journey Optimizer team. Confirm current API details with the vendor documentation.
* **Where do I create an integration?** In Journey Optimizer, go to Configurations > Manage, then select Create Integration.
* **How do I name an integration?** Most vendor procedures say to enter an integration name without spaces.
* **Why do I paste a sample JSON response?** So fields can be detected and mapped. You then select the fields required for personalization.
* **How does Journey Optimizer send Vibes pass updates and wallet messages?** Through custom channels: one for pass updates and another for wallet messaging, each with a channel configuration, selected in your journey or campaign actions.

**Examples:**

* Contentful: retrieve a specific entry by ID with `GET` on `https://cdn.contentful.com/spaces/{{spaceID}}/environments/{{environment_id}}/entries/{{entry_id}}`, with the `access_token` query parameter set to your Content Delivery API token.
* Contentstack: send both `api_key` and `access_token` as headers, and include the `environment` query parameter.
* Marigold: the host depends on the region of the customer instance: `https://{{customername}}.module.slgnt.eu` for Europe and `https://{{customername}}.module.slgnt.us` for the USA.
* Adobe Target Recommendations: delivery calls are often `POST` with a JSON body, for example `https://{{client}}.tt.omtrdc.net/rest/v1/delivery` with the `client` and `sessionId` query parameters.
* AccuWeather: you often resolve `locationKey` with a separate locations search call (for example `.../locations/v1/cities/search?q={{cityName}}`) before the daily forecast call.
* Vibes pass update body, using the token names defined in your pass template: `{"tokens":{"loyalty_tier":"Rose Gold","balance":"1,250 points"}}`.
* Vibes wallet message body, used together with the recipient filters: `{"message":{"template":"Your rewards balance has been updated."}}`.
* Vibes expire or redeem: set `expiration_date` to a past timestamp and update any status field that your template uses.

**Best practices:**

* Salsify: prefer single-product retrieval over bulk catalog calls. Voucherify: constrain list endpoints with filters or IDs. Bynder: avoid pulling unnecessary pages of data.
* Akeneo: request only needed attribute options in query flags.
* Databricks: prefer narrow read paths; for SQL-driven personalization, prefer the statement execution API pattern your workspace supports.
* Marigold: use a least-privilege API user when possible.
* Magnolia: use the rest-anonymous role for content that does not require a login. For protected data, a more robust method like API tokens or OAuth 2.0 is preferred.
* Vibes: before you enable retries for an operation, verify how Vibes handles repeated requests. Monitor Journey Optimizer action results alongside Vibes records and device behavior.

**Related pages:**

* To create and configure the integration that most vendor procedures follow: [Work with Integrations](/help/using/integrations/integrations.md)
* After you activate the Adobe Target Recommendations integration, to add it in content authoring and use Adobe Target data in message templates: [add the integration in content authoring](/help/using/integrations/integrations-personalization.md)
* To create the Vibes custom channels for pass updates and wallet messaging: [Create a custom channel](/help/using/custom-channel/create-custom-channel.md)
* To create a channel configuration for each Vibes custom channel: [create a channel configuration](/help/using/custom-channel/custom-channel-configuration.md)

**Personas:**

* **marketer:** Can create an integration from Configurations > Manage by selecting Create Integration, then configure the endpoint, HTTP method, authentication and parameters. Can paste a sample JSON response so fields can be detected and mapped, select the fields required for personalization, then test and activate the integration. Can distribute Vibes mobile passes with a SmartLink and deliver pass updates and wallet messages through custom channels. Where: "Intents".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** In Journey Optimizer, go to Configurations > Manage, then select Create Integration.
* **Success check:** For Vibes mobile passes, after you open the SmartLink on a test device and install the pass, the pass appears in the wallet and Vibes records the installation.
* **Next:** After you activate the Adobe Target Recommendations integration, to add it in content authoring: [add the integration in content authoring](/help/using/integrations/integrations-personalization.md); After you distribute Vibes mobile passes, to create a custom channel for pass updates and another for wallet messaging: [Create a custom channel](/help/using/custom-channel/create-custom-channel.md)

+++

<!-- ai-section-version: 1 | source-hash: c934fc11 -->
