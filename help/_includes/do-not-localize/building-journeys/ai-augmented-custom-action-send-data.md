---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page walks through a journey-based IP warming use case that gradually ramps up email delivery volume using a Profile cap condition to protect sender reputation.

**Intents:**

* Build an IP warming journey to gradually increase email send volume
* Configure a Profile cap condition to limit the number of recipients per delivery
* Add an Action activity with the Email channel to the nominal journey path
* Remove the profile cap condition once IP warming is complete

**Glossary:**

* **IP warming**: The process of gradually increasing email send volume from a new IP address to establish sender reputation *(product-specific)*
* **Profile cap**: A condition type in Journey Optimizer that limits the maximum number of profiles that can take a specific journey path *(product-specific)*
* **Nominal path**: The primary branch of a journey that profiles follow when conditions are met *(product-specific)*

**Guardrails:**

* A Profile cap condition must be set on the Condition activity to control delivery volume during IP warming.
* Profiles exceeding the cap limit are routed to the alternate path.
* After your IP has warmed up, you can remove the cap condition.

**Terminology:**

* Canonical name: IP warming — Acronym: n/a

**FAQ:**

* **Q: Why do I need to warm up my IP?** — If you recently moved to another email service provider, IP address, or email domain or subdomain, you need to establish your reputation as a sender; otherwise, deliveries might be blocked or moved to recipients' spam folders.
* **Q: What happens to profiles that exceed the profile cap?** — They take the alternate path defined in the Condition activity.
* **Q: How do I increase the cap over time?** — Edit the Limit field in the Condition activity settings and gradually raise it up to your total subscriber count.
* **Q: When can I remove the profile cap condition?** — After your IP has warmed up, you can remove this condition.

**Personas:**

* **marketer:** Can create a journey to ramp up email deliveries and add an Optimize activity to it. Can add an Action activity with the Email channel selected to the nominal path after the Condition activity. Can complete the journey with the activities of their choice and remove the condition after the IP has warmed up. Where: "Intents".
* **developer:** Can select the Conditions method in the Optimize activity settings and set the Type field to Profile cap. Can set the Limit field to the maximum number of recipients for the delivery and gradually increase it up to the total number of subscribers. The page states that when this limit is reached, the entering profiles take the alternate path. Where: "FAQ".

**Onboarding:**

* **Level:** Intermediate, Experienced
* **First minimal step:** Create a journey to ramp up your email deliveries.
* **Success check:** When the journey runs, the message is sent to the entering profiles up to the maximum number of profiles specified. When this limit is reached, the entering profiles take the alternate path.
* **Next:** To read more about optimizing deliverability in Journey Optimizer: [optimizing deliverability in Journey Optimizer](/help/using/reports/deliverability.md)

+++
