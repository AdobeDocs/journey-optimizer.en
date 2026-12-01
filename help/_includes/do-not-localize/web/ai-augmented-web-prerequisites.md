---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page lists the implementation, visual authoring, delivery and reporting prerequisites and guardrails to access, author, deliver and report on web experiences in Adobe Journey Optimizer.

**Intents:**

* Choose one of the two supported implementation types (Client-side only or Hybrid mode) to enable authoring and delivery of web channel campaigns on your web properties.
* Install the Adobe Experience Cloud Visual Editing Helper browser extension in Google Chrome or Microsoft Edge to open, author and preview web pages in the Journey Optimizer web designer.
* Define the Adobe Experience Platform settings needed for the web experience to be delivered correctly.
* Enable reporting for the web channel and, if you are not using the pre-defined field groups AEP Web SDK ExperienceEvent and Consumer Experience Event, add the field groups that Journey Optimizer reporting needs to your dataset schema.
* Troubleshoot the delivery of Journey Optimizer Web experiences with the Edge Delivery view within Adobe Experience Platform Assurance.
* Check the number of Engageable Profiles in the license usage dashboard.

**Glossary:**

* **Client-side only:** An implementation type in which you implement the Adobe Experience Platform Web SDK on your website to add modifications to it. *(product-specific)*
* **Hybrid mode:** An implementation type in which you use the AEP Edge Network Server API to request personalization server-side; the response is provided to the Adobe Experience Platform Web SDK to render the modifications client-side. *(product-specific)*
* **Adobe Experience Cloud Visual Editing Helper:** A browser extension that is automatically enabled when a website is opened in the Journey Optimizer web designer to power authoring. It does not have any conditional settings and handles all the settings automatically, including SameSite cookies settings. *(product-specific)*
* **Active-On-Edge Merge Policy:** A merge policy option in Adobe Experience Platform. The merge policy with this option enabled is used by Journey Optimizer inbound channels to correctly activate and publish inbound campaigns on the edge. *(product-specific)*
* **Edge Delivery view:** A view within Adobe Experience Platform Assurance that lets you inspect request calls in detail, verify whether the expected edge calls occur as anticipated, examine profile data (including identity maps, segment memberships and consent settings), and review the activities the request qualified for and identify those it did not. *(product-specific)*
* **Pseudonymous profiles:** Unauthenticated visitors.

**Guardrails:**

* The server-side only implementation is not currently supported with the Web channel.
* Google Chrome and Microsoft Edge are currently the only browsers that support authoring web pages in Journey Optimizer.
* Some websites might not open reliably in the Journey Optimizer web designer when the website has strict security policies, when the website is in an iframe, or when the customer's QA or stage site is not available to the outside world (the site is internal).
* Journey Optimizer web campaigns target new profiles that have not been engaged before on other channels. This increases your total Engageable Profiles count, which may have cost implications if the contractual number of Engageable Profiles you purchased is exceeded.

**Prerequisites and permissions:**

* For the Client-side only implementation, you need to implement the Adobe Experience Platform Web SDK on your website; make sure the Adobe Experience Platform Web SDK version is 2.16 or above.
* To open, author and preview web pages in the Journey Optimizer web designer, you must have the Adobe Experience Cloud Visual Editing Helper browser extension installed on your web browser.
* For the web experience to be delivered correctly, a datastream must be defined in Adobe Experience Platform Data Collection with the Adobe Journey Optimizer option enabled under the Adobe Experience Platform service. This ensures that the Journey Optimizer inbound events are correctly handled by the Adobe Experience Platform Edge.
* For the web experience to be delivered correctly, one merge policy with the Active-On-Edge Merge Policy option enabled must be defined in Adobe Experience Platform (under the Customer > Profiles > Merge Policies Experience Platform menu).
* To enable reporting for the web channel, make sure the dataset used in your web implementation datastream is also included in your reporting configuration.
* If you are not using the pre-defined field groups `AEP Web SDK ExperienceEvent` and `Consumer Experience Event` for your dataset schema, make sure to add the field groups `Experience Event - Proposition Interactions`, `Application Details`, `Commerce Details` and `Web Details`. Journey Optimizer reporting needs them because they track which campaigns and journeys each profile is participating in.
* When authoring web experiences, if you add content coming from the Adobe Experience Manager Assets library, you must set up the subdomain that will be used to publish this content.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Experience Platform
* Canonical name: Time-to-live — Acronym: TTL — variants: Time-To-Live
* Canonical name: Adobe Experience Manager — Acronym: AEM
* Canonical name: Adobe Experience Cloud Visual Editing Helper — variants: Visual Editing Helper browser extension, visual editing helper extension
* Canonical name: Edge Delivery view — variants: Edge Delivery plugin
* Canonical name: Journey Optimizer web designer — variants: web designer

**FAQ:**

* **Which implementation types are supported for the web channel?** Client-side only and Hybrid mode. The server-side only implementation is not currently supported with the Web channel; with a server-side only implementation, you can use the Code-based experience channel instead.
* **Which browsers support authoring web pages in Journey Optimizer?** Google Chrome and Microsoft Edge are currently the only browsers that support it.
* **Can I install the Visual Editing Helper extension in Microsoft Edge?** Yes. Select Allow extensions from other stores on the top banner to add extensions from the Chrome Web Store to Microsoft Edge. Add to Chrome adds the extension to Edge even though the button is labelled Add to Chrome.
* **Why does web data not display in my reports?** When configuring reporting, if you add a dataset that is not present in your web datastream, web data will not display in your reports.
* **Does the reporting dataset affect data collection?** No. The dataset is used read-only by the Journey Optimizer reporting system and does not affect data collection or data ingestion.
* **What does adding the required field groups change?** Adding the required field groups is additive only: it applies to pages where a campaign or journey is running and leaves all other tracking untouched.

**Troubleshooting:**

* **A website fails to load in the Journey Optimizer web designer:** a message displays suggesting that you install the Visual Editing Helper browser extension. Make sure the Visual Editing Helper browser extension is correctly installed. If the website still behaves unexpectedly, make sure third-party cookies are allowed in your browser, otherwise the web page cannot be loaded inside the Journey Optimizer web designer.
* **For pages under authentication, the login page fails to load, or you are still not logged in after trying to log in:** try to log in first in a new browser tab and navigate to the desired page, copy the URL and try to open it in the Journey Optimizer web designer. If you still cannot load your website, contact Adobe Customer Care to report the problem, specifying the failing URL.

**Best practices:**

* When targeting pseudonymous profiles (unauthenticated visitors) with your web pages, consider setting a Time-To-Live (TTL) for automatic profile deletion to manage your engageable profile count and associated costs.

**Related pages:**

* To check the number of Engageable Profiles: [license usage dashboard](/help/using/audience/license-usage.md)
* For profile deletion with a TTL when targeting pseudonymous profiles: [Journey Optimizer guardrails and limitations](/help/using/start/guardrails.md)
* For a server-side only implementation: [Code-based experience channel](/help/using/code-based/get-started-code-based.md)
* For the web designer in which the Visual Editing Helper powers authoring: [web designer](/help/using/web/web-visual-editor.md)
* For the dataset used in your web implementation datastream: [dataset](/help/using/data/get-started-datasets.md)
* To add datasets for reporting: [Learn more about reporting configuration](/help/using/reports/reporting-configuration.md)
* For content coming from the Adobe Experience Manager Assets library: [Adobe Experience Manager Assets](/help/using/integrations/assets.md)
* To set up the subdomain used to publish Adobe Experience Manager Assets content: [Configure web subdomains](/help/using/web/web-delegated-subdomains.md)

**Personas:**

* **admin:** Can implement Adobe Experience Platform Web SDK version 2.16 or above on the website for the Client-side only implementation. Can define a datastream in Adobe Experience Platform Data Collection with the Adobe Journey Optimizer option enabled under the Adobe Experience Platform service. Can enable the Active-On-Edge Merge Policy option on one merge policy under the Customer > Profiles > Merge Policies Experience Platform menu. Can include the dataset used in the web implementation datastream in the reporting configuration to enable reporting for the web channel. Where: "Prerequisites and permissions".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Install the Adobe Experience Cloud Visual Editing Helper browser extension on your web browser from the Google Chrome Web Store.
* **Success check:** The Adobe Experience Cloud Visual Editing Helper is automatically enabled when a website is opened in the Journey Optimizer web designer to power authoring.

+++

<!-- ai-section-version: 1 | source-hash: e3077d81 -->
