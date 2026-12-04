---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to use enrichment attributes from audiences generated using composition workflows, custom (CSV file) audiences, or Federated Audience Composition to build journeys and personalize messages in Adobe Journey Optimizer.

**Intents:**

* Create multiple paths in a journey based on rules that leverage the targeted audience's enrichment attributes, by targeting the audience with a Read audience activity and creating rules in an Optimize activity.
* Personalize messages in journeys or campaigns by adding enrichment attributes from the targeted audience in the personalization editor.
* Set custom action parameters in journeys by adding enrichment attributes from the targeted audience in the advanced expression editor.
* Add enrichment attributes from audiences created using composition workflows to a Field Group within the built-in Adobe Experience Platform data source.
* Check why a custom-upload enrichment attribute is unavailable in a journey.

**Glossary:**

* **Enrichment attributes** *(product-specific)*: Additional attributes that are contextual and specific to an audience. They are not associated with the profile and are typically used for personalization purposes. They are linked to an audience through an Enrich activity in audience composition or the custom upload process.

**Guardrails:**

* CSV audiences uploaded before October 1, 2024 are not eligible for personalization. To use attributes from these audiences, re-create and re-upload any external CSV audience imported before this date.
* Consent policies do not support enrichment attributes. Consent policy rules should be based only on attributes found in the profile.
* Currently, enrichment attribute values are not updated after a journey starts. Even after wait or event nodes, enrichment attribute values remain the same as they were when the journey started.
* Journey test mode does not support custom upload attribute enrichment.
* Preview and proof are not supported for custom upload or Federated Audience Composition audiences.

**Prerequisites and permissions:**

* To use enrichment attributes from audiences created using composition workflows, ensure that the enrichment attributes are added to a Field Group within the built-in Adobe Experience Platform data source.
* The system requires a custom field group under a profile-enabled schema to generate the tenant namespace in the union schema. If it is missing, the enrichment attributes are not available in the personalization editor. To make them available for personalization, add a custom field group to any profile-enabled schema.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: Federated Audience Composition — Acronym: FAC
* Canonical name: Enrichment attributes — variants: audience enrichment attributes, audiences' enrichment attributes
* Canonical name: Custom (CSV file) audience — variants: custom upload audience, CSV audience, external CSV audience

**FAQ:**

* **What are enrichment attributes?** Enrichment attributes are additional attributes that are contextual and specific to an audience. They are not associated with the profile, and are typically used for personalization purposes.
* **Where can I use enrichment attributes within Journey Optimizer?** In the Optimize activity with the Condition method (journeys), in custom action attributes (journeys), and in message personalization (journeys and campaigns).
* **How do I enable enrichment attributes in journeys?** To use enrichment attributes from audiences created using composition workflows, ensure they are added to a Field Group within the built-in Adobe Experience Platform data source.
* **Which schema do I select when I add enrichment attributes from audience composition to a Field Group?** Select the appropriate schema in the schema selector. The name of the schema follows this format: 'Schema for audienceId:' + the ID of the audience. You can find the ID of the audience on the audience details screen in the audience inventory.
* **Can I use enrichment attributes from external audiences created through the API?** Yes. You can use enrichment attributes from external audiences created through the External Audience API. You can provide your own audience ID when you create the audience, and it does not need to match the ID that Adobe Experience Platform assigns to the audience.
* **Are enrichment attribute values updated after a journey starts?** Currently, no. Enrichment attribute values remain the same as they were when the journey started.

**Troubleshooting:**

* **Custom-upload enrichment attribute unavailable in a journey:** Audience ingestion completion does not confirm that an enrichment attribute is available in journey authoring, and the typical timing for audience availability does not specify when custom-upload enrichment attributes become available. Check that the audience exists and that your account has permission to access and use it, and that the Read audience activity selects the same audience that the condition expression references. If your setup uses a field group, confirm it references enrichment attributes from that same audience.
* **"Enriched audience not found":** This message is ambiguous and does not identify a single root cause. If it persists after the checks for an unavailable custom-upload enrichment attribute, contact Adobe support with the audience and journey details.

**Related pages:**

* To target the audience in a journey: [Read audience](/help/using/building-journeys/read-audience.md)
* To create rules based on the audience's enrichment attributes: [Optimize](/help/using/building-journeys/optimize.md)
* To add enrichment attributes in the personalization editor: [Learn how to work with the personalization editor](/help/using/personalization/personalization-build-expressions.md)
* For details on the data source where the Field Group is created: [Work with the Adobe Experience Platform data source](/help/using/datasource/adobe-experience-platform-data-source.md)
* For details on data sources: [Configure a data source](/help/using/datasource/configure-data-sources.md)
* For audience activation timing and audience guardrails: [Learn about audience activation timing](/help/using/audience/target-audiences.md)
* For test mode limitations: [Learn about test mode limitations](/help/using/building-journeys/testing-the-journey.md)

**Personas:**

* **marketer:** Can create multiple paths in a journey based on rules that leverage the targeted audience's enrichment attributes. Can target the audience using a Read audience activity, then create rules in an Optimize activity. Can personalize messages in journeys or campaigns by adding enrichment attributes from the targeted audience in the personalization editor. The page states that CSV audiences uploaded before October 1, 2024 are not eligible for personalization. Where: "Use enrichment attributes".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** In the Administration menu section, select Configurations.
* **Success check:** Once enrichment attributes are added to a Field Group, you can use them in Journey Optimizer at the locations listed on the page.

+++

<!-- ai-section-version: 1 | source-hash: 29773c45 -->
