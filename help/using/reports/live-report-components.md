---
solution: Journey Optimizer
product: journey optimizer
title: List of components
description: Learn how to use data from the live report
feature: Reporting
topic: Content Management
role: User
level: Intermediate
exl-id: 12168cdf-f517-49b5-958b-ba689ade6982
TQID: 'https://experienceleague.adobe.com/kqoRWvDnqVFj78QExUMdYo4ZLsBvtts9370gHQXvt7M'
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
---
# List of components {#list-of-components-live}

>[!BEGINSHADEBOX]

**On this page:** Reference the definitions of the journey, email, mobile, landing page, and push notification metrics used across Adobe Journey Optimizer reports.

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
   <td>Actions successfully executed<br/> </td> 
   <td> Total number of Actions successfully executed for a journey.<br/> </td> 
</tr> 
  <tr> 
   <td> Entered profiles<br/> </td> 
   <td> Total number of individuals who reached the entry event of the journey.<br/> </td> 
</tr>
  <tr> 
   <td> Error in action<br/> </td> 
   <td>Total number of errors that occurred for Actions.<br/> </td> 
</tr> 
  <tr> 
   <td> Exited profiles<br/> </td> 
   <td> Total number of individuals who exited the journey.<br/> </td> 
</tr> 
  <tr> 
   <td> Failed individual journey<br/> </td> 
   <td> Total number of individual journeys that were not successfully executed.<br/> </td> 
</tr> 
 </tbody> 
</table>

## Email and mobile dimensions and metrics {#email-and-sms-metrics}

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
   <td> Total of errors cumulated during delivery and automatic return processing.<br/> </td> 
</tr> 
  <tr> 
   <td> Bounce Rate<br/> </td> 
   <td> Percentage of emails that bounced compared to emails sent.<br/> </td> 
</tr>
  <tr> 
   <td> Clicks<br/> </td> 
   <td> Number of times a content was clicked in an email.<br/> </td> 
</tr> 
  <tr> 
   <td> Delivered <br/> </td> 
   <td> Number of messages successfully sent.<br/></td> 
</tr> 
  <tr> 
   <td> Delivery Rate<br/> </td> 
   <td> Percentage of messages successfully sent.<br/> </td> 
</tr>
  <tr> 
   <td> Errors<br/> </td> 
   <td> Total number of errors that occurred during a delivery preventing it from being sent to profiles.<br/> </td> 
</tr> 
  <tr> 
   <td> Error Rate<br/> </td> 
   <td> Percentage of errors that occurred during a delivery preventing it from being sent compared to emails sent.<br/> </td> 
</tr>
  <tr> 
   <td> Excluded<br/> </td> 
   <td> Number of profiles which have been excluded by Adobe Journey Optimizer.<br/> </td> 
</tr>
  <tr> 
   <td> Hard bounce<br/> </td> 
   <td> The total number of permanent errors, such as a wrong email address. This involves an error message that explicitly states that the address is invalid, such as Unknown user.<br/> </td>
</tr>
  <tr> 
   <td> Ignored<br/> </td> 
   <td> The total number of temporary, such as Out of office, or a technical error, for example if the sender type is postmaster.<br/> </td> 
</tr>
   <tr> 
   <td>Offer click rate<br/> </td> 
   <td>Percentage of users who interacted with the offer.<br/> </td> 
</tr>
   <tr> 
   <td>Offer impression rate<br/> </td> 
   <td>Percentage of opened offers compared to the number of sent offers.<br/> </td> 
</tr>
   <tr> 
   <td>Offer name<br/> </td> 
   <td> Name of the offer added in the delivery. For more information on placement, refer to this <a href="../offers/offer-library/creating-personalized-offers.md">page</a>.<br/> </td> 
</tr>
   <tr> 
   <td>Offer sent<br/> </td> 
   <td>Total number of sends for the offer.<br/> </td> 
</tr> 
  <tr>
   <td>Opens<br/> </td> 
   <td> Number of times the message was opened.<br/> </td> 
</tr> 
  <tr> 
   <td> Open Rate<br/> </td> 
   <td> Total number of opened emails compared to the number of delivered emails.<br/> </td> 
</tr>
  <tr> 
   <td>Placement name<br/> </td> 
   <td> Name of your placement used to display your offer. For more information on placement, refer to this <a href="../offers/offer-library/creating-placements.md">page</a>. </td> 
</tr> 
  <tr> 
   <td> Retries<br/> </td> 
   <td> Number of emails in the queue for retries.<br/> </td> 
</tr> 
  <tr> 
   <td> Sent<br/> </td> 
   <td> Total number of sends for the delivery.<br/> </td> 
</tr>
  <tr> 
   <td> Soft bounce<br/> </td> 
   <td> Total number of temporary errors, such as a full inbox.<br/> </td> 
</tr>
  <tr> 
   <td> Spam complaints<br/> </td> 
   <td> Number of times a message was declared as spam or junk.<br/> </td> 
</tr>
  <tr> 
   <td> Targeted<br/> </td> 
   <td> Total number of messages processed during the delivery analysis.<br/> </td> 
</tr> 
  <tr> 
   <td> Unique Clicks<br/> </td> 
   <td> Number of recipients who clicked on a content in an email.<br/> </td> 
</tr> 
  <tr> 
   <td>Unique Click Rate<br/> </td> 
   <td> Percentage of users who interacted with the delivery.<br/> </td> 
</tr>
  <tr> 
   <td> Unique Opens<br/> </td> 
   <td>Number of recipients who opened the delivery.<br/> </td> 
</tr> 
  <tr> 
   <td> Unsubscriptions<br/> </td> 
   <td> Number of clicks on the unsubscription link.<br/> </td> 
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
  <td>Bounces<br/> </td> 
   <td>Number of persons who did not interact with the landing page and did not complete the action of subscribing.<br/> </td> 
</tr>
 <tr>
  <tr> 
   <td>Clicks<br/> </td> 
   <td>Number of times a content was clicked on in the landing page.<br/> </td> 
</tr>
<tr>
<td>Conversion<br/> </td> 
   <td>Number of persons who interacted with the landing page, e.g. subscribed to a form.<br/> </td> 
</tr>
 <tr> 
   <td>Journey(s)<br/> </td> 
   <td>Number of visits to your landing page coming from a journey.<br/> </td> 
</tr>
 <tr> 
   <td>Other sources<br/> </td> 
   <td>Number of visits to your landing page coming from an external source instead of a journey.<br/> </td> 
</tr>
 <tr> 
   <td>Total visits<br/> </td> 
   <td> Total number of visits to your landing page coming from journeys and external sources, including multiple visits of one recipient.<br/> </td> 
</tr>
 <tr> 
   <td>Unique visitors<br/> </td> 
   <td>Number of persons who visited your landing page, multiple visits of one recipient are not taken into account.<br/> </td> 
</tr>
 <tr> 
   <td>Visits<br/> </td> 
   <td>Number of visits to your landing page, including multiple visits of one recipient.<br/> </td> 
</tr>
 </tbody> 
</table>

## Push notification metrics {#push-notification-metrics}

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
   <td> Total of errors cumulated during delivery and automatic return processing.<br/> </td> 
</tr> 
  <tr> 
   <td> Delivered<br/> </td> 
   <td> Number of messages successfully sent.<br/> </td> 
</tr> 
  <tr> 
   <td>Engagements<br/> </td> 
   <td> Total number of opens and actions for this push notification, i.e. if the profile opened the push or if a button was clicked on.<br/> </td> 
</tr> 
  <tr> 
   <td> Errors<br/> </td> 
   <td> Total number of errors that occurred during a delivery preventing it from being sent to profiles.<br/> </td> 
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
   <td> Sent<br/> </td> 
   <td> Total number of sends for the delivery.<br/> </td> 
</tr> 
  <tr> 
   <td> Targeted<br/> </td> 
   <td> Total number of push messages processed during the delivery analysis.<br/> </td> 
</tr>  
 </tbody> 
</table>

<!--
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
   <td>Total number of recipients who interacted with the buttons included in the In-app message.<br/> </td> 
</tr>
  <tr> 
   <td>Impressions<br/> </td> 
   <td> Total number of In-app messages delivered to all users.<br/> </td>
</tr>
  <tr> 
   <td>Unique impressions<br/> </td> 
   <td>Number of unique users to whom the In-app message was delivered.<br/> </td>
</tr>
 </tbody> 
</table>
-->

{{$include /help/_includes/do-not-localize/reports/ai-augmented-live-report-components.md}}
