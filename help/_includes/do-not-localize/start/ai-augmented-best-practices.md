---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** This page gives Journey Optimizer best practices for identity stitching, omnichannel personalization and journey guardrails, so you can build reliable use cases and scale efficiently within system limits.

**Intents:**

* Understand how the Identity Service stitches the login identifier (CRMID) and the web browser identifier (ECID) into a merged profile after a person logs in.
* Choose the identity to use to launch a journey that re-engages a site visitor 30 minutes after abandonment.
* Time an omnichannel communication that combines information from a newly installed app or browser session with known or logged in information.
* Check, from the Overview tab under Journeys, how many journeys were active within the last 24 hours that had active profiles.
* Lower the number of live journeys in a sandbox and the number of activities within a journey.

**Glossary:**

* **Identity Service** *(product-specific)*: The service that Adobe Journey Optimizer leverages to merge profiles and personalize experiences for the user. It stitches identities together.
* **Identity graph** *(product-specific)*: Allows marketers to understand which devices a person is associated with across various channels. The graph can contain identities that represent a person (CRMID) or a web browser (ECID).
* **Merged profile**: The '360-degree view' of a person that the Identity Service creates by stitching identities together. When someone browses your site, then logs in, all prior data from that session can be associated to the login user.
* **CRMID**: The identity that represents a person. It is the login identifier.
* **ECID**: The identity that represents a web browser. The page calls it the cookie-based identity.
* **Initial stitching of identities**: When a person logs in, the login identifier (CRMID) is associated to the web browser identifier (web or mobile app session). Usually, this login event generates an identity graph that links CRMID with ECID.

**Guardrails:**

* Initial stitching of identities can take 30 min - 4 hours to complete.
* After the initial stitching, any data sent in with either of the two identities is associated to the merged profile and available for personalization in Journey Optimizer in real-time. Updating the profile with the latest behavioral data can take up to 1 minute to complete.
* If you need to use information from a newly installed app or browser session combined with known or logged in information, the communication needs to be sent out after the stitching of these identities has occurred. This can vary per customer.
* Journey Optimizer has a guardrail of 50 activities in a journey canvas, designed to help in readability, QA and troubleshooting. The number of activities in a journey appears in the upper left section of the journey canvas when you come within 10 activities of this limit.
* As you near the milestone of 100 live journeys at one time in a sandbox, an orange overlay and a warning sign appear in the interface. If you need to extend your journeys beyond 100 live journeys at a time, create a ticket for customer care.

**Prerequisites and permissions:**

* For omnichannel engagement on web, email, push, etc., you must have the addresses for communication available on the profile at time of engagement.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO — variants: Journey Optimizer
* Canonical name: Customer Journey Analytics — Acronym: CJA
* Canonical name: activity — variants: node (the page uses "activities in a journey canvas" and "nodes on the canvas")

**FAQ:**

* **How long does the initial stitching of identities take?** It can take 30 min - 4 hours to complete.
* **Which identity should be used to re-engage a site visitor 30 minutes after abandonment?** Use the identity with the data, ECID, which is the cookie-based identity, to launch the journey.
* **When should a communication that combines newly installed app or browser session information with logged in information be sent?** After the stitching of these identities has occurred. The page encourages waiting at a minimum 30 minutes to get the highest volume of profiles.
* **What happens as you near 100 live journeys at one time in a sandbox?** An orange overlay and a warning sign appear in the interface. To extend beyond 100 live journeys at a time, create a ticket for customer care.
* **When can a Read audience journey be moved to Journey Optimizer Campaigns?** Consider it when the journey has just one action, no waits/decisions, or send time optimization. Campaigns are better suited for single step engagement.
* **Where does the number of activities in a journey appear?** In the upper left section of the journey canvas, when you come within 10 activities of the guardrail of 50 activities.

**Examples:**

* Re-engaging a site visitor 30 minutes after abandonment (for example an abandoned cart email): to capture 100% of visitors who gave their email address or app install within the last 30 mins, use the cookie-based identity (ECID) to launch the journey. This assumes that your email address, push token or other address for the experience is associated to the ECID.

**Best practices:**

* For omnichannel engagement, to make sure the addresses for communication are available on the profile consistently and timely, make sure your data is associated to the identity you would like to use.
* When a communication combines newly installed app or browser session information with known or logged in information, the page encourages waiting at a minimum 30 minutes to get the highest volume of profiles.
* If you are nearing your limit of live journeys, go to the Overview tab under Journeys to see how many journeys were active within the last 24 hours that had active profiles. You can check the number of profiles entering and exiting the journey in this section.
* If you are nearing your limit of live journeys, next, in the Journey inventory section, filter all journeys by Status = "Live" and Type = "Read audience", and sort by Publication date (oldest to newest). Stop all live journeys that had a schedule to run Once or As soon as Possible that are older than a day and only have one action.
* If your Read audience journey has just one action, no waits/decisions, or send time optimization, consider moving it to Journey Optimizer Campaigns. One of the key differences between Campaign and Journeys is whether you feel it is important to actively listen to user engagement to determine the next step and engage with another action.
* To lower the number of activities within a journey, check the condition steps. There are many instances where you can move the conditions into segment definition or audience composition.
* If the same conditions are repeated across multiple journeys (consent checks, suppressions), consider moving them as part of segment definition. For example, a condition to check "email address is not empty" across multiple journeys can be included as part of segment definition.
* If your journey has several conditions splitting the audience to see the numbers at each step, consider using Customer Journey Analytics or other reporting solutions that are better suited for analysis.
* If you are nearing the limit of nodes on the canvas, consider consolidation of actions with dynamic parameters or content to serve the right content instead of explicit nodes.
* If you have a Read Audience journey with a batch segment (A) and you are using an inAudience streaming segment (B) within the journey to exclude (A-B), consider moving that logic to the segmentation logic and use the exclusion as part of the segmentation logic itself.

**Personas:**

* **marketer:** Can go to the Overview tab under Journeys to check the number of profiles entering and exiting the journey. Can filter all journeys in the Journey inventory section by Status = "Live" and Type = "Read audience", then sort by Publication date. Can stop all live journeys that had a schedule to run Once or As soon as Possible that are older than a day and only have one action. Can consider moving a Read audience journey with just one action, no waits/decisions, or send time optimization to Journey Optimizer Campaigns. The page states that Journey Optimizer has a guardrail of 50 activities in a journey canvas. Where: "Scale with Journey guardrails".

**Onboarding:**

* **Level:** Intermediate
* **First minimal step:** If you are nearing your limit of live journeys, go to the Overview tab under Journeys.

+++

<!-- ai-section-version: 1 | source-hash: 8578addb -->
