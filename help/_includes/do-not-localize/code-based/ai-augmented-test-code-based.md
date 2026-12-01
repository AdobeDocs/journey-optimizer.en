---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Preview and test code-based experiences with test profiles and on-device previews before publishing.

**Intents:**

* Test content variations of a code-based experience with sample input data or AI auto-generation, using Simulate content.
* Preview a code-based experience with test profiles, using Simulate content (AEP profiles) and Manage test profiles.
* Preview the decision items that qualify for each selected test profile when the code-based experience uses Experience Decisioning.
* Preview a code-based experience for web pages or mobile apps on your browser or on your mobile devices, from the Open preview options button of the Simulate screen.
* Share a preview link with your team and stakeholders, who can preview the new experience before the changes go live.
* Copy the preview link into different browser tabs to compare the experiences.

**Glossary:**

* **Simulate content** *(product-specific)*: Simulation method, available from the journey or campaign edit content screen or personalization editor, that tests content variations with sample input data or AI auto-generation.
* **Simulate content (AEP profiles)** *(product-specific)*: Simulation method, selected from the Simulate content dropdown, that previews the code-based experience with test profiles.
* **Content preview**: What the Simulate content preview shows: which decision items qualify for the selected test profile and how authored content renders.
* **Context data**: Data sent in live Edge requests, for example data used in decision criteria or referenced in your client implementation.
* **Preview on device** *(product-specific)*: Preview of personalized code-based experiences for web pages or mobile apps, right on your browser or on your mobile devices, to see how the experiences look on real devices.
* **Device preview URL** *(product-specific)*: Read-only field shown for a Web platform, pre-filled with the URL entered for the current channel configuration.
* **Deeplink** *(product-specific)*: Read-only field shown for Mobile platforms (iOS / Android), pre-filled with the Preview URL value entered in the channel configuration for the selected platform.
* **Preview link**: Link generated for the selected test profile and, if you are using Content Experiment in your journey or campaign, for the selected treatment.
* **Adobe Experience Platform Assurance** *(product-specific)*: Product from Adobe CX Enterprise to help you inspect, proof, simulate, and validate how you collect data or serve experiences in your mobile app.

**Guardrails:**

* Preview on device is not available when using decision policies or personalization contextual attributes.
* Context data is not simulated in Simulate content preview.
* For any other platform in the code-based configuration, if you added several URIs to your configuration (up to 10), you can select any of them for preview.

**Prerequisites and permissions:**

* You must have test profiles available to simulate which offers will be delivered to them.

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: AEP profiles (in the Simulate content (AEP profiles) label)
* Canonical name: Adobe Experience Platform Assurance — variants: Assurance
* Canonical name: Preview on device — variants: on-device preview

**FAQ:**

* **Do I need test profiles to preview a code-based experience?** Yes. You must have test profiles available to simulate which offers will be delivered to them.
* **Is context data simulated in the Simulate content preview?** No. Context data sent in live Edge requests is not simulated in Simulate content preview, which is content preview only.
* **Can I preview on device when my code-based experience uses decision policies?** No. Preview on device is not available when using decision policies or personalization contextual attributes.
* **How do I open the preview link in the mobile application?** Scan the QR code with your mobile device, then enter the PIN on your device to establish the Assurance session.
* **Do I need to refresh the preview link after updating the content?** No. When updating the content, or selecting a different test profile or treatment, the preview link is automatically refreshed.
* **What do the preview options depend on?** The preview options depend on the platform selected in your code-based configuration: Web, Mobile (iOS / Android), or any other platform.

**Related pages:**

* To create the test profiles needed for simulation: [create test profiles](/help/using/audience/creating-test-profiles.md)
* To simulate content variations with sample input data or AI auto-generation: [Learn how to simulate content variations](/help/using/test-approve/simulate-sample-input.md)
* For detailed information on how to select test profiles and preview your content: [Preview your content](/help/using/content-management/preview.md)
* When your code-based experience uses Experience Decisioning: [Experience Decisioning](/help/using/experience-decisioning/gs-experience-decisioning.md)
* For decision policies, with which preview on device is not available: [decision policies](/help/using/experience-decisioning/create-decision.md)
* For personalization contextual attributes, with which preview on device is not available: [personalization](/help/using/personalization/personalization-build-expressions.md)
* For the platform selected in your code-based configuration (Web, Mobile, other): [code-based configuration](/help/using/code-based/code-based-configuration.md)
* For the surface URI to preview on any other platform: [surface URI](/help/using/code-based/code-based-surface.md)
* When you use Content Experiment in your journey or campaign: [Content Experiment](/help/using/content-management/content-experiment.md)

**Personas:**

* **marketer:** Can select Simulate content to test content variations with sample input data or AI auto-generation. Can select Simulate content (AEP profiles) from the dropdown, then select Manage test profiles to select one or more test profiles. Can preview the decision items that qualify for each selected test profile when the code-based experience uses Experience Decisioning. The page states that this preview is content preview only, and context data sent in live Edge requests is not simulated. Where: "Preview your code-based experience".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** From the journey or campaign edit content screen or personalization editor, select Simulate content.
* **Success check:** A preview of your modified code-based experience is displayed.
* **Previous:** When you do not have test profiles available to simulate which offers will be delivered to them: [create test profiles](/help/using/audience/creating-test-profiles.md)

+++

<!-- ai-section-version: 1 | source-hash: 8cd84ca5 -->
