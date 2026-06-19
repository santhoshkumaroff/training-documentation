# SECTION 4: ADVANCED EXCEL PROJECTS

## Complete Project Documentation for Data Analyst Portfolio

---

## PROJECT 1: Retail Sales Dashboard

### 1.1 Business Problem

**Client**: Regional Sales Manager at a retail chain

**Challenge**: The company operates 50 stores across 4 regions. The sales manager needs a comprehensive dashboard to:
- Monitor daily, weekly, monthly sales performance
- Compare actual sales vs targets
- Identify top and bottom performing stores
- Analyze product category performance
- Track regional trends

**Current Process**: Manual Excel reports taking 4-5 hours daily, prone to errors, no visual insights.

**Expected Solution**: An automated Excel dashboard that updates in 5 minutes and provides interactive analysis capabilities.

### 1.2 Dataset Structure

**Source Files**:

```
File 1: Sales_Transactions.csv
├── Transaction_ID (String)
├── Date (Date)
├── Store_ID (String)
├── Product_ID (String)
├── Quantity (Integer)
├── Unit_Price (Decimal)
├── Total_Amount (Decimal)
├── Discount (Decimal)
└── Net_Amount (Decimal)

File 2: Store_Master.xlsx
├── Store_ID (String)
├── Store_Name (String)
├── Region (String)
├── City (String)
├── State (String)
├── Store_Manager (String)
├── Store_Size (String)
└── Opening_Date (Date)

File 3: Product_Master.xlsx
├── Product_ID (String)
├── Product_Name (String)
├── Category (String)
├── Subcategory (String)
├── Brand (String)
├── Cost_Price (Decimal)
└── MRP (Decimal)

File 4: Targets.xlsx
├── Store_ID (String)
├── Month (Date)
├── Target_Amount (Decimal)
└── Target_Quantity (Integer)
```

**Sample Data (Sales_Transactions)**:

| Transaction_ID | Date | Store_ID | Product_ID | Quantity | Unit_Price | Total_Amount | Discount | Net_Amount |
|----------------|------|----------|------------|----------|------------|--------------|----------|------------|
| TXN001 | 2024-01-15 | S001 | P001 | 2 | 800 | 1600 | 0 | 1600 |
| TXN002 | 2024-01-15 | S001 | P005 | 5 | 25 | 125 | 10 | 115 |
| TXN003 | 2024-01-15 | S002 | P003 | 1 | 500 | 500 | 50 | 450 |
| ... | ... | ... | ... | ... | ... | ... | ... | ... |

**Data Volume**: 50,000 transactions over 12 months

### 1.3 Key Performance Indicators (KPIs)

```
KPI HIERARCHY
==============

PRIMARY KPIs (Executive Summary)
├── Total Revenue
├── Total Orders
├── Average Order Value (AOV)
├── Revenue Growth (MoM)
└── Target Achievement %

SECONDARY KPIs (Regional Analysis)
├── Revenue by Region
├── Store Performance Ranking
├── Top 10 / Bottom 10 Stores
└── Regional Growth Rate

TERTIARY KPIs (Product Analysis)
├── Revenue by Category
├── Top Selling Products
├── Product Mix %
├── Category Growth
└── Inventory Turnover

SUPPORTING KPIs
├── Customer Count
├── Repeat Customer Rate
├── Discount % Given
└── Profit Margin
```

### 1.4 Dashboard Layout

```
DASHBOARD LAYOUT - RETAIL SALES
=================================

+----------------------------------------------------------+
|  RETAIL SALES PERFORMANCE DASHBOARD    | Date: [Auto]    |
|  Period: [Dropdown] Region: [Dropdown] | Updated: [Time] |
+----------------------------------------------------------+
|                                                            |
|  ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐         |
|  │ REVENUE │ │ ORDERS  │ │   AOV   │ │ GROWTH  │         |
|  │ $2.4M   │ │ 12,450  │ │ $192    │ │ +8.5%   │         |
|  │ ▲ +12%  │ │ ▲ +5%   │ │ ▲ +7%   │ │ ▲ +2%   │         |
|  └─────────┘ └─────────┘ └─────────┘ └─────────┘         |
|                                                            |
|  ┌──────────────────────────┐ ┌─────────────────────────┐ |
|  │                          │ │                         │ |
|  │   MONTHLY REVENUE TREND  │ │   REGIONAL SPLIT        │ |
|  │   (Line Chart)           │ │   (Pie/Donut Chart)     │ |
|  │                          │ │                         │ |
|  └──────────────────────────┘ └─────────────────────────┘ |
|                                                            |
|  ┌──────────────────────────┐ ┌─────────────────────────┐ |
|  │                          │ │                         │ |
|  │   CATEGORY PERFORMANCE   │ │   TOP 10 STORES         │ |
|  │   (Bar Chart)            │ │   (Horizontal Bar)      │ |
|  │                          │ │                         │ |
|  └──────────────────────────┘ └─────────────────────────┘ |
|                                                            |
|  ┌──────────────────────────────────────────────────────┐ |
|  │                                                      │ |
|  │   STORE PERFORMANCE MATRIX (Table with Conditional)  │ |
|  │                                                      │ |
|  └──────────────────────────────────────────────────────┘ |
|                                                            |
|  [Region Slicer] [Month Slicer] [Category Slicer]         |
+----------------------------------------------------------+
```

### 1.5 Step-by-Step Solution

**Step 1: Data Preparation (Power Query)**

1. Import all source files using Power Query
2. Clean data:
   - Remove duplicates
   - Handle missing values
   - Standardize formats
3. Merge tables:
   - Sales with Store Master (on Store_ID)
   - Sales with Product Master (on Product_ID)
4. Create calculated columns:
   - Profit = Net_Amount - (Quantity * Cost_Price)
   - Margin % = Profit / Net_Amount
5. Load to Data Model

**Step 2: Data Model Setup**

```
DATA MODEL
===========

Fact_Sales
├── Transaction_ID (PK)
├── Date (FK)
├── Store_ID (FK)
├── Product_ID (FK)
├── Quantity
├── Unit_Price
├── Total_Amount
├── Discount
├── Net_Amount
└── Profit

Dim_Store
├── Store_ID (PK)
├── Store_Name
├── Region
├── City
├── State
└── Store_Size

Dim_Product
├── Product_ID (PK)
├── Product_Name
├── Category
├── Subcategory
└── Brand

Dim_Date
├── DateKey (PK)
├── Date
├── Month
├── Quarter
├── Year
└── DayOfWeek

Fact_Target
├── Store_ID (FK)
├── Month (FK)
├── Target_Amount
└── Target_Quantity
```

**Step 3: Create Calculations**

```excel
Total Revenue: =SUM(Fact_Sales[Net_Amount])
Total Orders: =COUNTA(Fact_Sales[Transaction_ID])
AOV: =DIVIDE([Total Revenue],[Total Orders])
Revenue Growth: =DIVIDE([Current Month Revenue]-[Previous Month Revenue],[Previous Month Revenue])
Target Achievement: =DIVIDE([Total Revenue],[Total Target])
```

**Step 4: Build Dashboard**

1. Create summary sheet with KPI cards
2. Add charts for each analysis dimension
3. Apply consistent formatting
4. Add slicers for interactivity
5. Test all filters and interactions

**Step 5: Final Touches**

1. Add data validation for date range
2. Create print-friendly layout
3. Add instructions sheet
4. Document data sources and refresh process

### 1.6 Interview Questions

**Q1: How did you handle data quality issues in this project?**
**A:** I used Power Query to identify and handle missing values, remove duplicates, and standardize data formats. I created error handling rules and documented all transformation steps.

**Q2: What was the most challenging part of this dashboard?**
**A:** Creating accurate MoM and YoY comparisons required careful date handling and establishing proper relationships between fact and dimension tables.

**Q3: How did you ensure the dashboard was user-friendly?**
**A:** I followed dashboard design best practices: clear visual hierarchy, consistent color scheme, intuitive filters, and provided a user guide with instructions.

---

## PROJECT 2: Finance Dashboard

### 2.1 Business Problem

**Client**: CFO of a mid-size company

**Challenge**: Monthly financial reporting takes too long and lacks interactivity. Need to:
- Track revenue, expenses, and profitability
- Compare actual vs budget
- Analyze department-wise spending
- Monitor cash flow
- Generate board-ready reports

### 2.2 Dataset Structure

```
File 1: GL_Entries.csv
├── Entry_ID
├── Date
├── Account_Code
├── Account_Name
├── Account_Type (Revenue/Expense/Asset/Liability)
├── Department
├── Description
├── Debit
├── Credit
└── Balance

File 2: Budget.xlsx
├── Department
├── Account_Code
├── Month
├── Budget_Amount
└── Category

File 3: Chart_of_Accounts.xlsx
├── Account_Code
├── Account_Name
├── Account_Type
├── Account_Group
└── Parent_Account
```

### 2.3 KPIs

```
FINANCIAL KPIs
===============

INCOME STATEMENT
├── Total Revenue
├── Total Expenses
├── Net Profit
├── Profit Margin %
├── Revenue Growth (YoY)
└── Expense Ratio

BUDGET ANALYSIS
├── Budget vs Actual (Revenue)
├── Budget vs Actual (Expenses)
├── Variance Amount
├── Variance %
└── Forecast Accuracy

CASH FLOW
├── Operating Cash Flow
├── Investing Cash Flow
├── Financing Cash Flow
└── Net Cash Flow

DEPARTMENT ANALYSIS
├── Revenue by Department
├── Expenses by Department
├── Department Profitability
└── Cost per Department
```

### 2.4 Dashboard Layout

```
FINANCE DASHBOARD
==================

+----------------------------------------------------------+
|  FINANCIAL PERFORMANCE DASHBOARD                         |
|  Period: [FY 2024] | Department: [All] | View: [P&L]    |
+----------------------------------------------------------+
|                                                            |
|  ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐         |
|  │ REVENUE │ │ EXPENSE │ │  PROFIT │ │ MARGIN  │         |
|  │ $5.2M   │ │ $4.1M   │ │ $1.1M   │ │ 21.2%   │         |
|  │ ▲ +15%  │ │ ▲ +8%   │ │ ▲ +28%  │ │ ▲ +3%   │         |
|  └─────────┘ └─────────┘ └─────────┘ └─────────┘         |
|                                                            |
|  ┌──────────────────────────────────────────────────────┐ |
|  │                                                      │ |
|  │   MONTHLY P&L TREND (Combo Chart: Revenue + Expenses)│ |
|  │                                                      │ |
|  └──────────────────────────────────────────────────────┘ |
|                                                            |
|  ┌─────────────────────┐ ┌─────────────────────────────┐ |
|  │                     │ │                             │ |
|  │  BUDGET vs ACTUAL   │ │  EXPENSE BREAKDOWN          │ |
|  │  (Variance Chart)   │ │  (Treemap or Pie)           │ |
|  │                     │ │                             │ |
|  └─────────────────────┘ └─────────────────────────────┘ |
|                                                            |
|  ┌──────────────────────────────────────────────────────┐ |
|  │                                                      │ |
|  │  DEPARTMENT-WISE PROFITABILITY (Stacked Bar)         │ |
|  │                                                      │ |
|  └──────────────────────────────────────────────────────┘ |
+----------------------------------------------------------+
```

### 2.5 Key Formulas

```excel
Net Profit Margin: =DIVIDE([Net Profit],[Revenue])

Budget Variance: =ABS([Actual]-[Budget])

Variance %: =DIVIDE([Actual]-[Budget],[Budget])

Revenue Growth: =DIVIDE([Current Year Revenue]-[Previous Year Revenue],[Previous Year Revenue])

Run Rate: =[Current Period Revenue] * (12/[Months Elapsed])

EBITDA: =[Net Profit]+[Interest]+[Tax]+[Depreciation]+[Amortization]
```

### 2.6 Interview Questions

**Q1: How would you handle currency conversion in a multi-country finance dashboard?**
**A:** Create a currency conversion table with exchange rates by date. Use LOOKUP or SUMIFS to apply the correct rate based on transaction date and currency.

**Q2: What is the difference between a static and dynamic budget in Excel?**
**A:** A static budget is fixed for the period. A dynamic budget adjusts based on actual activity levels or can be updated throughout the period.

---

## PROJECT 3: HR Dashboard

### 3.1 Business Problem

**Client**: HR Director

**Challenge**: Need comprehensive workforce analytics:
- Track headcount and attrition
- Monitor diversity and inclusion
- Analyze compensation and benefits
- Measure performance distribution
- Plan workforce needs

### 3.2 Dataset Structure

```
File 1: Employee_Master.xlsx
├── Employee_ID
├── First_Name
├── Last_Name
├── Department
├── Designation
├── Date_of_Joining
├── Date_of_Birth
├── Gender
├── Ethnicity
├── Location
├── Salary
├── Manager_ID
├── Employment_Type
├── Status (Active/Inactive)
└── Termination_Date (if applicable)

File 2: Performance_Reviews.xlsx
├── Employee_ID
├── Review_Date
├── Review_Period
├── Rating (1-5)
├── Goals_Met %
├── Training_Hours
└── Promotion_Eligible

File 3: Recruitment.xlsx
├── Position_ID
├── Position_Title
├── Department
├── Date_Opened
├── Date_Filled
├── Time_to_Fill
├── Cost_of_Hire
├── Source_of_Hire
└── Status

File 4: Exit_Surveys.xlsx
├── Employee_ID
├── Termination_Date
├── Reason_for_Leaving
├── Satisfaction_Score
├── Would_Recommend
└── Exit_Interview_Notes
```

### 3.3 KPIs

```
HR KPIs
========

HEADCOUNT
├── Total Headcount
├── Headcount by Department
├── Headcount by Location
├── New Hires (MTD/YTD)
└── Open Positions

ATTRITION
├── Attrition Rate (Monthly/Annual)
├── Voluntary vs Involuntary
├── Top Reasons for Leaving
├── First-Year Attrition
└── Regrettable Attrition

COMPENSATION
├── Average Salary by Department
├── Salary Range Distribution
├── Pay Equity Analysis
├── Compensation as % of Revenue
└── Bonus Distribution

PERFORMANCE
├── Performance Distribution
├── Average Rating by Department
├── High Performers Count
├── Low Performers Count
└── Training Hours per Employee

DIVERSITY
├── Gender Distribution
├── Ethnicity Distribution
├── Diversity by Level
├── Pay Gap Analysis
└── Inclusion Metrics
```

### 3.4 Dashboard Layout

```
HR ANALYTICS DASHBOARD
=======================

+----------------------------------------------------------+
|  HR ANALYTICS DASHBOARD        Period: [Q1 2024]         |
+----------------------------------------------------------+
|                                                            |
|  ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐         |
|  │HEADCOUNT│ │ ATTRITION│ │AVG SALARY│ │PERFORMERS│        |
|  │  1,234  │ │  8.5%   │ │ $65,000 │ │   4.2    │        |
|  │ ▲ +5%   │ │ ▼ -2%   │ │ ▲ +4%   │ │ ▲ +0.3  │        |
|  └─────────┘ └─────────┘ └─────────┘ └─────────┘         |
|                                                            |
|  ┌──────────────────────────┐ ┌─────────────────────────┐ |
|  │   HEADCOUNT TREND        │ │   DEPARTMENT MIX        │ |
|  │   (Area Chart)           │ │   (Donut Chart)         │ |
|  └──────────────────────────┘ └─────────────────────────┘ |
|                                                            |
|  ┌──────────────────────────┐ ┌─────────────────────────┐ |
|  │   ATTRITION ANALYSIS     │ │   PERFORMANCE MATRIX    │ |
|  │   (Bar + Line Combo)     │ │   (Heat Map)            │ |
|  └──────────────────────────┘ └─────────────────────────┘ |
|                                                            |
|  ┌──────────────────────────┐ ┌─────────────────────────┐ |
|  │   DIVERSITY METRICS      │ │   COMPENSATION BANDS    │ |
|  │   (Stacked Bar)          │ │   (Box Plot style)      │ |
|  └──────────────────────────┘ └─────────────────────────┘ |
+----------------------------------------------------------+
```

### 3.5 Key Formulas

```excel
Attrition Rate: =DIVIDE([Terminations],[Average Headcount])

Headcount Growth: =DIVIDE([Current HC]-[Previous HC],[Previous HC])

Average Tenure: =AVERAGE(DATEDIF([Joining_Date],TODAY(),"Y"))

Pay Equity Ratio: =DIVIDE([Female Avg Salary],[Male Avg Salary])

Performance Index: =AVERAGE([Performance Ratings])
```

### 3.6 Interview Questions

**Q1: How would you calculate attrition rate accurately?**
**A:** Attrition Rate = (Number of Terminations / Average Headcount) * 100. Average Headcount = (Opening HC + Closing HC) / 2. This gives a more accurate picture than just using closing headcount.

**Q2: How do you handle employee data privacy in dashboards?**
**A:** Implement role-based access control, anonymize sensitive data in reports, use aggregation to prevent identification of individuals, and follow company data governance policies.

---

## PROJECT PORTFOLIO PRESENTATION

### How to Present Projects in Interviews

**Structure**:
1. **Business Context**: What problem were you solving?
2. **Data**: What data did you work with?
3. **Approach**: How did you approach the solution?
4. **Technical Details**: What tools and techniques did you use?
5. **Results**: What insights did you discover?
6. **Impact**: What business value was delivered?

### Resume Project Descriptions

**Retail Sales Dashboard**:
> Built an interactive Excel dashboard analyzing 50,000+ sales transactions across 50 stores. Used Power Query for data preparation, Pivot Tables for analysis, and advanced charts for visualization. Reduced reporting time from 4 hours to 15 minutes.

**Finance Dashboard**:
> Created a monthly financial reporting dashboard tracking revenue, expenses, and profitability across 8 departments. Implemented budget variance analysis and automated calculations using advanced Excel functions.

**HR Dashboard**:
> Developed an HR analytics dashboard monitoring headcount, attrition, and performance metrics for 1,200+ employees. Analyzed diversity metrics and compensation data to support workforce planning decisions.

---

*Next: Section 5 - Power BI Fundamentals*
