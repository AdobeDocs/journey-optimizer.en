---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This personalization use case iterates over nested profile arrays with conditional rules to build a health plan email that lists the prescriptions that are ready for pickup or recalled.

**Intents:**

* Send a single email to each profile that includes all prescriptions that are either ready for pick up or recalled.
* Iterate over the health plans of a profile with `{{#each profile.plans as |plan|}}` and display each plan name with `{{plan.name}}`.
* Iterate over the prescriptions of each health plan with `{{#each plan.prescriptions as |prescription|}}`.
* Include a prescription in the email only when its state is "ready" or "recall", with the condition `{%#if prescription.state = "ready" or prescription.state = "recall"%}`.
* Display the prescription ID, name and state of each included prescription with `{{prescription.prescription_id}}`, `{{prescription.name}}` and `{{prescription.state}}`.

**Glossary:**

* **Health plan:** An item of the profile's plans. A profile contains health plans, and each plan includes prescriptions. In the sample profile data, each plan has a planId, a name and a prescriptions array.
* **Prescription:** An item of a health plan's prescriptions. In the sample profile data, each prescription has a prescription_id, a name and a state.
* **Prescription state:** The state of a prescription. Prescriptions have various states, such as "ready", "recall" or "picked up".

**FAQ:**

* **How many emails does each profile receive in this use case?** A single email per profile, including all prescriptions that are either ready for pick up or recalled.
* **How does the template select the prescriptions to include?** Inside the loop on `plan.prescriptions`, the condition `{%#if prescription.state = "ready" or prescription.state = "recall"%}` keeps only prescriptions with the state "ready" or "recall".
* **How does the template handle several health plans?** The outer loop `{{#each profile.plans as |plan|}}` outputs each plan name in an `<h3>` heading, followed by a list of that plan's matching prescriptions.
* **Which profile fields does the template use for the greeting?** `{{profile.person.firstName}}` and `{{profile.person.lastName}}`.

**Examples:**

* Health plan prescriptions email: the sample profile of John Doe has Health Plan A (pres1, Medication A, state "ready"; pres2, Medication B, state "recall") and Health Plan B (pres3, Medication C, state "picked up"; pres4, Medication D, state "ready"). The rendered message lists pres1 and pres2 under Health Plan A and pres4 under Health Plan B; pres3 is not listed.

**Personas:**

* **developer:** Can iterate over the health plans of a profile with `{{#each profile.plans as |plan|}}` and display each plan name with `{{plan.name}}`. Can iterate over the prescriptions of each plan with `{{#each plan.prescriptions as |prescription|}}`. Can include a prescription only when its state is "ready" or "recall", with `{%#if prescription.state = "ready" or prescription.state = "recall"%}`. Can display the prescription ID, name and state with `{{prescription.prescription_id}}`, `{{prescription.name}}` and `{{prescription.state}}`. Can greet the profile with `{{profile.person.firstName}}` and `{{profile.person.lastName}}`. Where: "Health plan prescriptions email".

**Onboarding:**

* **Level:** Experienced
* **First minimal step:** Iterate over the health plans of each profile with `{{#each profile.plans as |plan|}}`, then over each plan's prescriptions with `{{#each plan.prescriptions as |prescription|}}`.
* **Success check:** The rendered message lists only the prescriptions with the state "ready" or "recall" under each health plan name.

+++

<!-- ai-section-version: 1 | source-hash: bc33a4d5 -->
