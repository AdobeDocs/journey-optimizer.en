---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The Consent level setting decides whether an unsubscribe is recorded for the email channel on the whole profile (Channel) or only for the email address that received the message (Identity).

**Intents:**

* Understand the difference between the Channel and Identity consent levels
* Understand how an opt-out affects a profile that has several email addresses
* Choose between Channel and Identity for opt-outs
* Know where the Consent level setting is available
* Know which unsubscribe actions the consent level applies to

**Glossary:**

* **Consent level**: The setting that controls where Journey Optimizer records an opt-out on the profile when a recipient unsubscribes *(product-specific)*
* **Channel**: The opt-out is recorded for the email channel on the whole profile and applies to every email address (identity) associated with that profile, whichever address received the message *(product-specific)*
* **Identity**: The opt-out is recorded only for the email address (identity) that received the message; other email addresses on the same profile are not affected *(product-specific)*
* **Identity**: The email address the message was sent to, as stored in the profile's identity namespace

**Guardrails:**

* The Consent level setting is available when you configure the List-Unsubscribe header in an email channel configuration, or a one-click opt-out link in the email content.
* Identity is the default level if nothing else is configured.
* The consent level only applies to unsubscribe actions, such as List-Unsubscribe and one-click opt-out.
* The consent level does not apply to spam complaints, which are handled by a separate mechanism.

**Terminology:**

* Canonical name: Consent level — variants: consent level for opt-outs, Consent level setting
* Synonyms: "identity" = "email address" (in the context of the Identity consent level)
* Do not confuse: "Channel" (opt-out recorded for the email channel on the whole profile, applies to every email address) ≠ "Identity" (opt-out recorded only for the email address that received the message)
* Do not confuse: unsubscribe actions (consent level applies) ≠ spam complaints (consent level does not apply)

**FAQ:**

* **Q: Where is the Consent level setting available?** — When you configure the List-Unsubscribe header in an email channel configuration, or a one-click opt-out link in the email content.
* **Q: What happens if a profile has two email addresses and the recipient unsubscribes from one with the Channel level?** — An email opt-out is recorded on the profile, and the recipient no longer receives marketing emails at either address.
* **Q: What happens in the same case with the Identity level?** — The opt-out is recorded only for the address that received the message; the other address continues to receive emails.
* **Q: Which level is the default?** — Identity, if nothing else is configured.
* **Q: When should I choose Identity?** — When profiles can carry several addresses collected over time, such as personal and work addresses, household members, or progressively collected data.
* **Q: Does the consent level apply to spam complaints?** — No. It only applies to unsubscribe actions, such as List-Unsubscribe and one-click opt-out.

**Personas:**

* **marketer:** Can choose the Channel or Identity consent level for opt-outs. Channel records the opt-out for the email channel on the whole profile. It applies to every email address associated with that profile, whichever address received the message. Identity records the opt-out only for the email address that received the message. The page states that Identity is the default level if nothing else is configured. Where: "Channel and identity".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Choose Identity when profiles can carry several addresses collected over time, such as personal and work addresses.
* **Success check:** With the Channel level, the opt-out applies to every email address on the profile. With the Identity level, the opt-out is recorded only for the email address that received the message.
* **Next:** The Consent level setting is available when you configure the List-Unsubscribe header in an email channel configuration: [List-Unsubscribe header](/help/using/email/list-unsubscribe.md); The Consent level setting is available when you configure a one-click opt-out link in the email content: [one-click opt-out link](/help/using/email/email-opt-out.md)

+++

<!-- ai-section-version: 1 | source-hash: 28415b25 -->
