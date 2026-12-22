---
solution: Journey Optimizer
product: journey optimizer
title: Capping API
description: Learn how to work with the Capping API
feature: Journeys, API
role: Developer
level: Beginner
keywords: external, API, optimizer, capping
exl-id: 377b2659-d26a-47c2-8967-28870bddf5c5
TQID: 'https://experienceleague.adobe.com/004R6qxDnmHDaqIT7IJ1mm2yp-s6RvsJFeElaXwRg9A'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
  - id: fe96aceb-8194-4a8a-a6b0-75302d02804d
    internal-label: Integrations
  - id: d998adac-2f81-400b-a669-d07bb196e4eb
    internal-label: Journeys
  - id: 629f438c-ea49-5ade-aa39-c2a256ff3036
    internal-label: API
subfeature_v2:
  - id: d2e8a157-b3b0-4143-9ff3-809bf400be56
    internal-label: Sandboxes
role_v2:
  - id: ff6a42d2-313e-452e-93a6-792e4fad9ff8
    internal-label: Developer
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
---
# Work with the Capping API {#work}

>[!BEGINSHADEBOX]

**On this page:** Learn how to use the Adobe Journey Optimizer Capping API to create, configure, deploy, and monitor endpoint capping configurations that limit calls to external systems.

>[!ENDSHADEBOX]

The Capping API helps you create, configure and monitor your capping configurations.

This section provides global information on how to work with the API. A detailed API description is available in [Adobe Journey Optimizer APIs documentation](https://developer.adobe.com/journey-optimizer-apis){target="_blank"}.

## Capping API description & Postman collection {#description}

The table below lists the available commands for the capping API. Detailed information including request samples, parameters, and response formats is available in the [Adobe Journey Optimizer APIs documentation](https://developer.adobe.com/journey-optimizer-apis/references/journeys-throttling){target="_blank"}.

| Method  | Path   | Description   |
|---|---|---|
| [!DNL POST] | list/endpointConfigs  | Get a list of the endpoint capping configurations |
| [!DNL POST] | /endpointConfigs  | Create an endpoint capping configuration |
| [!DNL POST] | /endpointConfigs/`{uid}`/deploy  | Deploy an endpoint capping configuration |
| [!DNL POST] | /endpointConfigs/`{uid}`/undeploy  | Undeploy an endpoint capping configuration |
| [!DNL POST] | /endpointConfigs/`{uid}`/canDeploy  | Check if an endpoint capping configuration can be deployed or not |
| [!DNL PUT] | /endpointConfigs/`{uid}` | Update an endpoint capping configuration |
| [!DNL GET] | /endpointConfigs/`{uid}` | Retrieve an endpoint capping configuration |
| [!DNL DELETE] | /endpointConfigs/`{uid}` | Delete an endpoint capping configuration |

When a configuration is created or updated, a check is automatically performed to guarantee the syntax and the integrity of the payload.
If some problems occur, the operation returns warnings or errors to help you correct the configuration.

In addition, a Postman collection is available [here](https://github.com/AdobeDocs/JourneyAPI/blob/master/postman-collections/Journeys_Capping-API_postman-collection.json) to help you in your testing configuration. 

This collection has been set up to share the Postman Variable collection generated via __[Adobe I/O Console's Integrations](https://console.adobe.io/integrations) > Try it out > Download for Postman__, which generates a Postman Environment file with the selected integrations values.

Once downloaded and uploaded into Postman, you need to add three variables: `{JO_HOST}`,`{BASE_PATH}` and `{SANDBOX_NAME}`.

* `{JO_HOST}` : [!DNL Journey Optimizer] Gateway URL.
* `{BASE_PATH}` : entry point for the API.
* `{SANDBOX_NAME}` : the header **x-sandbox-name** (for example, 'prod') corresponding to the sandbox name where the API operations will take place. See the [sandboxes overview](https://experienceleague.adobe.com/docs/experience-platform/sandbox/home.html){target="_blank"} for more information. 

## Endpoint configuration

Here is the basic structure of an endpoint configuration:

```json
{
    "url": "<endpoint URL>",  //wildcards are allowed in the endpoint URL
    "methods": [ "<HTTP method such as GET, POST, >, ...],
    "services": {
        "<service name>": { . //must be "action" or "dataSource" 
            "maxHttpConnections": <max connections count to the endpoint (optional)>
            "rating": {          
                "maxCallsCount": <max calls to be performed in the period defined by period/timeUnit>,
                "periodInMs": <integer value greater than 0>
            }
        },
        ...
    }
}
```

>[!IMPORTANT]
>
>The **maxHttpConnections** parameter is optional. It allows you to restrict the number of connections Journey Optimizer will open to the external system.
>
>The max value that can be set is 400. If nothing is specified, then the system may open up to multiple thousands of connections depending on the dynamic scaling of the system.
>
>When the capping configuration is deployed, if no `maxHttpConnections` value has been set, a default `maxHttpConnections = -1` is added into the deployed configuration, and Journey Optimizer uses the default system value.

Example:

```json
{
  "url": "https://api.example.org/data/2.5/*",
  "methods": [
    "GET"
  ],
  "services": {
    "action": {
      "rating": {
        "maxCallsCount": 500,
        "periodInMs": 1000
      }
    }
  }
}
```

>[!IMPORTANT]
>
>The configuration will only be active after calling the **deploy** endpoint.

## Warning and errors 

When a **canDeploy** method is called, the process validates the configuration and returns the validation status identified by its Unique ID, either:

```json

"ok" or "error"

```

The potential errors are:

* **ERR_ENDPOINTCONFIG_100**: capping config: missing or invalid url
* **ERR_ENDPOINTCONFIG_101**: capping config: malformed url
* **ERR_ENDPOINTCONFIG_102**: capping config: malformed url: wildchar in url not allowed in host:port
* **ERR_ENDPOINTCONFIG_103**: capping config: missing HTTP methods
* **ERR_ENDPOINTCONFIG_104**: capping config: no call rating defined
* **ERR_ENDPOINTCONFIG_107**: capping config: invalid max calls count (maxCallsCount)
* **ERR_ENDPOINTCONFIG_108**: capping config: invalid max calls count (periodInMs)
* **ERR_ENDPOINTCONFIG_111**: capping config: can't create endpoint config: invalid payload
* **ERR_ENDPOINTCONFIG_112**: capping config: can't create endpoint config: expecting a JSON payload
* **ERR_AUTHORING_ENDPOINTCONFIG_1**: invalid service name `<!--<given value>-->`: must be 'dataSource' or 'action'
* **ERR_AUTHORING_ENDPOINTCONFIG_2**: endpoint not whitelisted: please contact your administrator
  * If you see this error when attempting to configure a capping rule for a custom action, be sure you are setting "action" (not "dataSource") as the service name in the create or update payload. See example above.

The potential warning is:

**ERR_ENDPOINTCONFIG_106**: capping config: max HTTP connections not defined: no limitation by default

## Use cases  

This section lists key use cases for managing capping configurations in [!DNL Journey Optimizer] and the associated API commands required to implement the use case.

Details on each API command are available in the [API description & Postman collection](#description).

+++Create and deploy a new capping configuration

API calls to use:

1. **`list`** – Retrieves existing configurations.  
1. **`create`** – Creates a new configuration.  
1. **`candeploy`** – Checks whether the configuration can be deployed.  
1. **`deploy`** – Deploys the configuration.  

+++

+++Update and deploy a capping configuration (not yet deployed)

API calls to use:

1. **`list`** – Retrieves existing configurations.  
1. **`get`** – Fetches details of a specific configuration.  
1. **`update`** – Modifies the configuration.  
1. **`candeploy`** – Checks deployment eligibility.  
1. **`deploy`** – Deploys the configuration.  

+++

+++Undeploy and delete a deployed capping configuration

API calls to use:

1. **`list`** – Retrieves existing configurations.  
1. **`undeploy`** – Undeploys the configuration.  
1. **`delete`** – Removes the configuration.  

+++

+++Delete a deployed capping configuration in one step

In only one API call, you can undeploy and delete the configuration with the use of the `forceDelete` parameter.

API calls to use:

1. **`list`** – Retrieves existing configurations.  
1. **`delete` (with `forceDelete` parameter)** – Forces deletion of a deployed configuration in a single step.  

+++

+++Update a capping configuration already deployed

>[!NOTE]
>
>A redeployment is required after updating an already deployed configuration. 
 
API calls to use:

1. **`list`** – Retrieves existing configurations.  
1. **`get`** – Fetches details of a specific configuration.  
1. **`update`** – Modifies the configuration.  
1. **`undeploy`** – Undeploys the configuration before applying changes.  
1. **`candeploy`** – Checks deployment eligibility.  
1. **`deploy`** – Deploys the updated configuration.  

+++

{{$include /help/_includes/do-not-localize/configuration/ai-augmented-capping.md}}
