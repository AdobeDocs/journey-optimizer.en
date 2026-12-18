---
solution: Journey Optimizer
product: journey optimizer
title: Integrate with Marketo Engage
description: Learn how to use the Marketo Engage action
feature: Journeys, Actions, Custom Actions
topic: Administration
role: Developer, Admin
level: Intermediate
keywords: marketo, marketo engage integration
exl-id: 70d1ef5a-743b-4362-bb65-93a8c996209f
TQID: 'https://experienceleague.adobe.com/-aRINahKmp9bI1tyW-XA-LzZOFeoEPXpWoH8JydG6Rk'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: bb359667-ec7d-4d4b-8663-5850fc219d32
    internal-label: Administration
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
  - id: d998adac-2f81-400b-a669-d07bb196e4eb
    internal-label: Journeys
  - id: 2cb9b022-32b0-573b-a511-d091a4f355fb
    internal-label: Actions
  - id: b3538224-471e-4c63-a444-9b19d89ae29c
    internal-label: Activities
subfeature_v2:
  - id: c2beecbb-b93e-4ae3-baa9-72adcdc06781
    internal-label: Action configuration
  - id: cfba2953-2ce9-4b00-a00c-71cd338ae63f
    internal-label: Custom actions
role_v2:
  - id: c66ffd68-0f65-42bb-aa23-b4020f12e0bd
    internal-label: Admin
  - id: ff6a42d2-313e-452e-93a6-792e4fad9ff8
    internal-label: Developer
level_v2:
  - id: b5a62a22-46f7-4f0d-b151-3fc640bef588
    internal-label: Intermediate
topic_v2:
  - id: df401a2a-327d-468c-a5e4-b7b7ccd071a0
    internal-label: Data integration
  - id: e1e0219c-f879-479f-8427-888ed2a6e9c2
    internal-label: Insights
  - id: eddd9b14-83bd-4ff4-9072-54a4a484abb7
    internal-label: Administration
---
# Integrate with Marketo Engage {#integrating-with-marketo-engage}

>[!BEGINSHADEBOX]

**On this page:** Configure and use the Marketo Engage custom action so you can sync person and custom object data from your journeys into Marketo Engage.

>[!ENDSHADEBOX]

Embark on a journey of seamless data integration with Marketo Engage. A specific custom action is available in your journeys to integrate Adobe Journey Optimizer and Marketo Engage. This custom action supports the ingestion of two key data types:

* **Persons** (Profiles): Marketo transforms profiles into actionable insights.
* **Custom Objects**: Tailor your data with custom objects, such as products, for a personalized marketing approach.

## Prerequisites {#prerequisites}

The following prerequisites apply to this integration:

* The customer instance of Marketo Engage must be IMS-enabled
* Marketo Engage instance and Adobe Experience Platform/Journey Optimizer instance must be in the same organization
* The customer must be provisioned with **MktoSync: Ingestion Service access**

## Configure the action {#configure-marketo-action}


In Journey Optimizer, you must configure a custom action for Marketo Engage. Follow these steps:

1. Select **[!UICONTROL Configurations]** in the ADMINISTRATION menu section. 
1. In the **[!UICONTROL Actions]** section, click **[!UICONTROL Create Action]**. The action configuration pane opens on the right side of the screen.
1. Enter Name, Description, and select **Adobe Marketo Engage** as **Action type**
  ![Action configuration pane with Adobe Marketo Engage selected as Action type](assets/engage-customaction-creation.png){width="40%"}
1. Click the **Edit payload** icon for your **Request** and **Response** payloads.
1. For both, compose your payload and paste it in the dedicated popup.
  ![Field configuration popup with the fields of the pasted payload](assets/engage-customaction-payload.png){width="70%"}
1. Inspect and configure payload values

    Note: To pass values dynamically, for each field change **Constant** to **Variable**.
  
    ![Dropdown to change a payload field from Constant to Variable](assets/engage-customaction-payload-fields.png){width="70%"}

1. Click **Save** in the Field configuration screen, then **Save** your custom action.

  You can now use your custom action on your journey canvas.

## Payload syntax {#payload-syntax}

### Person

![Table of JSON attributes for the Marketo Engage Person payload](assets/payload-person.png)

### CustomObject

![Table of JSON attributes for the Marketo Engage CustomObject payload](assets/payload-customobject.png)


**Payload Example for Person**

```json
{
   "munchkinID": "388-KKG-245",  
   "person": {
    "priority": "normal",
    "partitionName": "XYZ",
    "dedupeFields": {
      "field1": "email",
      "field2": "firstName"
    },
    "objects": [
      {
        "email": "Email address",
        "firstName": "First name",
        "lastName": "Last name"
      }
    ]
  }
}
```

**Payload Example for Custom Object**

```json
{
  "munchkinID": "388-KKG-245", 
  "customObject": {
    "priority": "normal",
    "objectName": "products",
    "objects": [
      {
        "email": "Email Address",
        "productName": "Product Name",
        "productQty": "Product Quantity",
        "priceTotal": "Price Total"
      }
    ]
  }
}
```


## Use the action {#engage-using}

For each action configured, a Marketo Engage action activity is available in the journey designer palette.

To use it, follow these steps:

1. Drag the custom action onto the journey canvas.

1. Enter the label and the description of this action.

1. In the **Request parameters** section, click the **Edit** icon for each of the parameters and select the dynamic values that you have configured in the payload.

  ![Request parameters of the Marketo Engage custom action on the journey canvas](assets/engage-use-canvas.png){width="70%"}

{{$include /help/_includes/do-not-localize/action/ai-augmented-marketo-engage.md}}
