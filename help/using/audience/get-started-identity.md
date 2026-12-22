---
solution: Journey Optimizer
product: journey optimizer
title: Get Started with Identities in Journey Optimizer
description: Learn how to manage identities in Adobe Journey Optimizer
feature: Profiles, Identities
role: User
level: Beginner
exl-id: 90e892e9-33c2-4da5-be1d-496b42572897
TQID: 'https://experienceleague.adobe.com/gPZkvVDsQKRuXgVRwyj-kMHQYpLBX2MKfECxBZvPRKU'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: baecb07f-ce89-4ebb-9cd9-0f7c053f944f
    internal-label: Journey management
  - id: d2971708-e780-44bb-9e2a-72f139796afd
    internal-label: Customer
  - id: bb359667-ec7d-4d4b-8663-5850fc219d32
    internal-label: Administration
subfeature_v2:
  - id: e30b0a1a-b594-47b8-af94-1e3a2be6df11
    internal-label: Get started
  - id: b32bb433-f8c6-4931-8e52-e657230a3bf2
    internal-label: Audiences
  - id: ef9a83ca-eefa-47cf-aa34-f1a34715583a
    internal-label: Profiles
  - id: df3d61c4-6c2e-49f9-bebe-a3be73fc020b
    internal-label: Identities
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
---
# Get Started with identities {#identities-gs}

>[!BEGINSHADEBOX]

**On this page:** Learn how to browse customer identifiers and explore identity graphs in Adobe Journey Optimizer, including how identity namespaces and values combine to identify each customer.

>[!ENDSHADEBOX]

An identity is data that is unique to an entity, typically a real-world object, such as an individual person, a hardware device, or a web browser. A fully qualified identity consists of two elements:

* The **identity namespace** serves as an indicator of the context to which an identity relates.
* The **identity value** is a string that represents an entity.

For example, consider the phone number 555-555-1234. In this case, the string "555-555-1234" is an **identity value**, which could be categorized into a "Phone" **identity namespace**.

The **Identities** menu in [!DNL Adobe Journey Optimizer] allows users to efficiently browse through the various identifiers that make up the customers in their database.

![Identities Overview tab with the Getting started with identities section](assets/identities-home.png)

It provides an **Identity Graph**, which is a map of relationships between different identities for a particular customer. This graph offers a visual representation of how a customer interacts with a brand across different channels. All customer identity graphs are collectively managed and updated by Adobe Experience Platform Identity Service in response to customer activity.

Detailed information on working with identities is available in the [Identity Service documentation](https://experienceleague.adobe.com/docs/experience-platform/identity/home.html){target="_blank"}.

>[!MORELIKETHIS]
>
>* [Get started with data management in Journey Optimizer](../data/gs-data.md)
>* [Get started with profiles](get-started-profiles.md)
>* [Identity Service documentation](https://experienceleague.adobe.com/docs/experience-platform/identity/home.html){target="_blank"}

{{$include /help/_includes/do-not-localize/audience/ai-augmented-get-started-identity.md}}
