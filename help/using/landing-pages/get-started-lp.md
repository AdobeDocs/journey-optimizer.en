---
solution: Journey Optimizer
product: journey optimizer
title: Get started with landing pages
description: Learn about landing pages in Journey Optimizer
feature: Landing Pages, Subscriptions
topic: Content Management
role: User
level: Beginner
keywords: landing, landing page, start, get start
exl-id: 0da96e32-52ad-4cc3-bac4-844b1f39ed16
TQID: 'https://experienceleague.adobe.com/wr4XGNostKoN8jZ50VRAQPoGg9tsNhMOyJGEt1mASso'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: dc22c819-3f29-4e91-8b7d-5c6719831141
    internal-label: Content management
  - id: fe338112-e2ce-4876-8989-fc4d497613f1
    internal-label: Email
  - id: af6bcde9-4f08-5a7a-9651-da0a28d11b0a
    internal-label: Subscriptions
  - id: bb359667-ec7d-4d4b-8663-5850fc219d32
    internal-label: Administration
subfeature_v2:
  - id: b19d9237-76be-466d-a869-aacf2d72205f
    internal-label: Landing pages
  - id: fb9a80eb-bebc-492f-a0e9-584595621ebb
    internal-label: Publish
  - id: e30b0a1a-b594-47b8-af94-1e3a2be6df11
    internal-label: Get started
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
topic_v2:
  - id: aa2f3246-cb95-4b30-8899-fdf7d73550cc
    internal-label: Reporting
---
# Get started with landing pages {#get-started-lp}

>[!BEGINSHADEBOX]

**On this page:** Landing pages turn a click from an email, ad, or campaign into a dedicated web destination where customers opt in or out, manage their preferences, and share profile data — helping you grow consented audiences and capture the first-party data that powers personalization.

>[!ENDSHADEBOX]

A landing page is a standalone web page that a user is directed to after clicking through from an email, a website, an ad, or any other digital location.

[!DNL Journey Optimizer] allows you to create and design landing pages to direct your users to online forms where they can opt in or opt out from receiving your communications or a specific service such as a newsletter.

## When to use landing pages {#when-to-use}

Use landing pages when you want to:

* Let customers **opt in or opt out** of marketing communications or a specific service or newsletter from a link in an email or campaign—including subscription lists for targeted services. [Read more](lp-use-cases.md#subscription-to-a-service)
* **Collect consent** before sending communications and send a **confirmation email** upon opt-in or opt-out. [Read more](lp-use-cases.md#send-confirmation-email)
* **Capture or update profile data** using forms on **[!UICONTROL Data Capture]** landing pages—for progressive profiling, preferences, registrations, and similar scenarios. [Read more](#data-capture-lp)
* Publish a **public landing page** that anonymous visitors can open from a shared URL and use to submit data to a non-profile enabled dataset (Limited Availability). [Read more](lp-anonymous.md)
* Redirect users to a **dedicated web form** without building an external page outside of [!DNL Journey Optimizer]
* Build **responsive landing pages** using [!DNL Journey Optimizer]'s content design capabilities

## How it works {#how-it-works}

### Before you start {#prerequisites}

Before creating a landing page, complete these setup steps:

1. **Configure a subdomain** — Set up a subdomain dedicated to hosting your landing pages. [Learn more](lp-subdomains.md)
1. **Create a landing page preset** — A preset defines the subdomain and other settings applied to your landing pages. [Learn more](lp-presets.md#lp-create-preset)
1. **Create a subscription list** (for subscription use cases) — Required if you want customers to subscribe to or unsubscribe from a specific service. [Learn more](subscription-list.md)
1. **Create a form** (for data capture use cases) — Required when you want to embed a form on a **[!UICONTROL Data Capture]** landing page and send submissions to [!DNL Experience Platform]. [Learn more](lp-forms.md)

### Create the landing page {#create-lp}

Creating and deploying a landing page follows this sequence:

1. **Create and configure your landing page** — Select a preset, set up the primary page, and add any required subpages. [Learn more](create-lp.md#create-landing-page)
1. **Design the page** — Build the page content and form using [!DNL Journey Optimizer]'s drag-and-drop editor. [Learn more](design-lp.md)
1. **Test and publish your landing page** — Preview the page, test form behavior, then publish to make it live. [Learn more](create-lp.md#test-landing-page)
1. **Link in a message or journey** — Add the landing page URL to an email, campaign, or journey action so customers can reach it. [Learn more](../email/message-tracking.md#insert-links)

➡️ [Learn more about configuring subscriptions and creating landing pages in this video](#video)

<table style="table-layout:fixed"><tr style="border: 0;">
<td>
<a href="create-lp.md">
<img alt="Create landing pages" src="../assets/do-not-localize/lp-subscription.jpeg">
</a>
<div><a href="create-lp.md"><strong>Create landing pages</strong></a>
</div>
<p>
</td>
<td>
<a href="subscription-list.md">
<img alt="Create subscription lists" src="../assets/do-not-localize/lp-list.jpg">
</a>
<div>
<a href="subscription-list.md"><strong>Create subscription lists</strong></a>
</div>
<p></td>
<td>
<a href="lp-forms.md">
<img alt="Use forms in your landing pages" src="../assets/do-not-localize/lp-design.jpg">
</a>
<div>
<a href="lp-forms.md"><strong>Use forms in your landing pages</strong></a>
</div>
<p>
</td>
<td>
<a href="../reports/lp-report-live.md">
<img alt="Reporting" src="../assets/do-not-localize/lp-reporting.jpg">
</a>
<div>
<a href="../reports/lp-report-live.md"><strong>Reporting</strong></a>
</div>
<p>
</td>
</tr></table>

## Data capture with landing pages {#data-capture-lp}

**[!UICONTROL Data Capture]** landing pages let you embed published forms so visitors can submit attributes that are written to your [!DNL Adobe Experience Platform] dataset through the streaming connection configured in your form preset. [Learn how to create and embed forms in a landing page](lp-forms.md)

You can use Data Capture landing pages in two ways:

* **For known profiles:** data capture through landing page forms is supported for existing profiles identified in [!DNL Adobe Experience Platform]. The landing page should be opened from a **personalized link** (for example from an email campaign) so the profile identity can be resolved when the page loads.

* **For anonymous visitors:** you can also publish a Data Capture landing page on a **public URL** to capture data from visitors who are not identified. In that case, Adobe strongly recommends using a non-profile enabled dataset, so that the data does not create or enrich any profile. [Learn more about public landing pages](lp-anonymous.md)

### Use cases for known profiles {#data-capture-use-cases-known}

| Use case | What it does |
| --- | --- |
| **Progressive profile enrichment** | Collect additional attributes from known customers, such as phone number, date of birth, or location, through a personalized landing page to enrich their existing [!DNL Experience Platform] profile for segmentation and personalization. |
| **Preference center update** | Allow known subscribers to manage their communication preferences (channel, topic interests). Changes are typically reflected in their [!DNL Experience Platform] profile within about 15 minutes. |
| **Event or webinar registration** | Capture event-specific data from known profiles on a registration page, update the profile with registration attributes, and trigger a confirmation journey. |
| **Loyalty or program enrollment** | Let existing customers enroll in loyalty programs or membership tiers by submitting additional details, enriching the profile for downstream targeting. |
| **Competition or contest entry** | Let known customers enter competitions or sweepstakes, and write entry-specific details (answers, preferences, or declarations) to the profile to support eligibility, winner selection, and follow-up journeys. |

### Use cases for public landing pages {#data-capture-use-cases-public}

| Use case | What it does |
| --- | --- |
| **Event or webinar sign-up** | Collect registrations from visitors who open a public link shared on your website, on social channels, or in a campaign. |
| **Survey or feedback collection** | Gather answers or feedback from visitors who are not necessarily identified in [!DNL Experience Platform]. |
| **Open competition entry** | Let anyone with the link enter a competition or sweepstakes, and collect the entry details in a dataset. |

## How-to video {#video}

The video below shows how to create a subscription list, set up landing pages to opt in to or opt out from a service, integrate the opt-in/opt-out option to a message and configure relevant journeys.

>[!VIDEO](https://video.tv.adobe.com/v/341280?quality=12&learn=on)

➡️ **See it in practice:** Explore [landing page use cases](lp-use-cases.md) for step-by-step examples covering subscription management, confirmation emails, and data capture scenarios.

{{$include /help/_includes/do-not-localize/landing-pages/ai-augmented-get-started-lp.md}}
