---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** When you target an audience generated using composition workflows, a custom (CSV file) audience, or Federated Audience Composition, you can use its enrichment attributes to build journey paths, personalize messages in journeys or campaigns, and set custom action parameters in journeys.

**Intents:**

* Create multiple paths in a journey with rules in an Optimize activity based on the enrichment attributes of the audience targeted by a Read audience activity.
* Personalize messages in journeys or campaigns with enrichment attributes from the targeted audience in the personalization editor.
* Set custom action parameters in journeys with enrichment attributes from the targeted audience in the advanced expression editor.
* Add enrichment attributes from audiences created using composition workflows to a Field Group in the built-in Adobe Experience Platform data source.
* Use enrichment attributes from external audiences created through the External Audience API.
* Find out why a custom-upload enrichment attribute is unavailable in a journey.

**Glossary:**

* **Enrichment attributes** *(product-specific)*: additional attributes that are contextual and specific to an audience. They are not associated with the profile and are typically used for personalization purposes.
* **Enrich activity** *(product-specific)*: the activity in audience composition that links enrichment attributes to an audience. The custom upload process also links them.
* **External Audience API**: you can use enrichment attributes from external audiences created through this API. You can provide your own audience ID when you create the audience. It does not need to match the ID that Adobe Experience Platform assigns to the audience.

**Guardrails:**

* CSV audiences uploaded before October 1, 2024 are not eligible for personalization. To use attributes from these audiences, re-create and re-upload any external CSV audience imported before this date.
* Consent policies do not support enrichment attributes. Any consent policy rules should be based only on attributes found in the profile.
* Enrichment attribute values are not updated after a journey starts. Even after wait or event nodes, they remain the same as they were when the journey started.
* Journey test mode does not support custom upload attribute enrichment.
* Preview and proof are not supported for custom upload or Federated Audience Composition audiences.

**Prerequisites and permissions:**

* To use enrichment attributes from audiences created using composition workflows, make sure they are added to a Field Group within the built-in Adobe Experience Platform data source (Administration > Configurations > Data Sources > Manage > Adobe Experience Platform).

**Terminology:**

* Canonical name: enrichment attributes — variants: audience enrichment attributes, audiences' enrichment attributes, enrichment attributes from audiences.
* Canonical name: custom (CSV file) audience — variants: custom upload, CSV audience, external CSV audience.
* Canonical name: Federated Audience Composition — Acronym: FAC.
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform.
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer.

**FAQ:**

* **What are enrichment attributes?** Additional attributes that are contextual and specific to an audience, not associated with the profile, and typically used for personalization purposes. They are linked to an audience through an Enrich activity in audience composition or the custom upload process.
* **Where can I use enrichment attributes within Journey Optimizer?** In the Optimize activity, Condition method (journeys), in custom action attributes (journeys), and in message personalization (journeys and campaigns).
* **How do I enable enrichment attributes in journeys?** For audiences created using composition workflows, make sure they are added to a Field Group within the built-in Adobe Experience Platform data source.
* **Are enrichment attribute values updated after a journey starts?** No. They remain the same as they were when the journey started.
* **Can I use attributes from a CSV audience uploaded before October 1, 2024?** Not for personalization. Re-create and re-upload the audience.
* **Can consent policies use enrichment attributes?** No. Consent policies do not support enrichment attributes, so consent policy rules should be based only on attributes found in the profile.

**Troubleshooting:**

* **Enrichment attributes are not available in the personalization editor.** Cause: the system requires a custom field group under a profile-enabled schema to generate the tenant namespace in the union schema, and it is missing. Resolution: add a custom field group to any profile-enabled schema.
* **A custom-upload enrichment attribute is unavailable in a journey.** Audience ingestion completion does not confirm that the attribute is available in journey authoring, and the typical timing for audience availability does not specify when custom-upload enrichment attributes become available. Check that the audience exists and your account has permission to access and use it, and that the Read audience activity selects the same audience that the condition expression references. If your setup uses a field group, confirm it references enrichment attributes from that same audience.
* **Enriched audience not found**: the message is ambiguous and does not identify a single root cause. If it persists after the checks above, contact Adobe support with the audience and journey details.

**Examples:**

* Field Group schema name (composition workflow audiences): the schema follows the format 'Schema for audienceId:' + the ID of the audience. The audience ID is shown on the audience details screen in the audience inventory.

**Related pages:**

* To target the audience in a journey: [Read audience](/help/using/building-journeys/read-audience.md)
* To create rules based on enrichment attributes: [Optimize](/help/using/building-journeys/optimize.md)
* To add enrichment attributes in message personalization: [Learn how to work with the personalization editor](/help/using/personalization/personalization-build-expressions.md)
* To set custom action parameters: [Learn how to use custom actions](/help/using/building-journeys/using-custom-actions.md)
* To add enrichment attributes to a Field Group: [Work with the Adobe Experience Platform data source](/help/using/datasource/adobe-experience-platform-data-source.md)
* For details on data sources: [Configure a data source](/help/using/datasource/configure-data-sources.md)
* For audience activation timing and audience guardrails: [Learn about audience activation timing](/help/using/audience/target-audiences.md)
* For test mode limitations: [Learn about test mode limitations](/help/using/building-journeys/testing-the-journey.md)

**Personas:**

* **marketer:** Can target an audience with a Read audience activity and create journey paths with rules in an Optimize activity based on its enrichment attributes. Can also personalize messages in journeys or campaigns in the personalization editor, and set custom action parameters in journeys in the advanced expression editor. The page states that enrichment attribute values remain the same as they were when the journey started. Where: "Use enrichment attributes".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Target the audience using a Read audience activity, then create rules in an Optimize activity based on the enrichment attributes of the audience.
* **Success check:** Once enrichment attributes are added to a Field Group, you can use them in Journey Optimizer at the locations the page lists.
* **Previous:** To add enrichment attributes from audiences created using composition workflows to a Field Group within the built-in Adobe Experience Platform data source: [Work with the Adobe Experience Platform data source](/help/using/datasource/adobe-experience-platform-data-source.md)
* **Next:** To personalize messages with enrichment attributes from the targeted audience in the personalization editor: [Learn how to work with the personalization editor](/help/using/personalization/personalization-build-expressions.md); To set custom action parameters in journeys with enrichment attributes in the advanced expression editor: [Learn how to use custom actions](/help/using/building-journeys/using-custom-actions.md)

+++

<!-- ai-section-version: 1 | source-hash: a6fb176b -->
