---
solution: Journey Optimizer
product: journey optimizer
title: List of components
description: Learn how to use data from your report
feature: Reporting
topic: Content Management
role: User
level: Intermediate
exl-id: aa060d8e-23e2-4bab-b709-636077eb5d20
TQID: 'https://experienceleague.adobe.com/4gzLvShm8zKHTfFLYU7FR8LxaC3F1uUs9HXcln6NL5w'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: b49ca41f-eb7a-4f4b-abeb-a97c06fd0c04
    internal-label: Track and monitor
  - id: a9f73820-6899-47c2-a597-3fec28ab756a
    internal-label: Reporting
subfeature_v2:
  - id: d145add9-d5b9-481b-aa8a-e15e6bb7f813
    internal-label: Performance monitoring
  - id: a7289281-9ae4-47b1-b8cf-4028b98af776
    internal-label: Deliverability
  - id: b5afe8bf-bda6-41b5-ba06-922638872d63
    internal-label: Metrics catalog
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
topic_v2:
  - id: aa2f3246-cb95-4b30-8899-fdf7d73550cc
    internal-label: Reporting
  - id: d095671a-1355-40aa-8b5f-06c33c68080b
    internal-label: Security
  - id: e1e0219c-f879-479f-8427-888ed2a6e9c2
    internal-label: Insights
  - id: f4e6943a-c91a-4134-a2c7-f4f20cfff2f0
    internal-label: Privacy
  - id: ff2b9b37-92e0-45fc-b853-379d44c08c89
    internal-label: Audience segmentation
---
# List of metrics {#list-of-components-global}

>[!BEGINSHADEBOX]

**On this page:** Find definitions for the metrics used in Adobe Journey Optimizer reports across delivery types, including journey, email, mobile, push, in-app, landing page, direct mail, content card, web, and code-based experience metrics.

>[!ENDSHADEBOX]

The tables below give you the list of metrics used in reports and their definitions depending on the delivery type.

## Journey metrics {#journey-metrics}

<table> 
 <thead> 
  <tr> 
   <th> Metric<br/> </th> 
   <th> Definition<br/> </th> 
</tr>
 </thead> 
 <tbody> 
<tr> 
<td>Journey engagement</td> 
<td>Total number of unique individuals who received messages sent through the journey, representing distinct profiles that reached a designated action point in the journey.</td> 
</tr> 
<tr> 
<td>Journey enters</td> 
<td>Total number of individuals who reached the entry event of the journey.</td> 
</tr>
<tr> 
<td>Journey exits</td> 
<td>Total number of individuals who exited the journey.</td> 
</tr>
<tr> 
<td>Journey failures</td> 
<td>Total number of individual journeys that were not successfully executed.</td> 
</tr>
<tr> 
<td>Unique Journey enters</td> 
<td>Total number of individuals who reached the entry event of the journey, with multiple interactions of the same profile not taken into account.</td> 
</tr>
<tr> 
<td>Unique Journey exits</td> 
<td>Total number of individuals who exited the journey, with multiple interactions of the same profile not taken into account.</td> 
</tr>
<tr> 
<td>Unique Journey failures</td> 
<td>Total number of individual journeys that were not successfully executed, with multiple interactions of the same profile not taken into account.</td> 
</tr>
 </tbody> 
</table>

## Email metrics {#email-metrics}

<table> 
 <thead> 
  <tr> 
   <th> Metric<br/> </th> 
   <th> Definition<br/> </th> 
  </tr>
 </thead> 
 <tbody>
  <tr> 
   <td> Bounces<br/> </td> 
   <td> Total of errors cumulated during the sending process and automatic return processing in relation to the total number of sent messages.<br/> </td> 
  </tr>
  <tr> 
   <td> Bounce rate<br/> </td> 
   <td> Percentage of emails that resulted in a bounce, relative to the total number of sent emails.<br/> </td> 
  </tr> 
  <tr> 
   <td> Click through open rate (CTOR)<br/> </td> 
   <td> Number of times the email was opened.<br/> </td> 
  </tr>
  <tr> 
   <td> Click through rate (CTR)<br/> </td> 
   <td> Percentage of users who interacted with the email.<br/> </td> 
  </tr>
  <tr> 
   <td> Clicks<br/> </td> 
   <td> Number of times a content was clicked in an email.<br/> </td> 
  </tr> 
  <tr> 
   <td> Delivered <br/> </td> 
   <td> Number of messages successfully sent, in relation to the total number of sent messages.<br/></td> 
  </tr> 
  <tr> 
   <td> Delivery Rate<br/> </td> 
   <td> Percentage of messages successfully sent.<br/> </td> 
  </tr>
  <tr> 
   <td> Error Reason<br/> </td> 
   <td> Name of the specific original cause of the error. <a href="exclusion-list.md">Learn more about error reasons</a>.<br/> </td> 
  </tr>
  <tr> 
   <td>Estimated Email Opens<br/> </td> 
   <td>Estimate of total email opens that accounts for both direct opens by profiles and automated opens triggered by mail servers. This metric adjusts for opens triggered by mail servers for privacy or security scanning by applying an open rate calculated from recipients who manually opened the email to those whose emails were only opened by mail servers.<br/> </td> 
  </tr>
  <tr> 
   <td> Offer click rate<br/> </td> 
   <td> Percentage of users who interacted with the offer.<br/> </td> 
  </tr>
  <tr> 
   <td> Offer impression rate<br/> </td> 
   <td> Percentage of opened offers compared to the number of sent offers.<br/> </td> 
  </tr>
  <tr> 
   <td> Offer name<br/> </td> 
   <td> Name of the offer added in the delivery. For more information on placement, refer to this <a href="../offers/offer-library/creating-personalized-offers.md">page</a>.<br/> </td> 
  </tr>
  <tr> 
   <td> Offer sent<br/> </td> 
   <td> Total number of sends for the offer.<br/> </td> 
  </tr> 
  <tr> 
   <td> Opens<br/> </td> 
   <td> Number of times the message was opened.<br/> </td> 
  </tr> 
  <tr> 
   <td> Send Errors<br/> </td> 
   <td> Total number of errors that occurred during the sending process preventing it from being sent to profiles.<br/> </td> 
  </tr> 
  <tr> 
   <td> Send exclusions<br/> </td> 
   <td> Number of profiles which have been excluded by Adobe Journey Optimizer. <a href="exclusion-list.md">Learn more about how exclusions are counted</a>.<br/> </td> 
  </tr>
  <tr> 
   <td> Placement name<br/> </td> 
   <td> Name of your placement used to display your offer. For more information on placement, refer to this <a href="../offers/offer-library/creating-placements.md">page</a>. </td> 
  </tr>
  <tr> 
   <td> Spam complaints<br/> </td> 
   <td> Number of times a message was declared as spam or junk.<br/> </td> 
  </tr> 
  <tr> 
   <td> Targeted<br/> </td> 
   <td> Number of profiles that qualified for the audience before exclusions, suppressions, or consent removals were applied. In journeys with re-entrance enabled, a profile may be targeted multiple times.<br/> </td> 
  </tr>
  <tr> 
   <td>Unique Bounces<br/> </td> 
   <td> Number of unique profiles for whom at least one email resulted in a bounce.</td> 
  </tr>
  <tr> 
   <td>Unique Bounce Rate<br/> </td> 
   <td>Percentage of unique profiles whose email bounced at least once, based on the total number of unique sends.</td> 
  </tr>
  <tr> 
   <td> Unique Clicks<br/> </td> 
   <td> Number of profiles who clicked on a content in an email.<br> Note that when calculating unique clicks, the last 10 days are taken into account. If a profile registers multiple clicks within the 10-day period, they will be counted as unique clicks. However, if a profile has 2 clicks more than 10 days apart, they will not be considered as unique clicks.<br/> </td> 
  </tr>
  <tr> 
   <td>Unique Click through open rate<br/> </td> 
   <td> Percentage of unique profiles who clicked on a link after opening the email, based on unique opens. </td> 
  </tr>
  <tr> 
   <td> Unique Click through rate<br/> </td> 
   <td> Percentage of unique profiles who clicked on at least one link in the email, relative to the number of unique delivered emails. </td> 
  </tr>
  <tr> 
   <td> Unique Delivered<br/> </td> 
   <td> Number of unique profiles who successfully received at least one email.</td> 
  </tr>
  <tr> 
   <td> Unique Email Unsubscribes<br/> </td> 
   <td> Number of profiles who unsubscribed from your emails.<br/> </td> 
  </tr>
  <tr> 
   <td> Unique Estimated Email Opens<br/> </td> 
   <td> Estimate of the number of unique email recipients who likely opened the email. This metric aims to provide a more accurate count of individual engagement triggered by mail servers for privacy or security scanning by applying a unique open rate calculated from unique profiles who manually opened the email to those whose emails were only opened by mail servers.<br/> </td> 
  </tr>
  <tr> 
   <td> Unique Opens<br/> </td> 
   <td> Number of profiles who opened the delivery. <br> Note that when calculating unique opens, the last 10 days are taken into account. If a profile registers multiple opens within the 10-day period, they will be counted as unique opens. However, if a profile has 2 opens more than 10 days apart, they will not be considered as unique opens.<br/> </td> 
  </tr> 
  <tr>
  <tr> 
   <td> Unique Sends<br/> </td> 
   <td>Number of unique profiles for whom at least one email was attempted to be sent.<br/> </td> 
  </tr>
  <tr> 
   <td> Unique Send Errors<br/> </td> 
   <td>Number of unique profiles that encountered at least one sending error during the outbound process.<br/> </td> 
  </tr>
  <tr> 
   <td> Unique Send Exclusions<br/> </td> 
   <td>Number of unique profiles excluded from receiving messages due to eligibility rules, audience segmentation, or profile status. <a href="exclusion-list.md">Learn more about how exclusions are counted</a>.<br/> </td> 
  </tr>
  <tr> 
   <td>Unique Targeted<br/> </td> 
   <td>Number of unique profiles that qualified for the audience before exclusions, suppressions, or consent removals were applied.<br/> </td> 
  </tr> 
  <tr> 
   <td> Unsubscribes<br/> </td> 
   <td> Number of clicks on the unsubscription link.<br/> </td> 
  </tr> 
 </tbody> 
</table>

## Mobile metrics

<table> 
  <thead> 
    <tr> 
      <th> Mobile Metric </th> 
      <th> Definition </th> 
    </tr>
  </thead> 
  <tbody> 
    <tr> 
      <td>Delivered</td> 
      <td>Number of Mobile messages successfully sent, in relation to the total number of Mobile messages.</td> 
    </tr>
    <tr> 
      <td>Clicks</td> 
      <td>Number of times a link within a Mobile message was clicked.</td> 
    </tr>
    <tr> 
      <td>Bounces for outbound Mobile messages</td> 
      <td>Total number of errors accumulated during the sending process and automatic return processing in relation to the total number of sent Mobile messages.</td> 
    </tr>
    <tr> 
      <td>Outbound SMS errors</td> 
      <td>Total number of errors that occurred, preventing the Mobile message from being sent to recipients.</td> 
    </tr>
    <tr> 
      <td>Outbound SMS exclusions</td> 
      <td>Number of profiles that were excluded from receiving Mobile messages by Adobe Journey Optimizer. <a href="exclusion-list.md">Learn more about how exclusions are counted</a>.</td> 
    </tr>
    <tr> 
      <td>Unique Clicks</td> 
      <td>Number of unique recipients who clicked on a link in a Mobile message.</td> 
    </tr>
    <tr> 
      <td>Displays</td> 
      <td>In the Tracked Link URLs panel, number of times a tracked link was displayed to a profile, broken down by Link URL.</td> 
    </tr>
    <tr> 
      <td>Unique Displays</td> 
      <td>In the Tracked Link URLs panel, number of unique profiles to whom a tracked link was displayed, excluding multiple displays to the same profile, broken down by Link URL.</td> 
    </tr>
    <tr> 
      <td>People</td> 
      <td>Number of unique user profiles who received or interacted with a Mobile message.</td> 
    </tr>
  </tbody> 
</table>

<!--
## Experimentation metrics {#experimentation-metrics}
<table> 
 <thead> 
  <tr> 
   <th> Metric<br/> </th> 
   <th> Definition<br/> </th> 
</tr>
 </thead> 
 <tbody>
  <tr> 
   <td>App installs<br/> </td> 
   <td><br/> </td> 
</tr>
  <tr> 
   <td>App launches<br/> </td> 
   <td><br/> </td> 
</tr>
 <tr> 
   <td>Average lift<br/> </td> 
   <td> Percentage improvement in conversion rate of a given treatment over the baseline.<a href="../campaigns/experiment-calculations.md#understand-lift">Learn more</a>.<br/> </td> 
  </tr>
  <tr> 
   <td>Confidence<br/> </td> 
   <td>Evidence that a given treatment is the same as the baseline treatment. <a href="../campaigns/experiment-calculations.md#understand-confidence">Learn more</a>.<br/> </td> 
</tr>
  <tr> 
   <td>Confidence interval<br/> </td> 
   <td>Percentage difference in performance between the baseline and the best performing treatment. <a href="../campaigns/experiment-calculations.md#understand-intervals">Learn more</a>.<br/> </td> 
</tr> 
  <tr> 
   <td>Count per profile<br/> </td> 
   <td>Total value of the Experiment objective metric divided by the number of profiles.<br/> </td> 
</tr>
  <tr> 
   <td>Email Opens<br/> </td> 
   <td>Number of times the email was opened.<br/> </td> 
</tr>
  <tr> 
   <td>Email Unsubscribes<br/> </td> 
   <td>Number of clicks on the unsubscription link.<br/> </td> 
</tr>
  <tr> 
   <td>First app launches<br/> </td> 
   <td><br/> </td> 
</tr>
  <tr> 
   <td>Outbound Clicks<br/> </td> 
   <td><br/> </td> 
</tr>
  <tr> 
   <td>Profiles<br/> </td> 
   <td>Number of profiles targeted for this treatment.<br/> </td> 
</tr>
  <tr> 
   <td>Unique email opens<br/> </td> 
   <td>Number of profiles who opened the email.<br/> </td>
<tr>
  <tr> 
   <td>Unique email unsubscribes<br/> </td> 
   <td>Number of profiles who clicked on the unsubscription link.<br/> </td>
</tr>
  <tr> 
   <td>Unique installs<br/> </td> 
   <td><br/> </td> 
</tr>
  <tr> 
   <td>Unique launches<br/> </td> 
   <td><br/> </td> 
</tr> 
  <tr> 
   <td>Unique outbound clicks<br/> </td> 
   <td><br/> </td> 
</tr>
  <tr> 
   <td>Unique upgrades<br/> </td> 
   <td><br/> </td> 
</tr>
   <td>Upgrades<br/> </td> 
   <td><br/> </td> 
</tr> 
</tbody> 
</table>
-->

## In-app metrics {#inapp-metrics}

<table> 
 <thead> 
  <tr> 
   <th> Metric<br/> </th> 
   <th> Definition<br/> </th> 
  </tr>
 </thead> 
 <tbody>
  <tr> 
   <td>Clicks<br/> </td> 
   <td>Total number of profiles who interacted with the buttons included in the In-app message.<br/> </td> 
  </tr>
  <tr> 
   <td>Click rate<br/> </td> 
   <td>Percentage of users who interacted with the buttons included in the In-app message compared to users who saw the message.<br/> </td> 
  </tr>
  <tr> 
   <td>Dismiss rate<br/> </td> 
   <td>Percentage of In-app messages that profiles dismissed.<br/> </td> 
  </tr>
  <tr> 
   <td>Impressions<br/> </td> 
   <td>Total number of In-app messages delivered to all users.<br/> </td>
  </tr>
  <tr> 
   <td>Unique impressions<br/> </td> 
   <td>Number of unique users to whom the In-app message was delivered.<br/> </td>
  </tr>
  <tr> 
   <td>Displays<br/> </td>
   <td>Number of times the In-app message was opened.<br/> </td>
  </tr>
  <tr> 
   <td>Unique displays<br/> </td>
   <td>Number of times the In-app message was opened, excluding multiple interactions from the same profile.<br/> </td>
  </tr>
  <tr> 
   <td>Unique Clicks<br/> </td>
   <td>Number of profiles who clicked on content in your In-app messages.<br/> </td>
  </tr>
  <tr> 
   <td>Clicks<br/> </td>
   <td>Number of times content was clicked on in your In-app messages.<br/> </td>
  </tr>
  <tr> 
   <td>Click through rate (CTR)<br/> </td>
   <td>Percentage of users who interacted with the In-app messages.<br/> </td>
  </tr>
  <tr> 
   <td>Click through open rate (CTOR)<br/> </td>
   <td>Number of times the In-app message was opened.<br/> </td>
  </tr>
  <tr> 
   <td>Sends<br/> </td>
   <td>Total number of In-app messages sent.<br/> </td>
  </tr>
  <tr> 
   <td>Inbound triggered<br/> </td>
   <td>Number of times an In-app message was triggered by a user interaction or predefined event.<br/> </td>
  </tr>
  <tr> 
   <td>Inbound dismisses<br/> </td>
   <td>Number of times users dismissed the In-app message without interacting with it.<br/> </td>
  </tr>
 </tbody> 
</table>

## Push notification metrics

<table> 
 <thead> 
  <tr> 
   <th> Metric<br/> </th> 
   <th> Definition<br/> </th> 
</tr>
 </thead> 
 <tbody>
 <tr> 
   <td>Actions<br/> </td> 
   <td> Total number of actions on the push notification delivered, e.g. button click or dismissal.<br/> </td> 
</tr>
  <tr> 
   <td>Bounces<br/> </td> 
   <td> Total of errors cumulated during delivery and automatic return processing in relation to the total number of sent messages.<br/> </td> 
</tr> 
  <tr> 
   <td> Bounce Rate<br/> </td> 
   <td> Percentage of push notifications that bounced compared to push notifications sent.<br/> </td>
</tr>
  <tr> 
   <td> Delivered<br/> </td> 
   <td> Number of messages successfully sent, in relation to the total number of sent messages.<br/> </td> 
</tr> 
  <tr> 
   <td> Delivery rate<br/> </td> 
   <td> Percentage of push notifications successfully sent.<br/> </td> 
</tr>
  <tr> 
   <td>Engagements<br/> </td> 
   <td> Total number of opens and actions for this push notification, i.e. if the profile opened the push or if a button was clicked on.<br/> </td> 
</tr> 
  <tr> 
   <td> Engagement Rate<br/> </td> 
   <td> Percentage of opens and actions for this push notification, i.e. if the profile opened the push or if a button was clicked on.<br/> </td> 
</tr>
  <tr> 
   <td> Errors<br/> </td> 
   <td> Total number of errors that occurred during a delivery preventing it from being sent to profiles.<br/> </td> 
</tr>
  <tr> 
   <td> Error Rate<br/> </td> 
   <td> Percentage of errors that occurred during a delivery preventing it from being sent compared to push notifications sent.<br/> </td> 
</tr>
  <tr> 
   <td> Error Reason<br/> </td> 
   <td> Name of the specific original cause of the error. <a href="exclusion-list.md">Learn more about error reasons</a>.<br/> </td> 
</tr>
  <tr> 
   <td> Excluded<br/> </td> 
   <td> Number of profiles which have been excluded by Adobe Journey Optimizer.<br/> </td> 
</tr>
  <tr> 
   <td> Opens<br/> </td> 
   <td> Number of push notifications delivered to the device and clicked on by users, thus opening the app. Unlike a Push Click, a Push Open is not triggered if the notification was dismissed. Opens can be 0 or lower than the actual number if the app does not send the app-open event.<br/> </td> 
</tr> 
  <tr> 
   <td> Open rate<br/> </td> 
   <td> Percentage of opened push notifications.<br/> </td> 
</tr>
  <tr> 
   <td> Push custom actions<br/> </td> 
   <td>Number of custom actions taken by profiles in response to the push notifications.<br/> </td> 
</tr>
  <tr> 
   <td> Sent<br/> </td> 
   <td> Total number of sends for the delivery.<br/> </td> 
</tr> 
  <tr> 
   <td> Targeted<br/> </td> 
   <td> Total number of push messages processed during the delivery analysis.<br/> </td> 
</tr>  
 </tbody> 
</table>

## Landing page metrics {#landing-page-metrics}

<table> 
 <thead> 
  <tr> 
   <th> Metric<br/> </th> 
   <th> Definition<br/> </th> 
  </tr>
 </thead> 
 <tbody>
 <tr> 
   <td>Bounce rate<br/> </td> 
   <td>Percentage of persons who viewed the landing page but did not interact or subscribe, relative to the total number of visits.<br/> </td> 
</tr>
 <tr> 
   <td>Clicks<br/> </td> 
   <td>Number of times a content was clicked on in the landing page.<br/> </td> 
</tr>

 <tr> 
   <td>Landing page conversion<br/> </td> 
   <td>Number of persons who interacted with the landing page, e.g., subscribed to a form.<br/> </td> 
</tr>
<tr> 
   <td>Landing page conversion rate<br/> </td> 
   <td>Percentage of persons who interacted with the landing page, e.g., subscribed to a form, relative to the total number of visits.<br/> </td> 
</tr>
 <tr> 
   <td>Landing page views<br/> </td> 
   <td>Total number of visits to your landing page from journeys and external sources, including multiple visits from the same profile.<br/> </td> 
</tr>
<tr> 
   <td>Unique landing page conversions<br/> </td> 
   <td>Number of unique persons who interacted with the landing page, excluding multiple interactions from the same profile.<br/> </td> 
</tr>
 <tr> 
   <td>Unique landing page views<br/> </td> 
   <td>Number of unique persons who visited your landing page, excluding multiple visits from the same profile.<br/> </td> 
</tr>
 </tbody> 
</table>

## Direct mail {#direct-mail}

<table> 
 <thead> 
  <tr> 
   <th> Metric<br/> </th> 
   <th> Definition<br/> </th> 
  </tr>
 </thead> 
 <tbody>
<tr> 
   <td>Delivered<br/> </td> 
   <td>Number of direct mail messages that were successfully delivered to recipients.<br/> </td> 
</tr>
<tr> 
   <td>Outbound Errors<br/> </td> 
   <td>Number of direct mail messages that encountered errors during processing or sending, preventing successful delivery.<br/> </td> 
</tr>
<tr> 
   <td>Outbound Exclusions<br/> </td> 
   <td>Number of profiles excluded from receiving direct mail due to predefined criteria or filtering by Adobe Journey Optimizer. <a href="exclusion-list.md">Learn more about how exclusions are counted</a>.<br/> </td> 
</tr>
<tr> 
   <td>Profiles<br/> </td> 
   <td>Number of user profiles identified as the target audience for the direct mail campaign.<br/> </td> 
</tr>
<tr> 
   <td>Sent<br/> </td> 
   <td>Total number of direct mail messages successfully sent as part of the campaign.<br/> </td> 
</tr>
<tr> 
   <td>Targeted<br/> </td> 
   <td>Total number of direct mail messages prepared and processed for sending.<br/> </td> 
</tr>
 </tbody> 
</table>


## Content card metrics {#content-based}

<table> 
 <thead> 
  <tr> 
   <th> Metric<br/> </th> 
   <th> Definition<br/> </th> 
  </tr>
 </thead> 
 <tbody>
<tr> 
   <td>Click through rate (CTR)<br/> </td> 
   <td>Percentage of users who interacted with the Content card.<br/> </td> 
</tr>
<tr> 
   <td>Clicks<br/> </td> 
   <td>Number of times a content was clicked on in your Content card.<br/> </td> 
</tr>
<tr> 
   <td>Displays<br/> </td> 
   <td>Number of times the message was opened.<br/> </td> 
</tr>
<tr> 
   <td>People<br/> </td> 
   <td>Number of user profiles who qualify as target profiles for your Content cards.<br/> </td> 
</tr>
<tr> 
   <td>Unique Clicks<br/> </td> 
   <td>Number of profiles who clicked on a content in your Content card.<br/> </td> 
</tr>
<tr> 
   <td>Unique displays<br/> </td> 
   <td>Number of times the message was opened, multiple interactions of one profile are not taken into account.<br/> </td> 
</tr>
 </tbody> 
</table>

## Web pages metrics {#web}

<table> 
 <thead> 
  <tr> 
   <th> Metric<br/> </th> 
   <th> Definition<br/> </th> 
  </tr>
 </thead> 
 <tbody>
<tr> 
   <td>Clicks<br/> </td> 
   <td>Number of times a content was clicked on in your Web pages.<br/> </td> 
</tr>
<tr> 
   <td>Click through rate (CTR)<br/> </td> 
   <td>Percentage of users who interacted with the Web pages.<br/> </td> 
</tr>
<tr> 
   <td>Displays<br/> </td> 
   <td>Number of times the Web page was opened.<br/> </td> 
</tr>
<tr> 
   <td>People<br/> </td> 
   <td>Number of profiles who qualify as target profiles for your Web pages.<br/> </td> 
</tr>
<tr> 
   <td>Unique Clicks<br/> </td> 
   <td>Number of profiles who clicked on a content in your Web pages.<br/> </td> 
</tr>
<tr> 
   <td>Unique displays<br/> </td> 
   <td>Number of times the Web page was opened, multiple interactions of one profile are not taken into account.<br/> </td> 
</tr>
 </tbody> 
</table>

## Code-based experiences metrics {#code-based}

<table> 
 <thead> 
  <tr> 
   <th> Metric<br/> </th> 
   <th> Definition<br/> </th> 
  </tr>
 </thead> 
 <tbody>
<tr> 
   <td>Clicks<br/> </td> 
   <td>Total number of times users clicked on personalized experiences that were displayed to them.<br/> </td> 
</tr>
<tr> 
   <td>Click-through rate (CTR)<br/> </td> 
   <td>Percentage of users who click on a link, ad, or recommendation compared to the number of times it was displayed.<br/> </td> 
</tr>
<tr> 
   <td>Conversion rate<br/> </td> 
   <td>Percentage of displays that resulted in user actions (e.g., clicks), indicating the model's success in engaging users.<br/> </td> 
</tr>
<tr> 
   <td>Decision Items Performance<br/> </td> 
   <td>Evaluates how well each item performs in engaging users and driving desired actions, such as purchases, clicks, or other responses.<br/> </td> 
</tr>
<tr> 
   <td>Decisioning KPIs<br/> </td> 
   <td>Key insights into visitors' engagement with experiences, including total items, total clicks, total displays, and fallback rate.<br/> </td> 
</tr>
<tr> 
   <td>Displays<br/> </td> 
   <td>Total number of times personalized experiences were shown or presented to users across various touchpoints.<br/> </td> 
</tr>
<tr> 
   <td>Engagement Funnel<br/> </td> 
   <td>Monitors the performance of personalized experiences by assessing how effectively each stage of the funnel drives user interactions.<br/> </td> 
</tr>
<tr> 
   <td>Engagement Funnel by Selection Strategy<br/> </td> 
   <td>Monitors and analyzes how effectively different selection strategies are engaging users with personalized experiences.<br/> </td> 
</tr>
<tr> 
   <td>People<br/> </td> 
   <td>Number of user profiles who qualify as target profiles for your code-based experiences.<br/> </td> 
</tr>
<tr> 
   <td>Ranking Strategy<br/> </td> 
   <td>Insights into the performance of AI-driven ranking models comparing two traffic types: Model Driven and Holdout.<br/> </td> 
</tr>
<tr> 
   <td>Top decision items by CTR<br/> </td> 
   <td>Highlights the performance of individual items based on their Click-through Rate (CTR), helping assess which items are most effective at engaging users.<br/> </td> 
</tr>
<tr> 
   <td>Unique Clicks<br/> </td> 
   <td>Number of profiles who clicked on a content in your code-based experiences.<br/> </td> 
</tr>
<tr> 
   <td>Unique displays<br/> </td> 
   <td>Number of times the experience was opened, multiple interactions of one profile are not taken into account.<br/> </td> 
</tr>
 </tbody> 
</table>

{{$include /help/_includes/do-not-localize/reports/ai-augmented-global-report-components-cja.md}}
