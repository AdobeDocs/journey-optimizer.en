---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to set up the permissions for IP warmup plans, prepare the Excel plan file with domain groups, access and manage IP warmup plans, and create an IP warmup plan in Journey Optimizer.

**Intents:**

* Assign the IP Warmup Configurations permissions to a role, or assign the Deliverability Consultant built-in role to a user, from the Permissions product.
* Fill in the Excel IP warmup plan template with the runs, phases and domain group columns that feed the plan.
* Define custom domain groups in the Custom Domain Group tab of the IP warmup plan file.
* Access the IP warmup plans from the Administration > Channels > Email settings > IP warmup plans menu and filter them on the status.
* Delete an IP warmup plan that has the Not started status.
* Create an IP warmup plan by giving it a name and a description, selecting the configuration to warm up and uploading the Excel file.

**Glossary:**

* **IP warmup** *(product-specific)*: an activity which consists in gradually increasing the volume of emails going out from your IPs and domain to the main Internet service providers (ISPs), in order to establish your reputation as a legitimate sender.
* **Run** *(product-specific)*: in the example of the page, each of the 17 days the plan spans over is called a run.
* **Phase** *(product-specific)*: in the example of the page, the plan is executed through phases, each of them containing at least one run.
* **Out-of-the-box domain groups** *(product-specific)*: the main domain groups you can add to your plan, listed in the OOTB Domain Groups tab of the IP Warmup plan template (Gmail, Microsoft, Yahoo, Apple, Comcast, Orange, La Poste, Italia Online, WP, United Internet, Bigpond, Docomo, Softbank, KDDI).
* **Custom domain group** *(product-specific)*: a domain group defined in the Custom Domain Group tab of the plan file, to which you can add all the subdomains each domain covers.
* **Others column** *(product-specific)*: the column of the Warmup Plan tab that contains all the remaining addresses from other domains which are not covered explicitly in the plan.
* **Engagement Days column** *(product-specific)*: the column of the Warmup Plan tab that allows you to specify the number of days over which engagement should be tracked or assessed.
* **Targeted column** *(product-specific)*: the column of the created plan that shows the sum of all the profiles targeted for each run, meaning all the profiles from each domain group that you defined, including the Others column if any.
* **Object level access control** *(product-specific)*: allows you to protect data and grant specific access to view and manage your plans.
* **Not started** *(status)*: no run has been activated yet.
* **Live** *(status)*: the plan changes to this status as soon as the first run in the first phase has been successfully activated.
* **Completed** *(status)*: the plan has been marked as completed.

**Guardrails:**

* The Warmup Plan tab can have up to 6 columns: 4 columns for domain groups, one for the Others column and one for the Engagement Days column.
* The Others column is optional: if it is omitted, emails will go to the specified domains only.
* Ensure that each domain is unique to its domain group and does not overlap with other domain groups or out-of-the-box domain groups.
* Make sure to use the format provided in the template for the IP warmup plan file.
* Only marketing configurations are available for selection when creating an IP warmup plan.
* The campaigns you want to associate with your IP warmup plan must use the same configuration as the plan.
* Only plans with the Not started status can be deleted. A deleted IP warmup plan is permanently deleted.
* If no label is assigned to your IP warmup plan, it will be open for viewing and editing by all users.

**Prerequisites and permissions:**

* One or more IP warmup campaigns created with a dedicated configuration and the corresponding option enabled, before you start creating your IP warmup plan.
* To access, create, edit and delete the IP warmup plans, the Deliverability Consultant role or IP warmup plans related permissions.
* The View IP warmup plans permission restricts access to viewing and publishing only. The Manage IP warmup plans permission allows users to both view and edit the plan.
* The IP Warmup Configurations resource offers the View IP Warmup Plans, Manage IP Warmup Plans and View IP Warmup Reports permissions, which you can select all at once if needed.
* An Excel template filled in with all the data that will feed your plan, before you create the IP warmup plan in the Journey Optimizer interface.

**Terminology:**

* Canonical name: Object level access control — Acronym: OLAC — variants: object level access control
* Canonical name: out-of-the-box domain groups — Acronym: OOTB (out-of-the-box) — variants: OOTB domain groups, OOTB Domain Groups tab, out-of-the-box main domain groups
* Canonical name: Internet service providers — Acronym: ISP — variants: ISPs

**FAQ:**

* **Who can access, create, edit and delete IP warmup plans?** Users with the Deliverability Consultant role or IP warmup plans related permissions.
* **Can I delete an IP warmup plan that is Live?** No. Only plans with the Not started status can be deleted, and the selected plan is permanently deleted.
* **What if a domain group I need is not listed in the OOTB Domain Groups tab?** Create a custom domain group in the Custom Domain Group tab. If you do not need custom domains, leave the Custom Domain Group tab empty.
* **What happens if I omit the Others column?** Emails will go to the specified domains only.
* **Which configuration do I select for the plan?** The configuration that you want to warm up. Only marketing configurations are available, and the campaigns you want to associate with the plan must use the same configuration.
* **What happens after I select Create?** All the phases, runs, columns and their content defined in the file you uploaded are automatically displayed in the Journey Optimizer interface.

**Troubleshooting:**

* **The upload of the IP warmup plan file fails:** make sure you are using the correct formatting and file format (.xls or .xlsx). Use the template provided to you by Adobe.

**Examples:**

* In the sample plan of the page, a plan spans over 17 days (called runs) to reach a target volume of over one million profiles, and is executed through six phases. Its six columns are three out-of-the-box domain groups (Gmail, Yahoo, and Microsoft), one custom domain group, the Others column and the Engagement Days column.
* The page states that the idea of the plan is to progressively increase the number of targeted addresses in each run, while reducing the number of runs for each phase.
* For a custom domain Roadrunner, the subdomains to include are such as roadrunner.com, nc.rr.com, tampabay.rr.com and rochester.rr.com.
* To have one custom domain group for Hotmail domains only and one for all other domains from the domain group Microsoft, create the Hotmail domain group and the Microsoft_X domain group in the Custom Domain Group tab, each on its own row, then create three columns in the IP Warmup Plan tab: Hotmail, Microsoft_X and Others. Domains outside Hotmail and from the domain group Microsoft will be gathered into the Others column.
* To copy and paste default domains into a custom domain group, paste them from the OOTB Domain Groups tab of the template or from the list on the page, then use Data > Text to columns..., Delimited and Semicolon in Excel so that each domain displays in a different column on the same row.

**Best practices:**

* Work with your deliverability consultant to make sure your IP warmup plan file is correctly set up.

**Related pages:**

* Before creating an IP warmup plan, to create campaigns with a dedicated configuration: [IP warmup campaigns](/help/using/configuration/ip-warmup-campaign.md)
* To select the configuration to warm up: [configuration](/help/using/configuration/channel-surfaces.md)
* For the email type of a configuration: [Learn more about email type](/help/using/email/email-settings.md)
* For the plan statuses, to define and activate runs, mark a plan as completed and execute the plan: [Execute the IP warmup plan](/help/using/configuration/ip-warmup-execution.md)

**Personas:**

* **admin:** Can assign the IP Warmup Configurations permissions to a role from the Permissions product: View IP Warmup Plans, Manage IP Warmup Plans and View IP Warmup Reports. Can assign the Deliverability Consultant built-in role to a user from the Users tab of the role dashboard. Can delete IP warmup plans that have the Not started status. The page states that if no label is assigned to your IP warmup plan, it will be open for viewing and editing by all users. Where: "Prerequisites and permissions".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Fill in the Excel IP warmup plan template with all the data that will feed your plan.
* **Success check:** All the phases, runs, columns and their content defined in the file you uploaded are automatically displayed in the Journey Optimizer interface.
* **Previous:** Before creating the plan, create one or more IP warmup campaigns with a dedicated configuration and the corresponding option enabled: [IP warmup campaigns](/help/using/configuration/ip-warmup-campaign.md)

+++

<!-- ai-section-version: 1 | source-hash: da3a5f61 -->
