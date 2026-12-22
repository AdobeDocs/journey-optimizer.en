---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page explains the different ways a live journey can end — including the global 91-day timeout, manual closure to new entrances, and emergency stop — along with their effects on in-progress profiles.

**Intents:**

* Close a live journey to new entrances while allowing current profiles to complete it
* Stop a journey immediately to halt all in-progress profiles
* Understand the difference between Closed, Stopped, and Finished journey statuses
* Determine when a journey is considered "finished" based on its type and configuration
* Delete a journey once it has reached the Finished status

**Glossary:**

* **End tag**: An auto-generated, non-removable node displayed at the end of each journey path during authoring; its label can be changed *(product-specific)*
* **Close to new entrances**: A manual action that prevents new profiles from entering a journey while allowing existing profiles to complete their path *(product-specific)*
* **Global journey timeout**: The 91-day maximum duration after which a journey automatically switches to Finished status and all profile data is removed *(product-specific)*
* **Stopped status**: A journey state in which all in-progress profiles are immediately halted; the manual Stop action is used only for emergencies, though a non-recurring Read Audience journey also auto-transitions to Stopped after its run *(product-specific)*

**Guardrails:**

* Closed and Stopped journeys cannot be restarted or deleted; only a new version or duplicate can be created.
* Only journeys in Finished status can be deleted.
* Stopping a journey requires the Manage journeys permission; journeys with inline campaigns or messaging nodes also require Campaigns > Publish Campaigns permission.
* After the 91-day global timeout, all profile journey data is removed and remaining profiles are automatically exited.
* A non-recurring Read Audience journey without long-running Wait, Reaction, or event-triggered nodes automatically transitions to Stopped approximately 96 hours (~4 days) after its scheduled run. The journey remains in Live status during this buffer. Waves-based journeys, and journeys that use Send-Time Optimization, are excluded from this auto-stop and remain subject to the 91-day global timeout unless manually closed or stopped.

**Terminology:**

* Canonical name: Close to new entrances — Acronym: n/a — variants: close journey, manually close
* Do not confuse: "Stopped" journey ≠ "Closed" journey — stopped halts all profiles immediately; closed only blocks new entrances
* Do not confuse: "End tag" ≠ "End activity" — the End tag is auto-generated and cannot be removed; the End activity is a placeable canvas node

**FAQ:**

* **Q: What is the difference between closing and stopping a journey?** — Closing blocks new entrances but lets existing profiles finish; stopping immediately halts all profiles in their tracks.
* **Q: Why does a non-recurring journey remain in Live status for several days after its run?** — This is expected. AJO applies a safety buffer of ~96 hours (~4 days): 24 hours to allow in-flight sends to complete, plus 72 hours for Quiet Hours deferrals. The journey transitions to Stopped shortly after the buffer elapses.
* **Q: Do waves-based journeys auto-stop after ~96 hours?** — No. Waves-based journeys, and journeys that use Send-Time Optimization, are excluded from this automatic stop so they can stay active across all scheduled waves. They follow the standard 91-day journey timeout unless closed or stopped manually.
* **Q: When does a Read audience journey reach Finished status?** — For a non-recurring Read Audience journey: it auto-stops to Stopped approximately 96 hours (~4 days) after its scheduled run (safety buffer: 24h idle window + 72h Quiet Hours allowance). The journey remains in Live status during this buffer. If Wait, Reaction, or event nodes keep profiles active, the standard 91-day global timeout applies instead. Finished is reached when a Closed journey hits the 91-day global timeout, or per recurring-journey rules in the finished-definition table.
* **Q: Can I delete a Closed journey?** — No, only Finished journeys can be deleted.
* **Q: What happens to profiles still in a journey when the 91-day timeout hits?** — They are automatically exited from the journey at that point.
* **Q: Do I need special permissions to stop a journey?** — Yes, the Manage journeys permission is required, plus Campaigns > Publish Campaigns if the journey contains inline campaigns or messaging nodes.

**Personas:**

* **marketer:** Can close a live journey with Close to new entrances, so profiles already in it can finish but new users cannot enter. Can stop a Live or Paused journey with Stop, only in case of an emergency and if all journey processing must be ended immediately. Can select either option from the Ellipsis button in the list of journeys, or from the down arrow at the top-right of the journey. Can change the End tag label on each path of a journey with several paths, to make reports easier to read. The page states that a closed or stopped journey cannot be restarted or deleted, and that only finished journeys can be deleted. Where: "How a live journey ends".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** In the Journeys list, select the Ellipsis button to the right of the journey name, then select Close to new entrances.
* **Success check:** The journey has the status Closed and stops letting new individuals enter it.
* **Previous:** For practical guidance on when and how profiles should exit journeys, with real-world exit scenarios and best practices: [Journey entry and exit criteria guide](/help/using/building-journeys/entry-exit-criteria-guide.md); To stop a Paused journey directly, without resuming it to Live first: [Learn more about stopping a paused journey](/help/using/building-journeys/journey-pause.md)
* **Next:** To create a new version of a closed or stopped journey, which cannot be restarted or deleted: [create a new version](/help/using/building-journeys/publish-journey.md); To learn about journey reports, which are easier to read when each end of a journey with several paths has a label: [journey reports](/help/using/reports/live-report.md)

+++
