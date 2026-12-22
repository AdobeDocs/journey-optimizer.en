---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The Adobe Journey Optimizer License usage dashboard displays your organization's license usage, including the Engageable Profiles count, and this page explains how to navigate it and troubleshoot a sudden spike in the Engageable Profiles count.

**Intents:**

* Access the License usage dashboard from Administration > License Usage, which opens the Overview tab that displays the dashboard.
* Check the number of Engageable Profiles for Adobe Journey Optimizer in the dashboard.
* Understand what can cause a sudden increase in the Engageable Profiles count.
* Investigate journeys, campaigns and decisioning targeting large audiences with Engageable Profiles queries or Query Service.
* Address a significant increase in the Engageable Profiles count by filtering audiences, reducing the addressable audience size and monitoring datasets enabled for profiling.

**Glossary:**

* **License usage dashboard** *(product-specific)*: A dashboard in the Adobe Journey Optimizer user interface that displays important information about your organization's license usage, as captured during a daily snapshot.
* **Engageable Profiles** *(product-specific)*: Unique profiles engaged through journeys, campaigns, or decisioning over a rolling 12-month window. Engageable Profiles are calculated using a customer's Addressable Audience: the audience engaged in the past 12 months using any of the Journey Optimizer capabilities, out of the total Addressable Audience, determines the count. If a profile enters multiple journeys, it is counted as one Engageable Profile for that sandbox.

**Guardrails:**

* The License usage dashboard is not updated in real time: changes appear after the next daily snapshot.
* Certain metrics (for example, compute hours, emails) are not displayed for development sandboxes, as indicated by `N/A` in the quota column.
* Only non-null values are displayed in the License usage dashboard: when metrics are zero or close to zero, they are not populated.
* The Engageable Profiles metric cannot decrease unless there is no engagement with certain profiles for over 12 months or if pseudonymous profiles are stitched to known ones.
* Deleting pseudonymous profiles affects both Journey Optimizer and Real-Time Customer Data Platform. Profile deletion is permanent.

**Prerequisites and permissions:**

* To view the License usage dashboard, you must have the View License Usage Dashboard permission.

**Terminology:**

* Canonical name: Engageable Profiles — variants: engageable profiles, Engageable Profiles count, Engageable Profiles metric
* Canonical name: Experience Cloud IDs — Acronym: ECID — variants: ECIDs
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Experience Platform, Platform

**FAQ:**

* **Is the License usage dashboard updated in real time?** No. It displays license usage as captured during a daily snapshot, and changes appear after the next snapshot.
* **Why does the quota column show `N/A` for some metrics?** Certain metrics (for example, compute hours, emails) are not displayed for development sandboxes, as indicated by `N/A` in the quota column.
* **Are metrics with zero values displayed in the dashboard?** No. Only non-null values are displayed: when metrics are zero or close to zero, they are not populated.
* **Is a profile that enters multiple journeys counted more than once?** No. It is counted as one Engageable Profile for that sandbox.
* **What may cause a sudden increase in the Engageable Profiles count?** A sudden increase may result from large audiences being targeted by new journeys or campaigns, changes in datasets enabled for Profile Service, or batch processing of audiences that have not been engaged recently.
* **When does the Engageable Profiles count decrease?** The count will naturally decrease if certain profiles remain unengaged for more than 12 months. The metric cannot decrease unless there is no engagement with certain profiles for over 12 months or if pseudonymous profiles are stitched to known ones.

**Troubleshooting:**

* **Sudden spike in the Engageable Profiles count** (for example, profiles increasing from hundreds of thousands to millions within a day). Possible causes: a sudden increase may result from large audiences being targeted by new journeys or campaigns, changes in datasets enabled for Profile Service, or batch processing of audiences that have not been engaged recently. Journeys, campaigns and decisioning involving new profiles are likely to lead to an increase in event counts in the Journeys datasets, contributing to the rise in the Engageable Profiles count. To resolve it:
    * Review recent journeys and campaigns targeting large numbers of profiles using Engageable Profiles queries or Query Service, and identify specific journey versions that contributed to the spike in profile counts.
    * Apply filters at the audience level before initiating journeys or campaigns to prevent unnecessary increases in Engageable Profiles, and ensure only relevant audiences are targeted during engagements.
    * To reduce the addressable audience size, delete pseudonymous profiles if necessary. You can set Pseudonymous Profile data expiration from the Settings of the Profile dashboard in Experience Platform.
    * Verify datasets enabled for profiling and ensure they do not contain excessive ECIDs (Experience Cloud IDs). If needed, delete datasets with high ECID counts and recreate them with reduced records.

**Related pages:**

* For the Adobe Journey Optimizer interface that provides the dashboard: [user interface](/help/using/start/user-interface.md)
* For a full explanation of how Engageable Profiles are defined and calculated: [Engageable Profiles and license usage](/help/using/audience/get-started-profiles.md)
* For sample queries to monitor and analyze your Engageable Profiles and to review journeys and campaigns targeting large numbers of profiles: [Engageable Profiles queries](/help/using/reports/query-examples.md)

**Personas:**

* **marketer:** Can open the License usage dashboard from Administration > License Usage, which opens the Overview tab that displays the dashboard. Can check the number of Engageable Profiles in the dashboard. The page states that the dashboard is not updated in real time: changes appear after the next snapshot. Where: "License usage dashboard".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Go to Administration > License Usage to open the Overview tab, which displays the dashboard.

+++

<!-- ai-section-version: 1 | source-hash: 7930de06 -->
