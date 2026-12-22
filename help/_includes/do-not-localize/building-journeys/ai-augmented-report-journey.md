---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to view and interpret the live report embedded in the journey canvas, covering the key profile flow metrics available for published journeys and journeys in Dry run mode.

**Intents:**
* View real-time journey performance metrics directly in the journey canvas
* Interpret Entered, Exited, Error, and Discarded profile counts for the journey and each activity
* Understand why profiles are discarded from a journey
* Troubleshoot missing or unexpected data in journey live reports
* Verify the required permission to access journey live reports

**Glossary:**
* **Live Reporting**: Real-time metrics displayed directly on the journey canvas covering the last 24 hours *(product-specific)*
* **Dry run mode**: A journey execution mode that simulates the journey without sending real messages, in which live reporting is also available *(product-specific)*
* **Discarded profiles**: Profiles that attempted to enter the journey but were rejected due to qualification mismatches, reentry restrictions, or identity issues *(product-specific)*
* **Exited (forced exit)**: Profiles that were removed from the journey while it was paused by a journey practitioner; always zero in Dry run mode *(product-specific)*

**Guardrails:**
* Live report data covers only the past 24 hours.
* Events are displayed with a minimum interval of two minutes from occurrence, typically within five minutes.
* The View journeys report permission is required to see live report data.
* Reporting data is only available for published journeys or journeys in Dry run mode; draft journeys generate no data.
* For Action activities, the Entered metric shows profiles passing through (not executed) in Dry run mode.
* The Exited (forced exit) metric is always zero in Dry run mode.
* The Entered count of an activity and the Delivered count of a message are different metrics and can differ.

**Terminology:**
* Canonical name: Live report (journey canvas) — Acronym: none — variants: journey live report, in-canvas reporting
* Synonyms: "Entered profiles" = "profiles who entered the journey"
* Do not confuse: "Live report" ≠ "Journey global report" (live report is the last 24 hours in the canvas; global report covers a wider historical time range in the reporting UI)

**FAQ:**
* **Q: How current is the data shown in the live report?** — Events from the past 24 hours are shown, with a minimum display delay of two minutes and typically within five minutes.
* **Q: Why can I not see any data in my journey live report?** — Check that you have the View journeys report permission, that the journey is published (not in draft), and that the journey name matches the name in the reporting dataset.
* **Q: What causes profiles to be discarded?** — Discards can occur due to audience qualification verb mismatches, reentry policy violations on recurring or event-triggered journeys, or missing/mismatched identity namespace on Read Audience activities.
* **Q: Is the live report available during Dry run mode?** — Yes; live reporting is available for both published live journeys and journeys running in Dry run mode.
* **Q: What does the Entered metric mean for Action activities in Dry run mode?** — It indicates profiles passing through the activity, since actions are not actually executed in Dry run mode.

**Personas:**

* **marketer:** Can check Entered profiles, Exited profiles, Profiles in error and Discarded profiles for journeys in Live or Dry run mode, directly within the journey canvas. Can access Entered, Exited (met exit criteria), Exited (forced exit) and Error for each activity within every journey in Live or Dry run mode. Can verify that the journey name matches the name stored in the reporting dataset if expected data does not appear in journey reports. The page states that displayed events occurred within the past 24 hours, with a minimum interval of two minutes between the event and its display. Where: "Live report in the journey canvas".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** For a journey in Live or Dry run mode, check the Entered profiles, Exited profiles, Profiles in error and Discarded profiles in the journey canvas.
* **Success check:** Live Reporting provides metrics from the last 24 hours directly within the journey canvas, with events typically displayed within five minutes.
* **Previous:** Before using Live Reporting on a journey in Dry run mode: [Dry run mode](/help/using/building-journeys/journey-dry-run.md)
* **Next:** To learn more about permissions when you see no data in your journey reports: [Learn more about permissions](/help/using/administration/permissions.md); If issues with missing reporting data persist after verifying the troubleshooting items: [Adobe support](/help/using/start/user-interface.md); To see how many profiles entered each node, and how they split across branches, with the Trace Journey Profile skill: [Coworker for journeys](/help/using/building-journeys/journeys-coworker-skills.md)

+++
