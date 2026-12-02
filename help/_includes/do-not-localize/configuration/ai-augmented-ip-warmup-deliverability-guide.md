---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This guide covers the deliverability fundamentals, preparation steps and best practices that help you build sender reputation when you launch email campaigns with new IP addresses or domains in Adobe Journey Optimizer.

**Intents:**

* Understand the four pillars that mailbox providers use to evaluate every sender.
* Complete the pre-flight checklist before you begin warming up your IP addresses.
* Adjust the sample four-week warmup calendar to fit your specific sending requirements, and work with your deliverability consultant to create a customized plan.
* Run an IP warmup with the IP warmup plans feature: create IP warmup campaigns, set up the plan, execute phases, and monitor and adjust.
* Track IP warmup performance with live reports and all time reports, against the target metrics.
* Address common issues during the warmup with the troubleshooting playbook.

**Glossary:**

* **IP warmup:** Gradually demonstrating to mailbox providers that your new infrastructure is legitimate and wanted before you scale to full sending volume. It primarily addresses the Complaints, Engagement and Infrastructure pillars.
* **Four key pillars:** The criteria mailbox providers (Gmail, Yahoo, Microsoft, Apple Mail, and others) use to evaluate every sender: Complaints (did recipients mark your messages as spam), Engagement (do recipients open, click, or reply to your emails), Infrastructure (is your sending infrastructure authenticated, stable, and trustworthy) and Content (does your message content appear legitimate and valuable).
* **IP warmup plans** *(product-specific)*: An Adobe Journey Optimizer feature that eliminates the need for manual volume capping through complex journey setups and ensures a standardized approach to building sender reputation.
* **Live reports** *(product-specific)*: Real-time measurement and visualization of your campaigns, accessed from the Last 24hrs tab.
* **All time reports** *(product-specific)*: Reports that leverage Customer Journey Analytics to analyze data from Adobe Experience Platform and create custom visualizations.

**Guardrails:**

* Authentication issues (SPF, DKIM, DMARC) cannot be resolved through volume ramping. Ensure these are correctly configured before you begin sending.

**Prerequisites and permissions:**

* Reserve fixed IP(s) and delegate subdomains in Adobe Journey Optimizer, from Administration > Channels > Email settings > Subdomains. All future reputation attaches to these infrastructure elements.
* SPF and DKIM are automatically handled by Adobe after subdomain delegation and channel configuration creation.
* Ensure a DMARC record (p=none) is configured for all delegated subdomains. When delegating a new subdomain, you can set up DMARC directly in the interface.
* Configure seed list monitoring by adding seed addresses when creating your channel configuration. It detects inbox placement issues early in the warm-up process.
* Build a Phase 1 high-engagement audience of less than 5,000 contacts who opened or clicked in the last 30 days.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO
* Canonical name: Ultimate daily volume — Acronym: UDV
* Canonical name: Customer Journey Analytics — Acronym: CJA
* Canonical name: Adobe Experience Platform — Acronym: AEP — variants: Platform
* Canonical name: IP warmup — variants: warm-up

**FAQ:**

* **What do mailbox providers evaluate?** Every sender is evaluated on four key pillars: Complaints, Engagement, Infrastructure and Content.
* **Can volume ramping fix authentication issues?** No. Authentication issues (SPF, DKIM, DMARC) cannot be resolved through volume ramping; ensure they are correctly configured before you begin sending.
* **How do I set up an IP warmup plan?** Access Administration > Channels > Email settings > IP warmup plans and upload your phased warmup template prepared with your deliverability consultant.
* **Are profiles from previous runs contacted again?** No. The system automatically excludes profiles from previous runs to prevent over-contacting.
* **What should I do if Yahoo returns temporary failures (421 errors)?** Pause sending for 24 hours, then restart at the previous tier. The likely cause is that volume increased too quickly.
* **Is it better to slow down the warmup or repair reputation later?** It is better to slow down your warmup than to attempt to repair a damaged sender reputation later.

**Troubleshooting:**

* **Yahoo temporary failures (421 errors):** Likely cause: volume increased too quickly. Recommended action: pause sending for 24 hours, then restart at the previous tier.
* **Open rate below 2% across seed accounts:** Likely cause: IP blocklisting. Recommended action: check Google Postmaster Tools and Microsoft SNDS; open a deliverability ticket if needed.
* **Complaint rate exceeds 0.3%:** Likely cause: mis-targeted or stale audience. Recommended action: audit segment definitions and exclude chronic complainers from your suppression list.

**Examples:**

* Sample four-week warmup calendar, based on percentage of your ultimate daily volume (UDV). Adjust these numbers to fit your specific sending requirements and work with your deliverability consultant to create a customized plan:
  * Days 1–3, 0.5% of UDV: your most engaged recipients; use short, plain-text format with a clear call-to-action above the fold.
  * Days 4–7, 1% of UDV: engaged users plus recent buyers; add a lightweight hero image, limit links to 3 or fewer.
  * Days 8–14, 5% of UDV: broader active subscriber list; introduce your standard email template, but avoid heavy promotional content.
  * Days 15–21, 25% of UDV: active plus lightly-inactive subscribers; use normal marketing content while monitoring complaint rates closely.
  * Days 22–28, 50–100% of UDV: full list (respecting suppression lists); transition to your steady-state sending cadence.

**Best practices:**

* Monitor these target metrics throughout your warmup:
  * Complaint rate target threshold ≤ 0.1%. If exceeded, audit segment and suppress chronic complainers.
  * Hard bounce rate target threshold ≤ 2%. If exceeded, review list quality and hygiene practices.
  * Open rate target threshold ≥ 10%. If too low, verify you are targeting engaged audiences.
* Always prioritize maintaining healthy metrics over aggressive volume ramping.
* Track complaint, bounce, and engagement rates daily and adjust your strategy before ISPs penalize you.
* Mailbox providers favor predictable sending patterns; avoid sudden volume spikes or irregular sending schedules.
* Once you have completed your warmup plan and metrics have stabilized:
  * Keep daily volume increases below 30% week-over-week to preserve your established reputation.
  * Schedule quarterly reputation health checks to identify and address issues proactively.
  * Continue to prioritize engaged recipients and implement re-engagement campaigns for inactive subscribers.
  * Regularly verify that your SPF, DKIM, and DMARC records remain properly configured.

**Related pages:**

* For step-by-step instructions on implementing IP warmup plans: [Get started with IP warmup plans](/help/using/configuration/ip-warmup-gs.md)
* To reserve fixed IPs and delegate subdomains: [Delegate subdomains](/help/using/configuration/delegate-subdomain.md)
* For channel configuration creation: [Set up channel configurations](/help/using/configuration/channel-surfaces.md)
* To check or set up the DMARC record of delegated subdomains: [DMARC record](/help/using/configuration/dmarc-record.md)
* To add seed addresses for seed list monitoring: [Use seed lists](/help/using/configuration/seed-lists.md)
* To create the Phase 1 high-engagement audience: [Build segment definitions](/help/using/audience/creating-a-segment-definition.md)
* To create campaigns with the IP warmup plan activation option enabled: [Create IP warmup campaigns](/help/using/configuration/ip-warmup-campaign.md)
* To set up your plan and upload your phased warmup template: [Create an IP warmup plan](/help/using/configuration/ip-warmup-plan.md)
* To execute phases and monitor the plan: [Execute the IP warmup plan](/help/using/configuration/ip-warmup-execution.md)
* For live reports from the Last 24hrs tab: [Campaign live report](/help/using/reports/campaign-live-report.md)
* For all time reports with Customer Journey Analytics: [Get started with all time report](/help/using/reports/report-gs-cja.md)
* To exclude chronic complainers: [Manage suppression list](/help/using/configuration/manage-suppression-list.md)

**Personas:**

* **admin:** Can reserve fixed IP(s) and delegate subdomains from Administration > Channels > Email settings > Subdomains. Can check that a DMARC record (p=none) is set up for all delegated subdomains. Can configure seed list monitoring by adding seed addresses when creating the channel configuration. The page states that authentication issues (SPF, DKIM, DMARC) cannot be resolved through volume ramping. Where: "Pre-flight checklist".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Navigate to Administration > Channels > Email settings > Subdomains to reserve fixed IP(s) and delegate subdomains.

+++

<!-- ai-section-version: 1 | source-hash: be866b4b -->
