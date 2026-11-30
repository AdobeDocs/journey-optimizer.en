---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to manage your Adobe Journey Optimizer reports: analyze them in Customer Journey Analytics, define the report period, export and schedule reports, create simple metrics, explore data with the Insight builder, create audiences from reporting data and use Customer Journey Analytics templates.

**Intents:**

* Personalize your reports in your Customer Journey Analytics environment with Analyze in CJA.
* Export a report as a PDF or CSV file, or schedule the export of reports with Schedule export by choosing a File type, the recipients and a Frequency.
* Create a custom calculated metric in a report by combining two existing metrics selected in the report table, with Create metric from selection.
* Explore data with the Insight builder by building a query from a Dimension and a Metric chosen with the drop-down menus, and a Segment if needed.
* Create an audience from reporting data: right-click a cell of the report table and select Create audience, or start audience creation from the Journey canvas widget by selecting a node and right-clicking it.
* Create a Customer Journey Analytics template from Adobe templates, save it with Save as template, and choose it from the Select a template dropdown of your report in Journey Optimizer.

**Glossary:**

* **Analyze in CJA** *(product-specific)*: feature available in all reports that redirects you to your Customer Journey Analytics environment, where you can enrich your widgets with specialized Customer Journey Analytics metrics.
* **Time period filter**: filter located at the top right corner of a report. To modify it, you can select a custom start date and duration, or choose from preset options such as last week or two months ago. The report automatically updates once the filter is applied or modified.
* **Schedule export** *(product-specific)*: lets you automate the delivery of reports at weekly, monthly or yearly intervals to the recipients you enter. You can update, edit, cancel, or delete any of your scheduled exports.
* **Custom calculated metric**: metric you create directly within a report by combining two existing metrics. It appears next to the original metrics in your report.
* **Calculated metric builder**: where you name a new metric in the Title field and can also add a Description, choose the Decimal Places and a Format (Decimal, Time, Percent, or Currency), select the operator (such as addition, subtraction, multiplication, or division) that determines how the metric is calculated, and reorder the components if needed. If you own Customer Journey Analytics, you can further personalize your metrics with additional options.
* **Insight builder** *(product-specific)*: tool, available from the left-rail menu of a report, that creates tables and visualizations from your selected Dimensions and Metrics. By default, its date range is the one used in the report panel. You can use the Add breakdown or Add metric options to include additional dimensions.
* **Create audience window**: where you enter a Name and set a One-time date range for the audience you plan to publish.
* **Customer Journey Analytics templates**: templates you can leverage to enhance your Journey Optimizer reports. From the Select a template dropdown, you can choose between two template types: Adobe-provided default template and Customer-generated templates. If no template has been created, the Select a template dropdown does not appear in your reporting interface.

**Guardrails:**

* When you create audiences from reporting data, each organization is limited to publishing 25 audiences (hard limit).
* When you create audiences from reporting data, users can publish a maximum of 5 audiences per hour and 20 per day (hard limit).
* One-time audiences created from reporting data have a lifespan of 48 hours. If 25 audiences are published within that timeframe, additional audiences can only be published once the 48-hour period has elapsed.
* Schedule export lets you automate the delivery of up to 10 reports.
* With Create metric from selection, if you select more than two metrics, only the first two are used in the metric builder.
* A metric created in a report is included when you export the report as a PDF or CSV, but it is removed from the report once you exit it.
* In the Insight builder, you can only add up to three Dimensions, Metrics and Segments (hard limit).

**Prerequisites and permissions:**

* Analyze in CJA is exclusively available to users with a Customer Journey Analytics license.

**Terminology:**

* Canonical name: Customer Journey Analytics — Acronym: CJA
* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Custom calculated metric — variants: simple metric
* Canonical name: Calculated metric builder — variants: metric builder
* Canonical name: Scheduled export — variants: scheduled report

**FAQ:**

* **What is the default report period?** By default, the filter period for a campaign or journey is set to its start and end dates. If there is no end date, the filter defaults to the current date.
* **Which formats can I export my reports to?** You can export your reports to PDF or CSV formats from Share. A CSV file generated at the report level contains detailed information for each widget, including its title and data.
* **How do I edit or delete a scheduled export?** Select Share and select Manage schedules. From the list of scheduled exports, choose the one you want to update and make the necessary changes, or select one and select Delete.
* **Where can I use an audience created from reporting data?** You can use the newly created audience with a Journey or Campaign.
* **How do I make my report appear in Journey Optimizer when I provide the details of a Customer Journey Analytics template?** Make sure to choose Journey Optimizer under Use cases and specify the corresponding Journey Optimizer activity type and activity. This enables your report to appear in Journey Optimizer.
* **Can I create a template directly from my Journey Optimizer report?** Yes. Access your campaign or journey report, select Analyze in CJA and customize the default template by following the template creation steps.

**Personas:**

* **marketer:** Can export a report as a PDF or CSV file from Share. Can automate the delivery of up to 10 reports at weekly, monthly or yearly intervals with Schedule export. Can create a custom calculated metric by combining two existing metrics selected in the report table, with Create metric from selection. Can build a query in the Insight builder from a Dimension and a Metric, and a Segment if needed. Can create an audience by right-clicking a cell of the report table and selecting Create audience. Can also start audience creation from the Journey canvas widget by selecting a node and right-clicking it. Can publish a maximum of 5 audiences per hour and 20 per day. Can use the newly created audience with a Journey or Campaign. Can choose a previously created template from the Select a template dropdown of a report in Journey Optimizer. Where: "Intents".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Apply a time period filter, located at the top right corner of the report.
* **Success check:** The report will automatically update once the filter is applied or modified.

+++

<!-- ai-section-version: 1 | source-hash: ee19ecee -->
