---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to create a web experience through a journey or a campaign in Adobe Journey Optimizer, edit and test its content, redirect visitors to another URL, and publish, activate or stop it.

**Intents:**

* Add a web experience to a journey with an Action activity that has Web selected as the action type, and select or create the web configuration to use.
* Create a web campaign of type Scheduled - Marketing or API-triggered - Marketing/Transactional, and select or create the web configuration.
* Edit web content with the web designer (Edit web page) or with the non-visual editor (Add a modification).
* Preview modified web pages with Simulate content or Simulate content (AEP profiles), and share the test URL with your team and stakeholders.
* Redirect visitors to another existing URL instead of authoring a new variation in the web designer.
* Publish a web journey, activate a web campaign, or stop a live web journey or campaign.

**Glossary:**

* **Web designer** *(product-specific)*: the editor used to author a web experience using a visual editor, opened with the Edit web page button.
* **Non-visual editor** *(product-specific)*: the non-visual edition mode, used by unselecting the Visual editor option and selecting Add a modification, to edit web content without loading the visual editor.
* **Simulate content** *(product-specific)*: tests content variations with sample input data or AI auto-generation.
* **Simulate content (AEP profiles)** *(product-specific)*: selected from the Simulate content dropdown to preview with test profiles and add a test profile to check your web page.
* **Test URL**: a URL you can copy and paste in any browser so that your team and stakeholders can preview the new web experience before the campaign goes live. The content it displays is the one personalized for the test profile used when the content simulation was generated in Journey Optimizer.
* **Redirect to URL** *(product-specific)*: redirects the visitors of your page to another existing URL rather than authoring a new variation in the web designer.
* **Scheduled - Marketing**: a campaign type that executes the campaign immediately or on a specified date. Scheduled campaigns are aimed at sending marketing messages and are configured and executed from the user interface.
* **API-triggered - Marketing/Transactional**: a campaign type that executes the campaign using an API call. API-triggered campaigns are aimed at sending either marketing or transactional messages, that is messages sent out following an action performed by an individual, such as a password reset or a cart purchase.
* **Live** (status): the status a web journey takes after it is published and a web campaign takes after it is activated. Each recipient can see the modifications you added to your website.
* **Scheduled** (status): the status of a web campaign with a defined schedule until the start date and time are reached.

**Guardrails:**

* Custom upload (CSV) audiences are not supported for web experiences.
* In a journey, as Web is an inbound experience activity, it comes with a 3-day Wait activity.
* Legacy native channel activities (Email, Push, Mobile messages, In-app, Web, Code-based experience, and Content Card) are deprecated as of the March 2026 release. Existing journeys using these activities continue to work without any changes, and no migration is required.
* A web journey that takes the Live status is read-only.
* After you select Publish for a web journey, it can take up to 15 minutes for the changes to be available live on your website.
* After you select Activate for a web campaign, it can take up to 15 minutes for web campaign changes to be available live on your website.
* If you activate a web journey or campaign impacting the same pages as another journey or campaign which is already live, all the changes are applied to your web pages.
* If multiple journeys or campaigns update the same elements of your website, the highest priority journey or campaign takes precedence.
* When Redirect to URL is selected, the website preview does not display anymore and the Visual editor toggle button is disabled.
* Once a web journey or campaign is stopped, you cannot edit or activate it again. You can only duplicate it and activate the duplicated journey or campaign.

**Prerequisites and permissions:**

* If this is your first time creating a web experience, make sure you follow the web channel prerequisites.
* If your campaign is subject to an approval policy, you need to request approval to be able to activate your web experiences.

**Terminology:**

* Canonical name: Adobe Experience Platform — Acronym: AEP
* Canonical name: web designer — variants: visual editor

**FAQ:**

* **Can I add more than one inbound action to a web experience in a journey?** Yes. From the Actions tab, you can add one or more inbound actions to your web experience by selecting the Add action button.
* **How long does it take for my web changes to be live?** It can take up to 15 minutes after you select Publish for a web journey, or Activate for a web campaign.
* **What happens if several live journeys or campaigns update the same element of my website?** The highest priority journey or campaign takes precedence.
* **Can I use a custom upload (CSV) audience for a web experience?** No. Custom upload (CSV) audiences are not supported for web experiences.
* **Which content does the test URL display?** The content personalized for the test profile used when the content simulation was generated in Journey Optimizer.
* **Can I edit or activate a stopped web journey or campaign again?** No. You can only duplicate it and activate the duplicated journey or campaign.

**Examples:**

* Content experiment with Redirect to URL: create a web campaign with two treatments. In Treatment A, author a web experience using the web designer for half of your targeted population. In Treatment B, select Redirect to URL for the other half and enter the URL of a page with an alternate design that you authored outside of Journey Optimizer. Once the web campaign is live, you can track how the web experience you authored in Journey Optimizer is performing for the visitors of your page against those who were redirected to the external landing page.

**Related pages:**

* Before you create your first web experience: [Web channel prerequisites](/help/using/web/web-prerequisites.md)
* To create a journey: [Create a journey](/help/using/building-journeys/journey-gs.md)
* To learn about the activity you drag from the palette: [Action activity](/help/using/building-journeys/journey-action.md)
* To select or create the web configuration: [Web configuration](/help/using/web/web-configuration.md)
* To add one or more inbound actions to your web experience: [Add multiple inbound actions](/help/using/delivery/multiple-inbound-actions.md)
* For the Wait activity that comes with Web in a journey: [Wait activity](/help/using/building-journeys/wait-activity.md)
* To create a campaign: [Create an Action campaign](/help/using/campaigns/create-campaign.md)
* To trigger a campaign using APIs: [Learn how to trigger a campaign using APIs](/help/using/campaigns/api-triggered-campaigns.md)
* For the guardrail on custom upload (CSV) audiences: [About Adobe Experience Platform audiences](/help/using/audience/target-audiences.md)
* To author your experience using a visual editor: [web designer](/help/using/web/web-visual-editor.md)
* To edit web content without loading the visual editor: [non-visual editor](/help/using/web/web-non-visual-editor.md)
* To simulate content variations: [Learn how to simulate content variations](/help/using/test-approve/simulate-sample-input.md)
* To select test profiles and preview your content: [Content Management](/help/using/content-management/preview-test.md)
* To compare two different experiences: [Content experiment](/help/using/content-management/content-experiment.md)
* To track how the redirected and authored experiences perform: [experimentation campaign report](/help/using/reports/campaign-global-report-cja-experimentation.md)
* For campaigns subject to an approval policy: [Get started with journeys & campaigns approval](/help/using/test-approve/gs-approval.md)
* To verify that your journey has no error: [Troubleshoot errors before testing or publishing your journey](/help/using/building-journeys/troubleshooting.md)
* To learn more about publishing journeys: [Publish the journey](/help/using/building-journeys/publish-journey.md)
* To learn more about activating campaigns: [Review and activate an Action campaign](/help/using/campaigns/review-activate-campaign.md)
* To monitor your web journeys and campaigns once live: [Monitor your web experiences](/help/using/web/monitor-web-experiences.md)
* For more information on how to configure a campaign: [Get started with campaigns](/help/using/campaigns/get-started-with-campaigns.md)

**Personas:**

* **marketer:** Can add an Action activity with Web selected as the action type to a journey, enter a Label and select or create the web configuration to use. Can create a web campaign of type Scheduled - Marketing or API-triggered - Marketing/Transactional, select the Web action and select or create the web configuration. Can edit the web content with the web designer through Edit web page, or with the non-visual editor through Add a modification. Can select Redirect to URL in a treatment to compare two different experiences in a content experiment. The page states that custom upload (CSV) audiences are not supported for web experiences. Where: "Define a web experience through a journey or a campaign".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Drag and drop an Action activity from the Actions section of the palette and select Web as the action type.
* **Success check:** Your web journey takes the Live status and is now read-only, and each recipient of your journey can see the modifications you added to your website.
* **Previous:** Before you add an Action activity with the Web channel selected to a journey, create the journey: [Create a journey](/help/using/building-journeys/journey-gs.md)
* **Next:** Once your web campaign is live, track how the authored experience performs against the redirected one: [experimentation campaign report](/help/using/reports/campaign-global-report-cja-experimentation.md)

+++

<!-- ai-section-version: 1 | source-hash: 061d5848 -->
