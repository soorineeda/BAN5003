# AI-Assisted Seller Support Recommendations — Stage 2

## 1. AI Tool and Purpose

- **Tool:** ChatGPT (OpenAI)
- **Model:** GPT-6
- **Date:** November 29, 2026
- **Project:** Identifying the Top Five Product Categories by Sales Revenue at Olist
- **AI role:** Draft business recommendations using validated SQL and Python results.

SQL and Python were used to calculate revenue and identify the top five categories. ChatGPT was used only to develop business recommendations based on those results.

## 2. Validated Analytical Results

The analysis used historical Olist e-commerce data stored in PostgreSQL.

The team executed `sql/category_revenue.sql` and `src/revenue_analysis.py` to calculate sales revenue by product category.

The analysis included delivered orders with valid product categories. Revenue was calculated using item prices, excluding freight charges.

### Summary

| Metric | Value |
|---|---:|
| Product categories analyzed | 73 |
| Total categorized sales revenue | R$13,050,771.48 |
| Top five category revenue | R$5,266,320.62 |
| Top five revenue contribution | 40.35% |

### Top Five Product Categories

| Rank | Product Category | Distinct Orders | Revenue (R$) |
|---|---|---:|---:|
| 1 | Health & Beauty | 8,647 | 1,233,131.72 |
| 2 | Watches & Gifts | 5,495 | 1,166,176.98 |
| 3 | Bed, Bath & Table | 9,272 | 1,023,434.76 |
| 4 | Sports & Leisure | 7,530 | 954,852.55 |
| 5 | Computers & Accessories | 6,530 | 888,724.61 |

Order counts represent distinct orders within each category. An order containing products from multiple categories may be counted in more than one category.

## 3. Structured AI Prompt

The following prompt was used to generate seller-support recommendations.

### Role

You are a business analyst advising the VP of Seller Operations at Olist.

### Context

Olist sells products across multiple categories. The VP of Seller Operations wants to identify which five categories should receive priority consideration for seller support.

We analyzed historical delivered orders using SQL and Python.

The analysis produced the following validated results:

- Total categories analyzed: 73
- Total categorized revenue: R$13,050,771.48
- Top five revenue: R$5,266,320.62
- Top five contribution: 40.35%

Top five categories:

1. Health & Beauty: R$1,233,131.72
2. Watches & Gifts: R$1,166,176.98
3. Bed, Bath & Table: R$1,023,434.76
4. Sports & Leisure: R$954,852.55
5. Computers & Accessories: R$888,724.61

Revenue represents the sum of item prices for delivered orders and excludes freight charges.

### Task

Based on the validated revenue rankings, recommend how the VP of Seller Operations could prioritize further seller-support assessment.

Provide three practical recommendations and identify additional information needed before allocating resources.

### Constraints

- Use only the analytical results provided.
- Do not invent additional revenue figures or performance metrics.
- Do not assume that high revenue automatically indicates a greater need for seller support.
- Do not make unsupported claims about profitability, customer satisfaction, seller performance, or future growth.
- Recognize that the analysis uses historical data.
- Recognize that records with missing or blank product categories were excluded.
- Recommendations must be practical and appropriate for business decision-making.

### Refuse-If Constraint

If the available data are insufficient to determine profitability, seller support needs, or future category growth, explicitly state that the requested conclusion cannot be supported.

Identify the additional information required instead of inventing results.

### Output Format

Provide:

1. A two-sentence executive takeaway.
2. Three seller-support recommendations.
3. Two limitations.
4. A one-sentence decision boundary.

## 4. AI-Generated Response

### Executive Takeaway

The five highest-revenue product categories generated R$5,266,320.62, representing 40.35% of total categorized sales revenue.

These categories provide a reasonable starting point for evaluating seller-support priorities, although revenue alone does not establish which sellers require additional assistance.

### Recommendation 1: Prioritize Reviews of High-Revenue Categories

Olist should begin its seller-support assessment with the five highest-revenue categories:

- Health & Beauty
- Watches & Gifts
- Bed, Bath & Table
- Sports & Leisure
- Computers & Accessories

These categories collectively account for a substantial portion of historical sales revenue.

The VP of Seller Operations could review seller performance within these categories to identify opportunities for operational improvements.

### Recommendation 2: Evaluate Seller Performance Before Allocating Resources

Revenue rankings should be supplemented with operational performance indicators.

Relevant indicators include:

- Order fulfillment delays
- Cancellation rates
- Customer review scores
- Seller support requests
- Product listing quality

This additional analysis would help distinguish high-revenue categories from categories that have measurable seller-support needs.

### Recommendation 3: Pilot Targeted Seller-Support Initiatives

After identifying specific operational challenges, Olist could test targeted seller-support initiatives.

Potential initiatives include:

- Seller onboarding and training
- Fulfillment process improvements
- Product listing optimization
- Guidance for sellers experiencing recurring operational issues

The company should evaluate the results of these initiatives before expanding them to additional sellers or categories.

### Limitations

**1. Historical data**

The analysis uses historical Olist transactions. Category revenue rankings may have changed, so the results should not be treated as a representation of current market conditions.

**2. Revenue does not measure seller-support needs**

Sales revenue indicates the monetary contribution of a category but does not directly measure profitability, operational challenges, or the potential impact of seller-support investments.

Additionally, records with missing or blank product categories were excluded from category-level calculations.

### Decision Boundary

The revenue rankings can guide which categories Olist investigates first, but they are not sufficient on their own to justify seller-support budget allocations.

## 5. Human Review and Edits

The AI-generated recommendations were evaluated against the analytical results and the project's business decision.

The review focused on the following considerations:

### Numerical Accuracy

The revenue figures and category rankings were compared against the SQL and Python results.

The five leading categories and their revenue values were retained without modification.

### Business Relevance

The recommendations were assessed for relevance to the VP of Seller Operations.

The emphasis was placed on using revenue rankings to identify categories for further seller-support evaluation.

### Avoiding Unsupported Conclusions

The recommendations were framed to avoid suggesting that high-revenue categories necessarily require more support.

Additional seller-level performance information was identified as necessary before allocating resources.

### Limitations

The final recommendations acknowledge that the dataset is historical and that revenue alone cannot determine profitability or seller-support needs.

### Human Review Summary

The recommended approach is to use the five highest-revenue categories as the starting point for further investigation, rather than immediately committing resources based solely on revenue.

## 6. AI Assistance Disclosure

ChatGPT (GPT-6) was used to generate preliminary seller-support recommendations based on validated analytical results.

The team was responsible for defining the business problem, developing and executing SQL queries, running the Python analysis, and verifying the revenue calculations.

AI was not used to calculate revenue, determine category rankings, or generate analytical results.

The AI-generated recommendations are advisory and require human evaluation before being used for business decisions.

The analytical code and outputs are available in the following repository locations:

- `sql/category_revenue.sql`
- `src/revenue_analysis.py`
- `outputs/category_revenue.csv`
- `outputs/top_5_categories.csv`
- `outputs/top_10_revenue.png`