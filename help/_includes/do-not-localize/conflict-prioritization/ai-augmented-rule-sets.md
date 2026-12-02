---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains how to group frequency capping, quiet hours, and journey capping rules into rule sets, how to create and activate rule sets, and how to access and manage them.

**Intents:**

* Choose between a Channel rule set and a Journey rule set
* Create a rule set, define its domain, and add rules to it
* Activate the rules of a rule set and the rule set itself
* Apply a rule set to a message or a journey, depending on the domain selected when creating the rule set
* Edit, activate, deactivate, or delete a rule set or a rule from the Administration > Business rules menu

**Glossary:**

* **Rule set**: A group of multiple rules that you apply to the journeys and campaigns of your choice *(product-specific)*
* **Channel rule set**: A rule set that applies rules to communication channels: frequency capping rules and quiet hours rules *(product-specific)*
* **Journey rule set**: A rule set that applies entry and concurrency capping rules to a journey *(product-specific)*
* **Rule set domain**: Channel or Journey, selected when creating the rule set; the parameters available for a rule depend on the rule set domain selected at the creation of the rule set *(product-specific)*
* **Global Default Rule Set**: A default rule set that is pre-created and active when accessing rule sets for the first time from the Administration > Business rules menu. It contains global rules that you can apply to control how often users receive messages across one or multiple channels, and all the rules defined in it apply to all selected channels, whether communications are sent from a journey or a campaign *(product-specific)*
* **Custom rule set**: A rule set you create, in addition to the Global Default Rule Set, that you can apply to any journey or campaign to apply specific capping rules *(product-specific)*
* **Draft**: The status of a rule when created; a rule with the Draft status is not yet impacting any message
* **Inactive**: The status of a deactivated rule or rule set; the rule does not apply to future message executions

**Guardrails:**

* You can create up to 10 rule sets for the channel domain and 10 rule sets for the journey domain, for a total of 20 rule sets.
* It can take up to 10 minutes for a rule or rule set to be fully activated. You do not need to modify messages or republish journeys for a rule to take effect.
* Deactivating a rule or rule set does not affect any messages currently in execution.
* Deactivating a rule or rule set does not affect or reset any counts on individual profiles.

**Prerequisites and permissions:**

* View Frequency Rules: Access and view business rules.
* Manage Frequency Rules: Create, edit or delete business rules.

**Terminology:**

* Canonical name: rule set

**FAQ:**

* **What types of rule sets can I create?** Channel rule sets, which apply frequency capping rules and quiet hours rules to communication channels, and Journey rule sets, which apply entry and concurrency capping rules to a journey.
* **How many rule sets can I create?** Up to 10 rule sets for the channel domain and 10 rule sets for the journey domain, for a total of 20 rule sets.
* **Does a rule impact messages as soon as it is created?** No. When created, a rule has the Draft status and is not yet impacting any message. To enable it, select the More actions button next to the rule and select Activate.
* **Do I need to republish journeys after activating a rule?** No. You do not need to modify messages or republish journeys for a rule to take effect, but it can take up to 10 minutes for a rule or rule set to be fully activated.
* **What happens when I deactivate a rule or a rule set?** Its status changes to Inactive and the rule does not apply to future message executions. Messages currently in execution are not affected, and counts on individual profiles are not affected or reset.
* **Where are rule sets listed?** All created rule sets display in the Administration > Business rules menu, sorted by last modification date.

**Examples:**

* Frequency capping rule in a Channel rule set: do not send more than 1 Email, Mobile message, Push, Direct mail, WhatsApp, or custom channel communication per day.
* Quiet hours rule in a Channel rule set: do not send email messages outside of the 8AM - 9PM timeslot.
* Journey rule set: do not enter profiles into more than one journey simultaneously.

**Related pages:**

* To learn more about permissions: [Permission levels](/help/using/administration/high-low-permissions.md)
* To configure journey capping rules and apply a rule set to a journey: [Journey capping](/help/using/conflict-prioritization/journey-capping.md)
* To configure frequency capping rules and apply capping rules to journey and campaign actions: [Frequency capping by channel and communication type](/help/using/conflict-prioritization/channel-capping.md)
* To configure quiet hours rules and apply them to journeys and campaigns: [Quiet hours](/help/using/conflict-prioritization/quiet-hours.md)

**Personas:**

* **marketer:** Can create a rule set from the Rules sets list with a unique name, a description, and a Channel or Journey domain. Can add rules to the rule set with Add rule. Can activate each Draft rule from the More actions button next to the rule. Can activate the rule set to be able to apply it to journeys and messages. The page states that it can take up to 10 minutes for a rule or rule set to be fully activated. Where: "Create and activate rule sets".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Access the Rules sets list, then select Create rule set.
* **Success check:** All created rule sets display in the Administration > Business rules menu, sorted by last modification date.

+++

<!-- ai-section-version: 1 | source-hash: 6f439f59 -->
