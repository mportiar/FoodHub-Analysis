# FoodHub-Analysis
This project leverages data analytics to optimize FoodHub's operations. We aim to identify popular restaurants, improve delivery efficiency, and enhance customer satisfaction. By understanding customer preferences and evaluating delivery performance, we can provide actionable insights to strengthen FoodHub's market position.

# FoodHub Data Analysis: Data Driven Business Insights and Recommendations

## Overview
This project analyzes 1,898 food delivery orders across 178 restaurants and 14 cuisine categories from FoodHub in New York[cite: 1, 6, 8, 9]. The goal is to evaluate demand patterns, operational fulfillment times, customer ratings, and commission based revenue to support data driven decisions[cite: 1, 3, 4, 5].

## Context & Program Note
This project was completed as part of the Post Graduate Program in Data Science with Generative AI: Applications to Business (Texas McCombs and Great Learning) using a guided Python notebook template and a final presentation deck[cite: 1, 3]. Because the coursework started from a structured template with fill in the blank code prompts, this repository is presented transparently as an introductory applied analytics portfolio piece rather than a from scratch software engineering project.

## Repository Contents
* `foodhub_order.csv`: Order level dataset with 1,898 rows and 9 columns (`order_id`, `customer_id`, `restaurant_name`, `cuisine_type`, `cost_of_the_order`, `day_of_the_week`, `rating`, `food_preparation_time`, and `delivery_time`)[cite: 1, 6].
* `PYF_Project_Presentation TX.pdf`: Final slide deck summarizing univariate analysis, multivariate analysis, revenue calculations, conclusions, and business recommendations[cite: 1, 2, 3, 4].

## Key Findings
* Demand concentration: American (584 orders), Japanese (470), and Italian (298) lead volume, and weekend orders account for most platform activity[cite: 3, 8, 9, 10].
* Ratings & feedback gap: 736 orders (38.8%) are marked as "Not given", limiting visibility into customer sentiment[cite: 3, 7, 10].
* Order value: 29.24% of orders cost more than $20, while the majority sit at or below that threshold[cite: 3, 13].
* Fulfillment & delivery: Average preparation time is 27.37 minutes and average delivery time is 24.16 minutes, with 10.54% of orders exceeding 60 total minutes[cite: 7, 8, 14, 20].
* Day of week gap: Mean delivery time is longer on weekdays (28.34 minutes) than on weekends (22.47 minutes)[cite: 3, 4, 20].
* Net revenue: The tiered commission model (25% above $20, 15% above $5) generates $6,166.30 in net revenue, led in restaurant sales by Shake Shack, Blue Ribbon Sushi, The Meatball Shop, and Blue Ribbon Fried Chicken[cite: 4, 18, 19].

## Business Recommendations
1. Prioritize retention campaigns and co marketing with top performing restaurants (Shake Shack, The Meatball Shop, Blue Ribbon Sushi, and Blue Ribbon Fried Chicken)[cite: 4, 19].
2. Expand supply and visibility in high demand categories (American and Japanese)[cite: 3, 4, 18].
3. Audit weekday courier allocation and routing to close the delivery gap against weekends[cite: 3, 4, 20].
4. Introduce lightweight incentives to reduce the 38.8% unrated order rate[cite: 3, 4, 7].
5. Test bundles or free delivery thresholds to lift average order value above $20[cite: 3, 4, 13].
6. Monitor outliers crossing the 60 minute fulfillment mark[cite: 4, 20].

## Limitations & Next Steps
* Data scope: No missing nulls were detected, though unrated orders use the string label "Not given"[cite: 7].
* Reproducibility: Adding a standalone, cleaned `.ipynb` notebook with exported chart images and automated validation checks would make the repository stronger for technical reviews.
