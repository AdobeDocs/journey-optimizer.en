---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Rule sets group frequency capping, quiet hours, and journey capping rules so you can apply them to the journeys and campaigns of your choice.

**Intents:**

* Understand the difference between Channel rule sets and Journey rule sets.
* Create a rule set with a unique name, a description, and a domain.
* Add rules to a rule set and activate them.
* Activate a rule set to be able to apply it to journeys and messages.
* Edit, activate, deactivate, or delete rules and rule sets from the Business rules menu.

**Glossary:**

* **Rule set** *(product-specific)*: a group of multiple rules that you apply to the journeys and campaigns of your choice.
* **Rule set domain** *(product-specific)*: the domain you select when creating a rule set, Channel or Journey. The parameters available for a rule depend on the rule set domain selected at its creation.
* **Channel** domain *(product-specific)*: a rule set domain that applies capping rules or quiet hours rules to communication channels.
* **Journey** domain *(product-specific)*: a rule set domain that applies entry and concurrency capping rules to a journey.
* **Global Default Rule Set** *(product-specific)*: the default rule set that is pre-created and active when you first access rule sets from the Administration > Business rules menu. It contains global rules that you can apply to control how often users receive messages across one or multiple channels.
* **Draft** status: the status of a newly created rule; the rule is not yet impacting any message.
* **Inactive** status: the status of a deactivated rule or rule set; the rule does not apply to future message executions.

**Guardrails:**

* You can create up to 10 rule sets for the channel domain and 10 rule sets for the journey domain, for a total of 20 rule sets.
* A newly activated rule or rule set can take up to 10 minutes to take effect.
* If you update a quiet hours rule that is already applied to channel actions, the change can take up to 12 hours to take effect.

**Prerequisites and permissions:**

* View Frequency Rules: access and view business rules.
* Manage Frequency Rules: create, edit or delete business rules.

**Applicability:**

* Global Default Rule Set: all the rules defined in this rule set apply to all selected channels, whether communications are sent from a journey or a campaign.
* Custom rule sets: you can apply them to any journey or campaign to apply specific capping rules.
* You can apply a rule set to a message or a journey, depending on the domain selected when creating the rule set.

**Terminology:**

* Canonical name: rule set — variants: rule sets.
* Variant: the page also refers to the Rules sets list.
* Do not confuse: "Global Default Rule Set" ≠ custom rule sets (see Applicability).
* Do not confuse: "Channel" domain ≠ "Journey" domain (see Glossary).
* Do not confuse: "Draft" status ≠ "Inactive" status (see Glossary).

**FAQ:**

* **Where do I find rule sets?** All created rule sets display in the Administration > Business rules menu, sorted by last modification date.
* **Does a new rule apply as soon as I save it?** No. A new rule has the Draft status and is not yet impacting any message. To enable it, select the More actions button next to the rule and select Activate.
* **Do I need to modify messages or republish journeys after activating a rule or rule set?** No. You do not need to modify messages or republish journeys. A newly activated rule or rule set can take up to 10 minutes to take effect.
* **What happens when I deactivate a rule or rule set?** Its status changes to Inactive and the rule does not apply to future message executions. Any messages currently in execution are not affected.
* **Does deactivating a rule or rule set reset profile counts?** No. Deactivating a rule or rule set does not affect or reset any counts on individual profiles.
* **How do I edit a rule set?** Select the rule set name. The contextual menu on the top right enables you to edit the name and description of the rule set, activate it, and delete it. For each rule, the More actions button enables you to edit the rule, activate it and delete it.

**Examples:**

* Frequency capping rule (Channel rule set): do not send more than 1 Email, Mobile message, Push, Direct mail, WhatsApp, or custom channel communication per day.
* Quiet hours rule (Channel rule set): do not send email messages outside of the 8AM - 9PM timeslot.
* Journey rule set: do not enter profiles into more than one journey simultaneously.

**Related pages:**

* To configure journey rules and apply a rule set to a journey: [Journey capping](/help/using/conflict-prioritization/journey-capping.md)
* To configure channel rules and apply capping rules to journey and campaign actions: [Frequency capping by channel and communication type](/help/using/conflict-prioritization/channel-capping.md)
* To configure quiet hours rules and apply them to journeys and campaigns: [Quiet hours](/help/using/conflict-prioritization/quiet-hours.md)

**Personas:**

* **marketer:** Can create a Channel or Journey rule set, add rules with Add rule, then activate each rule and the rule set. The page states that a newly activated rule or rule set can take up to 10 minutes to take effect. Where: "Create and activate rule sets".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Access the Rules sets list, then select Create rule set.
* **Success check:** The rule set displays in the Administration > Business rules menu, where rule sets are sorted by last modification date.
* **Next:** To configure the journey rules of a rule set with the Journey domain: [Journey capping](/help/using/conflict-prioritization/journey-capping.md); To configure the channel rules of a rule set with the Channel domain: [Frequency capping by channel and communication type](/help/using/conflict-prioritization/channel-capping.md)

+++

<!-- ai-section-version: 1 | source-hash: b8073c3d -->
