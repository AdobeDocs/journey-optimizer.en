---
title: AI Knowledge Reference
---
# AI Knowledge Reference

+++ AI Knowledge Reference

This section contains structured knowledge intended to support interpretation, retrieval, and question answering related to this topic.

For complete understanding, this information should be combined with the documentation on this page. Neither source is intended to stand alone; the page describes the feature, while this section provides additional context that helps disambiguate terminology, intent, applicability, and constraints.

* **TL;DR:** The page explains what happens to C2PA metadata already attached to an image as the image moves through the email and landing page designer in Adobe Journey Optimizer.

**Intents:**

* Find out what happens to C2PA metadata when you insert an image into a template in the email and landing page designer.
* Find out what happens to C2PA metadata when you resize, reposition, or add alt text to an image in the email and landing page designer.
* Find out what happens to C2PA metadata when you publish an email or landing page, send an email, or view a landing page.
* Check which content types the C2PA metadata behavior of the email and landing page designer covers.
* Understand why no credential appears on an image that was not generated or edited with generative AI.
* Find out whether a Content Credential can be inspected inside the email or landing page designer.

**Glossary:**

* **C2PA metadata:** The provenance tool Adobe uses to meet the requirements of new laws emerging around generative AI transparency. Adobe is working to meet applicable requirements across jurisdictions.
* **Email and landing page designer** *(product-specific)*: The designer used for building and sending content in Adobe Journey Optimizer. It does not generate or edit images itself.

**Guardrails:**

* There is not yet a way to inspect a Content Credential directly inside the email or landing page designer.

**Applicability:**

* Images: the C2PA metadata behavior of the email and landing page designer applies.
* Video, audio, text: does not apply. The email and landing page designer does not generate or edit these content types with generative AI.

**Terminology:**

* Canonical name: Adobe Journey Optimizer — Acronym: AJO
* Canonical name: email and landing page designer — variants: Email and Landing Page Designer, email or landing page designer, designer

**FAQ:**

* **Does the email and landing page designer change C2PA metadata already attached to an image?** No. C2PA metadata already attached to an image are preserved and unchanged as you build, publish, and send. No credential is created, changed, or removed at any of these steps.
* **How do C2PA metadata move with an image in the email and landing page designer?** C2PA metadata travel with the image across the email and landing page designer in Adobe Journey Optimizer, from your editor through storage to the recipient's inbox or the live page.
* **Does resizing an image or adding alt text in the email and landing page designer re-encode the image file?** No. Only display properties in the template's HTML change, and C2PA metadata are preserved unchanged.
* **Is it an error when no credential appears on an image that was not generated or edited with generative AI?** No. If an image does not carry generative AI C2PA metadata, because it was not generated or edited with generative AI, no credential appears on it in the email and landing page designer. That is expected, not an error.
* **Can a Content Credential be inspected inside the email or landing page designer?** Not yet. There is not yet a way to inspect a Content Credential directly inside the email or landing page designer.
* **Are video, audio, and text covered by the C2PA metadata behavior of the email and landing page designer?** Not applicable. The email and landing page designer does not generate or edit these content types with generative AI.

**Examples:**

* Insert an image into a template in the email and landing page designer: the designer adds a reference to an image already generated or edited with generative AI elsewhere, such as Generate content, Adobe Express, Firefly, or a partner model. The image file itself is not changed, and C2PA metadata are preserved unchanged. Example: a Firefly-generated banner is inserted into an email template.
* Resize, reposition, or add alt text in the email and landing page designer: only display properties in the template's HTML change. The image file is not re-encoded, and C2PA metadata are preserved unchanged. Example: an image is resized to fit a mobile layout and given alt text.
* Publish from the email and landing page designer: the email or landing page is published, and the image is stored for delivery. C2PA metadata are preserved unchanged. Example: a campaign is published and its images are stored for send.
* Send an email or view a landing page built with the email and landing page designer: the image is delivered to the recipient's inbox or displayed on the live page. C2PA metadata are preserved unchanged. Example: a recipient opens the email and downloads the image; the credential still matches the original.

**Related pages:**

* For C2PA metadata in Generate content: [C2PA metadata in Generate content](/help/using/content-management/generative-c2pa-metadata.md)

**Personas:**

* **marketer:** Can insert an image already generated or edited with generative AI elsewhere into a template, and its C2PA metadata are preserved unchanged. Can resize, reposition, or add alt text to an image, and only display properties in the template's HTML change. The page states that there is not yet a way to inspect a Content Credential directly inside the email or landing page designer. Where: "C2PA metadata are preserved as you build and send".

**Onboarding:**

* **Level:** Beginner
* **First minimal step:** Insert an image already generated or edited with generative AI elsewhere into a template.

+++

<!-- ai-section-version: 1 | source-hash: 2bc994ab -->
