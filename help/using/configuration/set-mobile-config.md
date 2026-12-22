---
solution: Journey Optimizer
product: journey optimizer
title: Set up mobile and web
description: Learn how to configure and monitor mobile and web channels
feature: Channel Configuration
topic: Administration
role: Admin
level: Experienced
keywords: channel, surface, technical, parameters, optimizer
exl-id: 846e0d11-798b-4f3b-80db-848a17d32830
TQID: 'https://experienceleague.adobe.com/wZkMADPKflUPDtBaSa0eEdHESX-0X0MQCqmk98fZn9k'
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: bb359667-ec7d-4d4b-8663-5850fc219d32
    internal-label: Administration
  - id: d556b755-390a-43f0-be32-a08cf6236126
    internal-label: Configuration
subfeature_v2:
  - id: d2e8a157-b3b0-4143-9ff3-809bf400be56
    internal-label: Sandboxes
  - id: cf64c7f6-7428-4ae5-b158-8df9771f38f4
    internal-label: Channel configurations
  - id: 3c5473a1-8c61-58ed-83fe-e928ccbe0743
    internal-label: Channel Configuration
role_v2:
  - id: c66ffd68-0f65-42bb-aa23-b4020f12e0bd
    internal-label: Admin
level_v2:
  - id: d378ca77-2da1-4f39-ad92-1917fe974a38
    internal-label: Experienced
topic_v2:
  - id: b5ce8718-c3af-4fdb-a1a9-fca32f83a87c
    internal-label: Implementation
  - id: d3cdead0-685a-4489-9250-4bb709942f66
    internal-label: Data collection
  - id: eddd9b14-83bd-4ff4-9072-54a4a484abb7
    internal-label: Administration
---
# Get started with Guided channel setup {#set-mobile-config}

>[!BEGINSHADEBOX]

**On this page:** Learn how the Guided Channel Setup workflow automatically creates the tag properties, datastreams, and channel configurations needed to set up mobile and web channels in Adobe Journey Optimizer.

>[!ENDSHADEBOX]

>[!CONTEXTUALHELP]
>id="ajo_mobile_web_setup_name"
>title="Mobile and web configuration name"
>abstract="Enter the name of your mobile or web configuration. This name will be used for every resource automatically created with the Guided Channel Setup."

>[!CONTEXTUALHELP]
>id="ajo_mobile_web_setup_validate_assurance"
>title="Validate with Assurance"
>abstract="Adobe Experience Platform Assurance is embedded into this workflow to help you inspect your SDK implementation, as well as simulate and validate application events."
>additional-url="https://experienceleague.adobe.com/en/docs/experience-platform/assurance/home" text="Adobe Experience Platform Assurance Overview"

**Guided Channel Setup** is a streamlined workflow in Adobe Journey Optimizer that helps you quickly configure mobile and web marketing channels. It lives under **Administration** > **Channels** > **Channel configuration** and automates the creation of essential resources—such as tag properties, datastreams, and channel configurations—across Adobe Experience Platform, Journey Optimizer, and Data Collection. Instead of manually configuring each component, you follow a guided flow that sets everything up for you, so your marketing team can start creating In-app messages, push notifications, and web experiences without delay.

The Guided Channel Setup supports the following platforms and channels.

>[!BEGINTABS]

>[!TAB iOS]

**SDK:** Swift by Apple

**Channels:** Mobile In-App, Mobile Push Message

>[!TAB Android]

**SDK:** Kotlin

**Channels:** Mobile In-App, Mobile Push Message

>[!TAB Web]

**SDK:** JavaScript

**Channels:** Web Basic

>[!ENDTABS]

Note that for each platform that you would like to set up, it is required to create a separate configuration. This is because each app requires a unique Channel Configuration, and this provides the flexibility to determine which channels you would like for each platform.

## Prerequisites {#prereq}

* To effectively implement this, it is essential that a member of the organization with the authority and technical ability to modify website or mobile code oversees the setup.

  Below are the permissions required to run the Guided Channel Setup.

  +++ Required permissions

  <table>
    <thead>
      <tr>
        <th><strong>Solution</strong></th>
        <th><strong>Permissions</strong></th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>
          <p>Data collection</p>
        </td>
        <td>
          <ul>
            <li>Company Rights > Properties</li>
            <li>Property Rights: Develop, publish, manage extensions and environments</li>
            <li>App Surfaces: Manage app Configuration</li>
         </ul>
        </td>
      </tr>
      <tr>
        <td>
          <p>Adobe Experience Platform</p>
        </td>
        <td>
        <ul>
            <li>Data Collection: Manage datastreams</li>
           <li>Sandbox: grant access to sandboxes</li>
            <li>Manage segments: read, create, edit, and delete segment definitions</li>
            <li>Manage profiles: read, create, edit, and delete profiles</li>
            <li>Read datasets: read-only access to datasets</li>
            <li>Read schemas: read-only access to schemas</li>
            <li>Read Identity namespace: read-only access to identity namespace</li>
          </ul>
        </td>
      </tr>
      <tr>
        <td>
         <p>Adobe Journey Optimizer</p>
        </td>
        <td>
          <p>Campaigns: Manage and publish campaigns</p>
        </td>
      </tr>
    </tbody>
  </table>

  +++

* If you are using the Existing configuration option, please ensure that you are using the following Adobe Experience Platform Mobile SDK extension versions. For more details on the SDK setup including the required dependencies and initialization code, please refer to the [following documentation](https://experienceleague.adobe.com/en/docs/platform-learn/implement-mobile-sdk/app-implementation/install-sdks).
  
>[!BEGINTABS]

>[!TAB For iOS]

* Mobile Core v5.2.0 or later
* Adobe Journey Optimizer v5.1.1 or later


>[!TAB For Android]

* Mobile Core v3.1.0 or later
* Adobe Journey Optimizer v3.1.0 or later


>[!ENDTABS]


## Auto-created resources {#auto-create-resources}

The Guided Channel Setup simplifies the rapid configuration of marketing channels, making all essential resources readily available in the Experience Platform, Journey Optimizer, and Data Collection apps. This allows your marketing team to quickly start creating campaigns and journeys. Below is a list of the resources that are auto generated and configured as a part of the Guided Channel Setup.

Browse the tabs below to access the comprehensive lists of all the resources that are auto generated:

>[!BEGINTABS]

>[!TAB iOS]

For the **Initial configuration**, below is a comprehensive list of all the resources created on the **Configuration Details** screen when you click **Auto-Create Resources**.

  <table>
  <thead>
  <tr>
  <th><strong>Solution</strong></th>
  <th><strong>Auto-created resources</strong></th>
  </tr>
  </thead>
  <tbody>
  <tr>
  <td>
  <p>Tags</p>
  </td>
  <td>
  <ul>
  <li>Mobile Tag Property</li>
  <li>Rules</li>
  <li>Data Elements</li>
  <li>Library</li>
  <li>Environments (staging, production, development)</li>
  </ul>
  </td>
  </tr>
  <tr>
  <td>
  <p>Tags Extensions</p>
  </td>
  <td>
  <ul>
  <li>Adobe Experience Platform Edge Network</li>
  <li>Adobe Journey Optimizer</li>
  <li>AEP Assurance</li>
  <li>Consent (with default consent policies enabled)</li>
  <li>Identity (with default ECID, with default stitching rules)</li>
  <li>Mobile Core</li>
  </ul>
  </td>
  </tr>
  <tr>
  <td>
  <p>Assurance</p>
  </td>
  <td>
  <p>Assurance Session</p>
  </td>
  </tr>
  <tr>
  <td>
  <p>Datastreams</p>
  </td>
  <td>
  <p>Datastream with Services</p>
  </td>
  </tr>
  <tr>
  <td>
  <p>Experience Platform</p>
  </td>
  <td>
  <ul>
  <li>Dataset</li>
  <li>Schema</li>
  </ul>
  </td>
  </tr>
  </tbody>
  </table>

  For the **Channel setup**, below is a comprehensive list of all the resources created on the **Add Channels** screen.

  <table>
  <thead>
  <tr>
  <th><strong>Solution</strong></th>
  <th><strong>Auto-created resources</strong></th>
  </tr>
  </thead>
  <tbody>
  <tr>
  <td>
  <p>Journey Optimizer</p>
  </td>
  <td>
  <ul>
  <li>Channel Configuration</li>
  <li>Upload Push Credential (mobile push message only)</li>
  </ul>
  </td>
  </tr>
  </tbody>
  </table>

>[!TAB Android]

For the **Initial configuration**, below is a comprehensive list of all the resources created on the **Configuration Details** screen when you click **Auto-Create Resources**.

  <table>
  <thead>
  <tr>
  <th><strong>Solution</strong></th>
  <th><strong>Auto-created resources</strong></th>
  </tr>
  </thead>
  <tbody>
  <tr>
  <td>
  <p>Tags</p>
  </td>
  <td>
  <ul>
  <li>Mobile Tag Property</li>
  <li>Rules</li>
  <li>Data Elements</li>
  <li>Library</li>
  <li>Environments (staging, production, development)</li>
  </ul>
  </td>
  </tr>
  <tr>
  <td>
  <p>Tags Extensions</p>
  </td>
  <td>
  <ul>
  <li>Adobe Experience Platform Edge Network</li>
  <li>Adobe Journey Optimizer</li>
  <li>AEP Assurance</li>
  <li>Consent (with default consent policies enabled)</li>
  <li>Identity (with default ECID, with default stitching rules)</li>
  <li>Mobile Core</li>
  </ul>
  </td>
  </tr>
  <tr>
  <td>
  <p>Assurance</p>
  </td>
  <td>
  <p>Assurance Session</p>
  </td>
  </tr>
  <tr>
  <td>
  <p>Datastreams</p>
  </td>
  <td>
  <p>Datastream with Services</p>
  </td>
  </tr>
  <tr>
  <td>
  <p>Experience Platform</p>
  </td>
  <td>
  <ul>
  <li>Dataset</li>
  <li>Schema</li>
  </ul>
  </td>
  </tr>
  </tbody>
  </table>

  For the **Channel setup**, below is a comprehensive list of all the resources created on the **Add Channels** screen.

  <table>
  <thead>
  <tr>
  <th><strong>Solution</strong></th>
  <th><strong>Auto-created resources</strong></th>
  </tr>
  </thead>
  <tbody>
  <tr>
  <td>
  <p>Journey Optimizer</p>
  </td>
  <td>
  <ul>
  <li>Channel Configuration</li>
  <li>Upload Push Credential (mobile push message only)</li>
  </ul>
  </td>
  </tr>
  </tbody>
  </table>

>[!TAB Web]

For the **Initial configuration**, below is a comprehensive list of all the resources created on the **Configuration Details** screen when you click **Auto-Create Resources**.

  <table>
  <thead>
  <tr>
  <th><strong>Solution</strong></th>
  <th><strong>Auto-created resources</strong></th>
  </tr>
  </thead>
  <tbody>
  <tr>
  <td>
  <p>Tags</p>
  </td>
  <td>
  <ul>
  <li>Mobile Tag Property</li>
  <li>Rules</li>
  <li>Data Elements</li>
  <li>Library</li>
  <li>Environments (staging, production, development)</li>
  </ul>
  </td>
  </tr>
  <tr>
  <td>
  <p>Tags Extensions</p>
  </td>
  <td>
  <ul>
  <li>Adobe Experience Platform Edge Network</li>
  <li>Adobe Journey Optimizer</li>
  <li>AEP Assurance</li>
  <li>Consent (with default consent policies enabled)</li>
  <li>Identity (with default ECID, with default stitching rules)</li>
  <li>Mobile Core</li>
  </ul>
  </td>
  </tr>
  <tr>
  <td>
  <p>Assurance</p>
  </td>
  <td>
  <p>Assurance Session</p>
  </td>
  </tr>
  <tr>
  <td>
  <p>Datastreams</p>
  </td>
  <td>
  <p>Datastream with Services</p>
  </td>
  </tr>
  <tr>
  <td>
  <p>Experience Platform</p>
  </td>
  <td>
  <ul>
  <li>Dataset</li>
  <li>Schema</li>
  </ul>
  </td>
  </tr>
  </tbody>
  </table>

>[!ENDTABS]

{{$include /help/_includes/do-not-localize/configuration/ai-augmented-set-mobile-config.md}}
