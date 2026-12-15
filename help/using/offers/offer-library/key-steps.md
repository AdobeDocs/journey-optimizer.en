---
solution: Journey Optimizer, Experience Platform
product: Journey Optimizer
title: Key steps to create an offer
description: Discover the key steps that are required to create an offer
badge: label="Legacy" type="Informative"
feature: Decision Management
topic: Integrations
role: User
level: Intermediate
exl-id: e375fd3a-b10d-45f4-a95b-ceb48116e841
version: Journey Orchestration
TQID: 'https://experienceleague.adobe.com/26dKfdb1fhdF0bGpilYam-2bzuJZPjFYGeKy3ni0dzE'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
  - id: edbd1a0e-46c8-49da-8c10-dba9ec80bba9
    internal-label: Experience Platform
feature_v2:
  - id: ad78185d-8f79-40ad-9bad-cbde74af74ee
    internal-label: Guardrails and limitations
  - id: a4cb03e1-327e-499d-9de8-e0c0db8a63a2
    internal-label: Decision capabilities
  - id: a984631b-2bae-4860-9b15-69c41a799dcb
    internal-label: APIs and SDKs
subfeature_v2:
  - id: a7a194a0-75e2-4913-8a83-14714fbf68e6
    internal-label: Decisioning API
  - id: eb547372-2a95-4d13-b0fd-f720c9895880
    internal-label: Edge Decisioning
  - id: b4e198c6-7f7a-437c-9abd-3255b73e0994
    internal-label: Decision management limitations
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
---
# Key steps to create & manage offers {#key-steps-to-manage-offers}

>[!IMPORTANT]
>
>This page covers the key steps to create and manage offers in the legacy **Decision Management** capability. If you are using the new **Decisioning** capability, refer to [Get started with Decisioning](../../experience-decisioning/gs-experience-decisioning.md).
>
>Not sure which capability you are using? [Compare Decision management and Decisioning](../../experience-decisioning/gs-decision.md).

The main steps to create, configure and manage offers, as well as use them in a decision, are presented below.

![Diagram of the three key steps: 1 Define components (placements, rules, collection qualifiers, rankings), 2 Create and manage offers (representations, rule, priority, collection, fallback offer), 3 Configure decision (select placements, add collection, add ranking, select fallback).](../assets/offer-create-manage-process.png)

For a full end-to-end example showing how to configure offers, use them in a decision and leverage this decision in an email, check out [this page](../offers-e2e.md).

## Create components {#create-components}

Before starting to create offers, you must define several components that you will use in your offers.

1. [Create placements](creating-placements.md), which are containers that will be used to showcase your offers. You can, for example, create a placement that will be dedicated to offers in the image format only, and situated at the top of your messages.

1. [Create decision rules](creating-decision-rules.md) that will specify the conditions under which the offers will be presented.

1. [Create collection qualifiers](creating-tags.md) (previously known as "tags") that you will associate to the offers, allowing you to easily organize and search them in the library.

1. If you want to define rules that will determine which offer should be presented first for a given placement (rather than taking into account the offers' priority scores), you can [create a ranking formula](../ranking/create-ranking-formulas.md).

<!--
<table style="table-layout:fixed">
<tr style="border: 0;">
<td>
<img src="../../assets/do-not-localize/icon-placement.svg" width="60px">
<div>
<a href="../offer-library/creating-placements.md">Create placements</a>
</div>
<p>
</td>
<td>
<img src="../../assets/do-not-localize/icon-rules.svg" width="60px">
<div>
<a href="../offer-library/creating-decision-rules.md">Create decision rules</a>
</div>
<p>
<td>
<img src="../../assets/do-not-localize/icon-tags.svg" width="60px">
<div>
<a href="../offer-library/creating-tags.md">Create collection qualifiers</a>
</div>
<p>
</td>
<td>
<img src="../../assets/do-not-localize/icon-ranking.svg" width="60px">
<div>
<a href="../ranking/create-ranking-formulas.md">Create ranking formulas</a>
</div>
<p>
</td>
</tr>
</table>
-->

## Create and manage offers {#create-and-manage-offers}

1. [Create offers](creating-personalized-offers.md), and configure their content and properties. When you personalize offer content (representations), only certain functions are supported—see [Supported functions in the personalization editor](personalization-editor-supported-functions.md).

1. [Create fallback offers](creating-fallback-offers.md), which are the last resort offers to display if customers are not eligible for any of the selected offers.

1. [Create a collection](creating-collections.md) to include the personalized offers you created and use them in a decision.

<!--
<table style="table-layout:fixed">
<tr style="border: 0;">
<td>
<img src="../../assets/do-not-localize/icon-offer.svg" width="60px">
<div>
<a href="../offer-library/creating-personalized-offers.md">Create offers</a>
</div>
<p>
</td>
<td>
<img src="../../assets/do-not-localize/icon-fallback.svg" width="60px">
<div>
<a href="../offer-library/creating-fallback-offers.md">Create fallback offers</a>
</div>
<p>
</td>
<td>
<img src="../../assets/do-not-localize/icon-collection.svg" width="60px">
<div>
<a href="../offer-library/creating-collections.md">Create collections</a>
</div>
<p>
</td>
</tr>
</table>
-->

## Create and configure decisions {#create-and-configure-decisions}

1. [Create a decision](../offer-activities/create-offer-activities.md) that will combine placements with the personalized offers and the fallback offers. This combination will be used by the decisioning engine to find the best offer for a specific profile. 

1. [Configure the decision](../offer-activities/create-offer-activities.md#add-decision-scopes). To do so, select the placements, and for each placement, select a collection and a fallback.

1. If needed, you can [assign a ranking formula](../offer-activities/configure-offer-selection.md#assign-ranking-formula) or [AI ranking](../offer-activities/configure-offer-selection.md#use-ranking-strategy) to a placement when configuring the decision.

<!--
<table style="table-layout:fixed">
<tr style="border: 0;">
<td>
<img src="../../assets/do-not-localize/icon-decision.svg" width="60px">
<div>
<a href="../offer-activities/create-offer-activities.md">Create decisions</a>
</div>
<p>
</td>
<td>
<img src="../../assets/do-not-localize/icon-configure-decision.svg" width="60px">
<div>
<a href="../offer-activities/create-offer-activities.md#add-offers">Configure decisions</a>
</div>
<p>
</td>
<td>
<img src="../../assets/do-not-localize/icon-assign-ranking.svg" width="60px">
<div>
<a href="../offer-activities/configure-offer-selection.md#assign-ranking-formula">Assign ranking</a>
</div>
<p>
</td>
</tr>
</table>
-->

{{$include /help/_includes/do-not-localize/offers/ai-augmented-offer-library-key-steps.md}}
