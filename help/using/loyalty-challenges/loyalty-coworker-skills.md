---
solution: Journey Optimizer
product: journey optimizer
title: Coworker for Loyalty
description: Discover the CX Enterprise Coworker skills available for creating, managing, and analyzing loyalty challenges in Adobe Journey Optimizer, with in-depth guidance and sample prompts.
feature: Overview
topic: Artificial Intelligence
role: User
level: Beginner
mini-toc-levels: 1
exl-id: 876b7770-9b11-4e3c-b426-5ffb06e093cf
product_v2:
  - id: cb954087-f4fc-4456-afb9-e939cabcdc79
    internal-label: Journey Optimizer
feature_v2:
  - id: dc22c819-3f29-4e91-8b7d-5c6719831141
    internal-label: Content management
  - id: bb359667-ec7d-4d4b-8663-5850fc219d32
    internal-label: Administration
subfeature_v2:
  - id: d595a60b-bcf5-4a63-a189-66a0be755cc7
    internal-label: Templates
  - id: fdac7813-bd56-47ae-9f6d-fa94ad1c5dee
    internal-label: Overview
role_v2:
  - id: b69b2659-1057-424e-8fc5-ed9e016dc554
    internal-label: User
level_v2:
  - id: e8ccd51f-da0d-4e3b-939b-e30d5ebb1ea5
    internal-label: Beginner
---

# Coworker for Loyalty {#loyalty-coworker-skills}

>[!BEGINSHADEBOX]

**On this page:** See what Coworker can do for your loyalty program, with prompts to try for each skill.

>[!ENDSHADEBOX]

Describe the challenge you want in plain language: Coworker sets it up with its audience, tasks, dates, and reward. Coworker also answers your questions about points, tiers, and revenue, and suggests the next challenges to run. New to Coworker? Start with [Use Coworker in Journey Optimizer](../start/coworker.md).

>[!AVAILABILITY]
>
>Loyalty skills are available in Coworker for eligible organizations. Customers with a Loyalty license can access these loyalty skills, even if they do not have an additional Coworker license.

| Skill | What it does |
| --- | --- |
| [Loyalty Challenge Management](#loyalty-challenge-management) | Creates and manages loyalty challenges from a description. |
| [Loyalty Insights](#loyalty-data-insight) | Answers questions about points, tiers, redemptions, revenue, and discounts. |
| [Loyalty Opportunities](#loyalty-opportunities) | Suggests challenges to run, based on your program's trends and performance. |

## Loyalty Challenge Management {#loyalty-challenge-management}

Describe your challenge in a prompt, and Coworker creates it for you: who qualifies, what members must do and how often, when it runs, and the reward. To set up a challenge yourself, see the [Loyalty Challenges guide](get-started.md).

| You want to | Ask Coworker |
| --- | --- |
| Reward steps completed in order | *Build a challenge called "New Account Kickstart" for newly enrolled customers that requires them to complete these steps in order: open a checking account, fund it with at least $500, and download the mobile app. When all steps are done, reward them with 5,000 bonus points. Run it from September 1 to October 31, Eastern timezone.* |
| Reward total spend over a period | *Create a challenge called "Spend & Earn Summer" for cardholders where members earn a $50 statement credit once they spend $1,500 on their credit card during the third quarter. Start it July 1, Eastern timezone.* |
| Reward a streak | *Create a challenge called "Frequent Flyer Sprint" for elite tier members that requires 3 flights per month for two consecutive months. Reward completion with a tier-status extension and 10,000 bonus miles. Start the first of next month, Pacific timezone.* |
| Reward a single action | *Set up a challenge named "Go Paperless" that rewards postpaid subscribers with 500 bonus points after they enroll in autopay and switch to paperless billing within 30 days. Begin on the first of next month, Central timezone.* |
| Reward an engagement goal | *Create a challenge called "Explorer Badge" for members that requires them to complete 5 activities across at least 3 different categories during the month of August. Reward them with 1,000 points and an "Explorer" badge on completion. Start August 1, Mountain timezone.* |
| Reward a daily action | *Help me create a challenge for matcha lovers that requires them to come into the store every day this week and buy a matcha drink. Their reward should be an extra 200 points if they complete the challenge. Call it "Mad about Matcha", use SKU matcha-001, start it Monday next week, Eastern timezone.* |

>[!BEGINSHADEBOX]

**Good to know:**

* **Tips**: give the challenge a clear name in quotes, and say who qualifies (all members, a tier, a segment, new enrollees, cardholders, or subscribers), what members must do and the frequency, threshold, or sequence that counts as completion, the start date (and the end date for a fixed duration) with the timezone, and the reward (points, miles, statement credits, status extensions, vouchers, or perks). Name the SKU, product, account action, or engagement event that the challenge tracks.
* **Currently not supported**: challenge deletion, and full content authoring automation for challenge messaging in all cases.
* For the manual steps, see [Create the challenge](create-challenges.md#create-the-challenge), [Add tasks](create-challenges.md#add-tasks), [Define the task attributes](create-tasks.md#define-attributes), and [Choose customer activity](create-tasks.md#choose-activity).

>[!ENDSHADEBOX]

### How-to video {#loyalty-challenge-management-videos}

Learn how Coworker creates, manages, and optimizes loyalty challenges in this video.

>[!VIDEO](https://video.tv.adobe.com/v/3496528?quality=12)

## Loyalty Insights {#loyalty-data-insight}

Ask about your loyalty program in plain language. Coworker answers with figures on points granted, earned, and redeemed, point balances, order revenue, and loyalty discounts, broken down by tier, program, product category, or period.

| You want to | Ask Coworker |
| --- | --- |
| Count the points granted | *How many loyalty points were granted during August 2026?* |
| Compare loyalty tiers | *How many loyalty points were gained by members in each loyalty tier during August 2026?* |
| Track point balances | *Show the total loyalty points balance broken down by loyalty tier during August 2026.* |
| Analyze revenue | *What was the total order revenue for each loyalty tier during August 2026?* |
| Analyze discounts | *Show the total loyalty discounts broken down by product category during August 2026.* |
| Get a performance report | *Show me the loyalty program performance report for Q3 2026.* |

To check this yourself in Journey Optimizer, see [Reports view](loyalty-performance.md#reports-view).

## Loyalty Opportunities {#loyalty-opportunities}

Ask Coworker what to do next. It surfaces specific challenge opportunities based on your loyalty program's trends and performance data, for example to increase member spend, win back inactive members, improve underperforming challenges, promote products or categories, or address points expiry. You can then pass an opportunity to [Loyalty Challenge Management](#loyalty-challenge-management) to create or edit the challenge, without leaving the conversation.

| You want to | Ask Coworker |
| --- | --- |
| Get recommendations | *What should we do to grow our loyalty program?* |
| Focus on a goal | *Show me opportunities to increase member spend.* |
| Win back inactive members | *Which challenges could help win back inactive members?* |
| Understand a recommendation | *Why is this opportunity recommended?* |
| Turn an opportunity into a challenge | *Create a challenge from this opportunity.* |

>[!BEGINSHADEBOX]

**Good to know:**

* To review an opportunity, open the **Opportunities** tab and select **View details** to see the proposed challenge and its rationale.
* Select **Create with AI** to pass an opportunity to Loyalty Challenge Management, then continue the conversation to give any missing details.
* You can ask about product or category promotion without naming a specific product.
* After the challenge is created or edited, review the challenge details and journey in challenge authoring before publishing.
* For the manual steps, see [Opportunities tab](loyalty-performance.md#opportunities-view).

>[!ENDSHADEBOX]

{{$include /help/_includes/do-not-localize/loyalty-challenges/ai-augmented-loyalty-coworker-skills.md}}
