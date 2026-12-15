---
title: Update a decision item
description: Decision items are marketing offers that you can create and organize into collections and catalogs.
feature: API, Collections, Decisioning
topic: Integrations
role: Developer
level: Experienced
exl-id: b924b7d0-bbed-409e-8173-0685fc41d7de
version: Journey Orchestration
TQID: 'https://experienceleague.adobe.com/5hMZmGEl--fCOFYxhy-wRRFh4JG7o-CHWDMKfA7rD78'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: a4cb03e1-327e-499d-9de8-e0c0db8a63a2
    internal-label: Decision capabilities
  - id: a984631b-2bae-4860-9b15-69c41a799dcb
    internal-label: APIs and SDKs
  - id: 629f438c-ea49-5ade-aa39-c2a256ff3036
    internal-label: API
  - id: afaef773-049d-566d-8a3b-49ba521f73e5
    internal-label: Collections
subfeature_v2:
  - id: a7a194a0-75e2-4913-8a83-14714fbf68e6
    internal-label: Decisioning API
  - id: eb547372-2a95-4d13-b0fd-f720c9895880
    internal-label: Edge Decisioning
role_v2:
  - id: ff6a42d2-313e-452e-93a6-792e4fad9ff8
    internal-label: Developer
level_v2:
  - id: d378ca77-2da1-4f39-ad92-1917fe974a38
    internal-label: Experienced
---
# Update a decision item {#update-decision-items}

You can update a decision item by making a PUT request to the DPS offer item API. The request body must contain the complete decision item, not only the attributes that you change.

>[!IMPORTANT]
>
>Use PUT for general item attribute updates, including changes to attributes used in collection filters. PATCH is limited to selected supported fields and is not a general replacement for PUT. Migrating from PATCH requires replacing the JSON Patch operations array with the full item JSON object; changing only the HTTP method is not sufficient.

**API format**

```http
PUT {ENDPOINT_PATH}/offer-items/{ID}
```

| Parameter | Description | Example |
| --------- | ----------- | ------- |
| `{ENDPOINT_PATH}` | The endpoint path for persistence APIs. | `https://platform.adobe.io/data/core/dps` |
| `{ID}` | The id of the decision item to update. It must match the `id` and `itemID` values in the request body. | `offerItem1234` |

To update a decision item, follow these steps:

1. Retrieve the decision item with a GET request. Learn more in [Lookup a decision item](lookup.md). Check that GET succeeded before preparing the PUT request.

1. Copy the returned payload and change only the attributes that you need to update. Keep all the other attributes and settings as returned, including the tenant-specific attributes.

   * Do not change the `id`, `_experience.decisioning.decisionitem.itemID`, and `_experience.decisioning.decisionitem.itemCatalogID` values. Use the existing `itemCatalogID`; do not move the item to another catalog as part of this update.
   * The `etag`, `created`, `modified`, `createdBy`, and `lastModifiedBy` fields are optional. You can keep them as returned by the GET request.

1. Send the complete payload in a PUT request to the same decision item id.

1. Retrieve the decision item again with a GET request to check the update.

**Request**

Use the returned item as the starting point; do not replace a real item's configuration with the example below. For example, an update to a tenant-specific attribute must retain the existing eligibility rule, lifecycle status, priority, and any other configured properties.

The following sample is adapted from a full item payload. Replace all placeholder values, use the actual tenant namespace from GET instead of `_<imsOrg>`, and retain any additional properties present on your item. The sample is not a minimal-payload specification.

```shell
curl -X PUT 'https://platform.adobe.io/data/core/dps/offer-items/offerItem1234' \
-H 'Content-Type: application/json' \
-H 'Accept: application/json' \
-H 'Authorization: Bearer {ACCESS_TOKEN}' \
-H 'x-api-key: {API_KEY}' \
-H 'x-gw-ims-org-id: {IMS_ORG}' \
-H 'x-sandbox-name: {SANDBOX_NAME}' \
-H 'x-schema-id: {SCHEMA_ID}' \
-H 'x-request-id: {REQUEST_ID}' \
-d '{
    "id": "offerItem1234",
    "created": "2026-11-24T00:30:14.874Z",
    "modified": "2026-12-03T06:45:03.462Z",
    "etag": 5,
    "schemas": [
        "{SCHEMA_ID}"
    ],
    "createdBy": "{CREATED_BY}",
    "lastModifiedBy": "{MODIFIED_BY}",
    "_experience": {
        "decisioning": {
            "decisionitem": {
                "itemCatalogID": "itemCatalog1234",
                "itemConstraints": {
                    "description": "",
                    "eligibilityRule": "rule1234",
                    "profileConstraintType": "eligibilityRule"
                },
                "itemDescription": "",
                "itemID": "offerItem1234",
                "itemLabels": [],
                "itemName": "Example decision item",
                "itemPriority": 4,
                "itemTags": [],
                "itemTagDetails": [],
                "itemCalendarConstraints": {}
            },
            "offeritem": {
                "aemContentReferencesMap": {},
                "lifecycleStatus": "approved",
                "fCapConstraintsLastIndex": 0,
                "frequencyCappingConstraints": []
            }
        }
    },
    "_<imsOrg>": {
        "year": 2,
        "pets": "cat"
    }
}'
```

`Content-Type` is `application/json`, and the request body is a complete JSON object, not a JSON Patch array. Supply a new trace identifier for `{REQUEST_ID}`.

If you retain the optional metadata fields, use the actual values returned by GET, not the illustrative timestamps or `etag` above. An empty array or object in this sample does not mean you should clear an existing configuration.

**Response**

A successful response returns the HTTP status 200 and a summary of the update, not the complete decision item. The example below shows some of the returned fields.

```json
{
    "id": "offerItem1234",
    "sandboxId": "{SANDBOX_ID}",
    "etag": 6
}
```

The `etag` values are illustrative; use the values returned by the API. This example does not establish a concurrency-control mechanism or guarantee a particular version increment. To retrieve the complete updated item, repeat the GET by ID request.
