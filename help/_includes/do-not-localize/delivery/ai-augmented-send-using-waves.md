---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** Wave sending schedules the delivery of outbound messages in controlled batches, called waves, in read audience journeys, action campaigns and orchestrated campaigns, instead of sending all messages at once.

**Intents:**

* Enable wave sending in a read audience journey by selecting the Deliver journey action in waves option in the properties of the Read Audience activity.
* Enable wave sending in an action campaign by selecting Deliver campaign actions in waves in the Schedule tab of the campaign.
* Enable wave sending in an orchestrated campaign by enabling the Deliver in waves toggle under Wave schedule in the Schedule tab of a channel activity.
* Set the number of waves to deliver.
* Define how the audience is distributed across the waves and when each wave runs, with equal waves, a custom distribution or a custom schedule.

**Glossary:**

* **Wave:** A controlled batch of outbound messages delivered on a schedule, as part of a send split into several batches. *(product-specific)*
* **Equal waves:** The default way to define waves: the audience is split into waves of equal size, with a fixed interval between wave starts, and subsequent waves are scheduled automatically. Best for straightforward, evenly timed sends. *(product-specific)*
* **Custom distribution:** The option to set the size of each wave manually, as a percentage of the total audience or, with Numbers, as an absolute number of profiles. Best for progressive ramp-ups or uneven audience splits. *(product-specific)*
* **Custom schedule:** Defining a specific start date and time for each wave with Schedule each wave; waves do not need to be evenly spaced. Best when you need precise timing that does not follow a regular interval. *(product-specific)*

**Guardrails:**

* You must define at least 2 waves and you can add up to 10 waves.
* The minimum interval between the start of two waves is 30 minutes.
* A wave start cannot be set in the past.
* In read audience journeys, a wave start cannot be before the journey start. In action campaigns and orchestrated campaigns, a wave start cannot be before the campaign start.
* In read audience journeys, the last wave must be scheduled within 6 days and 18 hours of the journey start (hard limit). Scheduling the last wave beyond this window triggers a validation error and prevents the journey from entering test mode or going live.
* In read audience journeys, splitting the audience into waves can take up to 1 hour. Profiles may not enter the journey until the split is complete.
* Within a single read audience journey version, two waves never run at the same time: the next wave starts only after the previous wave has finished, even when this is later than its scheduled time.
* In read audience journeys, wave starts can be delayed when the platform applies quota limits or when system capacity is under heavy load.
* When wave sizes are percentages, all waves must total 100%. A warning is displayed if this is not the case.
* When wave sizes are numbers, the system does not validate total coverage. Profiles that the waves do not cover are sent in an extra default wave.

**Applicability:**

* Applies to outbound channels only: Email, Mobile message and Push.
* Does not apply to Direct mail: Direct mail is not currently supported for wave sending.
* Inbound channels (such as Web, In-app or Code-based experiences) are not affected by wave sending configuration.
* Applies to read audience journeys with the As soon as possible and Once scheduler types.
* Not available for recurring, event-triggered, business-event, test mode or dry-run journeys.
* Applies to action campaigns that contain an outbound action. The Deliver campaign actions in waves option is only displayed when an outbound action is selected in the Actions tab of the campaign.
* Applies to orchestrated campaigns at the channel activity level, independently for each channel activity in the campaign.
* Not available for recurring or signal-triggered orchestrated campaigns.

**Terminology:**

* Canonical name: Wave sending — variants: send using waves
* Canonical name: Read audience journey — variants: read-audience journey
* Do not confuse: "Custom distribution" (the size of each wave) ≠ "Custom schedule" (the start date and time of each wave).
* Do not confuse: audience membership (evaluated once at activation) ≠ profile attributes (read at the time each wave processes).

**FAQ:**

* **What happens if the sum of my wave sizes exceeds the total audience?** The first wave sends to the full audience, and the remaining waves have no profiles left and do not execute. For example, 100,000 profiles in the first wave for an audience of 80,000.
* **What happens if the sum of my wave sizes is less than the total audience?** The system automatically adds a final wave named default for the remaining profiles, and schedules it 1 minute after the last configured wave. Its profiles receive the message.
* **Can I assign different content or audience segments to individual waves?** No. You can only define the size and timing of each wave. The same audience and message content applies to all waves.
* **Is the audience re-evaluated before each wave, or is it fixed at activation?** The audience is evaluated once at activation, when the journey is triggered or the campaign or activity is started. A snapshot of qualifying profiles is used across all waves. However, profile attributes are read at the time each wave processes, so personalization attributes reflect the state of the profile when that wave runs.
* **Is consent checked again for each wave?** Yes. Consent and suppression checks are re-applied at send time for each wave. If a profile opts out between two waves, the profile does not receive messages in subsequent waves.
* **Does wave sending work with inbound channels or direct mail?** No. Wave sending applies to outbound channel actions only (Email, Mobile message and Push notifications). Direct mail messages cannot be sent in waves.

**Examples:**

* Equal waves with a 2-hour interval: first wave at 9:00 AM, second at 11:00 AM, third at 1:00 PM, fourth at 3:00 PM.
* Custom distribution with percentages: 15%, 20%, 25%, 40%. Custom distribution with numbers: 10,000; 50,000.
* Custom schedule: waves at 9:00 AM, 11:00 AM, 5:00 PM and 8:30 PM.
* Call center or response management: if your call center handles 200 inbound calls per hour, send five waves of 1,000 mobile messages, one hour apart.
* High volume and deliverability: split an audience of 2,000,000 profiles into four equal waves of 500,000 profiles, started two hours apart.
* IP warm-up: when using a new platform or IP address, progressively increase volume (for example, 10% in the first wave, then 15%, 20%, and so on) to build sending reputation gradually. If wave sizes are numbers, make sure they cover the whole audience, because the remaining profiles are sent in a final default wave.

**Related pages:**

* To configure the Read Audience activity and the journey schedule: [Use an audience in a journey](/help/using/building-journeys/read-audience.md)
* To create or open an Action campaign: [Action campaign](/help/using/campaigns/create-campaign.md)
* To select an outbound action in the Actions tab of the campaign: [Configure the campaign action](/help/using/campaigns/campaign-action.md)
* To set the start date, end date and frequency of an Action campaign: [Schedule an Action campaign](/help/using/campaigns/campaign-schedule.md)
* To configure channel activities in the orchestrated canvas: [Channel activities in Orchestrated campaigns](/help/using/orchestrated/activities/channels.md)

**Personas:**

* **marketer:** Can enable wave sending in a read audience journey, an action campaign or an orchestrated campaign, then set the number of waves. Can define wave size and timing with equal waves, a custom distribution or a custom schedule. The page states that you must define at least 2 waves and you can add up to 10 waves. Where: "Configure wave sending".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** Double-click the Read Audience activity of your journey and select the Deliver journey action in waves option.
* **Previous:** Before enabling wave sending in a journey, start the journey with a Read Audience activity: [Read Audience](/help/using/building-journeys/read-audience.md); Before enabling wave sending in an action campaign, create or open an Action campaign that contains an outbound action: [Action campaign](/help/using/campaigns/create-campaign.md)

+++

<!-- ai-section-version: 1 | source-hash: b0feb664 -->
