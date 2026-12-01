---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

- **TL;DR:** This use case describes how to build an Adobe Journey Optimizer journey that gradually ramps up email delivery volume using a Profile cap condition to protect sender reputation during IP warming.

**Intents:**
- Build a journey to gradually increase email delivery volume for IP warming
- Configure a Profile cap condition to limit the number of recipients per delivery run
- Protect sender reputation when switching to a new email service provider, IP address, or domain
- Remove the volume cap condition once the IP is fully warmed up

**Glossary:**
- **IP warming**: The process of gradually increasing email send volume from a new IP address or domain to build sender reputation with mailbox providers *(product-specific)*
- **Profile cap**: A condition type in the Optimize activity that limits the maximum number of profiles that receive a message in a given journey run *(product-specific)*
- **Optimize activity**: A journey canvas activity used to apply conditions, targeting rules, or experimentation to control how profiles flow through a journey *(product-specific)*

**Guardrails:**
- A Profile cap condition must be set in the Optimize activity's Conditions method to control delivery volume.
- Profiles that exceed the cap take the alternate path defined in the journey.
- The profile cap limit should be increased gradually over time up to the total number of subscribers.

**Terminology:**
- Canonical name: Ramp-up deliveries — Acronym: none — variants: IP warming, IP warmup, delivery ramp-up
- Synonyms: "IP warming" = "IP warmup" = "sender reputation building"
- Do not confuse: "Profile cap" ≠ "audience size limit" (Profile cap is a per-run delivery limit; audience size is the total number of qualified profiles)

**FAQ:**
- **Q: Why do I need to ramp up deliveries when switching to a new IP or domain?** — A new IP or domain has no sending history, so mailbox providers may block or spam-folder messages until a positive reputation is established through gradual, increasing volume.
- **Q: How does the Profile cap condition control delivery volume?** — It sets a maximum number of profiles that can receive the message in a single journey run; profiles beyond that limit take an alternate path instead.
- **Q: When can I remove the Profile cap condition?** — Once the IP is fully warmed up and your sender reputation is established, you can remove the condition from the journey.
- **Q: Can I increase the cap gradually over time?** — Yes; you can update the Limit field in the Profile cap condition to progressively increase the number of recipients per run up to your full subscriber count.

**Personas:**

* **marketer:** Can create a journey to ramp up email deliveries and add an Optimize activity to it. Can add an Action activity with the Email channel selected to the nominal path after the Condition activity. Can remove the Profile cap condition after the IP has warmed up. The page states that when the journey runs, the message is sent to the entering profiles, up to the maximum number of profiles specified. Where: "Use case: ramp up your deliveries".
* **developer:** Can select the Conditions method in the Optimize activity settings and set the Type field to Profile cap. Can set the Limit field to the maximum number of recipients for the delivery. Can gradually increase this limit up to the total number of subscribers. The page states that when this limit is reached, the entering profiles take the alternate path. Where: "Guardrails".

**Onboarding:**

* **Level:** Intermediate, Experienced
* **First minimal step:** Create a journey to ramp up your email deliveries.
* **Success check:** When the journey runs, the message is sent to the entering profiles, up to the maximum number of profiles that you have specified. When this limit is reached, the entering profiles take the alternate path.
* **Next:** To read more about optimizing deliverability in Journey Optimizer: [optimizing deliverability in Journey Optimizer](/help/using/reports/deliverability.md)

+++
