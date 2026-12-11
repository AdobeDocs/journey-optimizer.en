---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Batch decisioning in the direct mail channel lets Decisioning select the best decision item or items for each profile and include the results in the direct mail extraction file, for direct mail personalization or for export to downstream systems.

**Intents:**

* Personalize physical mail per recipient by including attributes of the selected decision item or items (for example, offer image URL) in the direct mail extraction file.
* Export profiles and their decisioning results (for example, offer IDs, attributes) to a server so that a downstream system (for example, a CRM or email service provider) can use them for its own campaigns or processes.
* Add a decision policy from the Decisioning menu of the personalization editor, opened from a column of the extraction file.
* Return more than one decision item per profile by setting Number of items in the decision policy configuration.
* Insert the decision policy code in extraction file columns from Decision policies > Insert policy in the Personalization Editor.
* Preview the exported row, including the decisioning value, for a test profile with Simulate content.

**Glossary:**

* **Batch decisioning** *(product-specific)*: Decisioning selects the best decision item or items for each profile and includes those results in the direct mail extraction file.
* **Extraction file** *(product-specific)*: The file exported by the direct mail campaign or journey (CSV or text-delimited) to your configured server. With decisioning, it includes profile data plus attributes from the selected decision item or items.
* **Number of items** *(product-specific)*: The decision policy setting used to return multiple decision items per profile.
* **Simulate content** *(product-specific)*: Previews the exported row for a test profile, including the decisioning value (for example, the image) that would be exported for that profile.

**Terminology:**

* Canonical name: Experience Decisioning — variants: Decisioning
* Canonical name: Personalization Editor — variants: personalization editor

**FAQ:**

* **What are the main use cases of batch decisioning in direct mail?** Direct mail with decisioning, to personalize physical mail per recipient, and batch export for downstream systems, to export profiles and their decisioning results to use in another system.
* **Can batch decisioning return more than one decision item per profile?** Yes. Set Number of items when configuring the decision policy. When multiple items are returned, map attributes from each item in your columns using the policy `#each` loop.
* **How do I add the decision result to the extraction file?** For columns that should contain the decision result, open the Personalization Editor, navigate to Decision policies and select Insert policy to add the code for your decision policy.
* **How can I check the decisioning value before the file is exported?** Use Simulate content with a test profile to preview the exported row, including the decisioning value.
* **When is the file generated and exported?** When you activate the campaign or publish the journey. The file (CSV or text-delimited) is exported to your configured server, for example Amazon S3 or SFTP.

**Examples:**

* Direct mail with decisioning: a fitness retailer sends a personalized postcard to each customer with one of ten possible images. The retailer creates 10 decision items (one per image), each with eligibility rules (for example, age, gender), adds them to a collection and creates a selection strategy with a ranking method (for example, manual priority or formula). In the extraction file, one column holds the decision item attribute with the chosen image (for example, offer image URL); other columns can be full name, address, state and zip. Each profile gets one row in the export with the selected image, and the direct mail provider uses this file to produce the physical mail.
* Batch export (middleware): profile field columns and decision item attribute columns are added to the extraction file of a direct mail campaign or journey with a decision policy. When the campaign is activated, the file is exported to your server (for example, Amazon S3 or SFTP), and the downstream system (for example, a CRM or email service provider) retrieves it and uses the profile and decisioning data for its own campaigns or processes.

**Related pages:**

* For complete details on setting up and using the direct mail channel: [Get started with direct mail](/help/using/direct-mail/get-started-direct-mail.md)
* To create a direct mail message, configure the extraction file and enable decisioning: [Create a direct mail message](/help/using/direct-mail/create-direct-mail.md)
* To add and configure a decision policy in direct mail (Direct Mail tab): [Create decision policies](/help/using/experience-decisioning/create-decision-policy.md)
* To use decision policies in messages (Direct mail tab): [Learn how to use decision policies in messages - Direct mail tab](/help/using/experience-decisioning/use-decision-policy.md)
* To preview and test your content: [Learn how to preview and test your content](/help/using/content-management/preview-test.md)
* To review and activate a campaign: [Learn how to review and activate a campaign](/help/using/campaigns/review-activate-campaign.md)
* To publish a journey: [Learn how to publish a journey](/help/using/building-journeys/publish-journey.md)
* For file routing and channel configuration: [Direct mail configuration](/help/using/direct-mail/direct-mail-configuration.md)
* For Decisioning concepts and guardrails: [Get started with Decisioning](/help/using/experience-decisioning/gs-experience-decisioning.md)

**Personas:**

* **marketer:** Can add a column to the extraction file, open the personalization editor and create a decision policy from the Decisioning menu. Can set Number of items in the policy configuration to return more than one decision item per profile. Can select Insert policy under Decision policies to add the policy code to columns that should contain the decision result. Can map attributes from each returned item in the columns using the policy `#each` loop. Can use Simulate content with a test profile to preview the exported row, including the decisioning value. Where: "Workflow overview".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Create a direct mail campaign or journey, choose a direct mail configuration and define the audience.
* **Success check:** When you activate the campaign or publish the journey, the file (CSV or text-delimited) is generated and exported to your configured server.
* **Previous:** Before adding a decision policy, create the direct mail campaign or journey, choose a direct mail configuration and define the audience: [Create a direct mail message](/help/using/direct-mail/create-direct-mail.md)
* **Next:** To generate and export the file from a campaign, activate the campaign: [Learn how to review and activate a campaign](/help/using/campaigns/review-activate-campaign.md); To generate and export the file from a journey, publish the journey: [Learn how to publish a journey](/help/using/building-journeys/publish-journey.md)

+++

<!-- ai-section-version: 1 | source-hash: a8ade6c3 -->
