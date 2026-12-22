---
solution: Journey Optimizer
product: journey optimizer
title: journeyStep events data fetch fields
description: journeyStep events data fetch fields
feature: Journeys, Reporting
topic: Content Management
role: Developer, Admin
level: Experienced
exl-id: 948fe843-47cf-4b20-976a-48069eb9cf5c
TQID: 'https://experienceleague.adobe.com/obaiLWD6yq0dZ5ZhE69q-iLHzI99ll7XJnMNlOpJp1A'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: b49ca41f-eb7a-4f4b-abeb-a97c06fd0c04
    internal-label: Track and monitor
  - id: d998adac-2f81-400b-a669-d07bb196e4eb
    internal-label: Journeys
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
  - id: c66ffd68-0f65-42bb-aa23-b4020f12e0bd
    internal-label: Admin
  - id: ff6a42d2-313e-452e-93a6-792e4fad9ff8
    internal-label: Developer
level_v2:
  - id: d378ca77-2da1-4f39-ad92-1917fe974a38
    internal-label: Experienced
topic_v2:
  - id: aa2f3246-cb95-4b30-8899-fdf7d73550cc
    internal-label: Reporting
---
# journeyStep events data fetch fields {#sharing-fetch-fields}

>[!BEGINSHADEBOX]

**On this page:** Reference the data fetch fields added to journey step events when data is enriched from Adobe Experience Platform or a custom source during step processing.

>[!ENDSHADEBOX]

This field group will be shared by the journeyStepEvent and journeyStepProfileEvent.

During a step processing, we can have N data fetches on field groups.

## fetchTotalTime {#fetchtotaltime-field}

Total amount of time spent in data fetch in millis during the step processing.

Type: long

## fetchTypeInError {#fetchtypeinerror-field}

Defines if the fetch in error is on Adobe Experience Platform or on a custom data source.

Type: string

Values:

* aep
* custom
  
## fetchError {#fetcherror-field}

Type of error that happens when the data fetch is processed.

Type: string

Values: 

* http
* capping
* timedout
* error
  
## fetchErrorCode {#fetcherrorcode-field}
  
Code for fetch error. Present if the error has a code, such as an HTTP one. For instance, if the actionExecError is http, the code 404 represents the HTTP 404 error.

Type: string

## fetchOriginError {#fetchoriginerror-field}
  
A timeout can occur in two cases:

* at the first attempt the action is executed. In this case, the execution is not finished, so there is no underlying error
* on a retry: in this case, the actionExecOrigError/actionExecOrigErrorCode describes the error encountered on the attempt before the retry.

For instance, data is being fetched from Unified Profile Service and an HTTP 500 error is returned at the first attempt. The fetch is retried, but the duration of the 2 attempts exceeds the timeout. Then the action execution is tagged as timedout. The action part will look like:

```
    ...
    "fetchTypeInError": "aep",
    "fieldgroupIdInError": "MyProfileFieldgroup",
    "fetchError": "timedout",
    "fetchOrigError": "http",
    "fetchOrigErrorCode": "500"
```

Type: string

## fetchOriginErrorCode {#fetchoriginerrorcode-field}

The error code provided by the system [!DNL Journey Optimizer] is querying. For example, it can be a 404, 500, etc.

Type: string
  
## fetchCount {#fetchcount-field}

How many times the data is fetched, regardless of the type of source.

Type: long

## fetchPlatformTotalTime {#fetchplatformtotaltime-field}

The total amount of time taken to fetch the data from Adobe Experience Platform in millis. Remark: this amount of time is computed from the time the engine sends the enrichment event to the enrichment service and receives the response.

Type: long

## fetchPlatformCount {#fetchplatformcount-field}

How many times the data is fetched from Adobe Experience Platform.

Type: long

## fetchCustomTotalTime {#fetchcustomtotaltime-field}

Amount of time to fetch the custom data in millis. Remark: this amount of time is computed from the time the engine sends the enrichment event to the enrichment service and receives the response.

Type: long

## fetchCustomCount {#fetchcustomcount-field}

How many times the custom data is fetched from external systems.

Type: long

{{$include /help/_includes/do-not-localize/reports/ai-augmented-sharing-fetch-fields.md}}
