# SECTION 8: POWER BI DASHBOARD PROJECTS

## End-to-End Dashboard Implementation Guide

---

## Project 1: Retail Analytics Dashboard

### Business Requirement

**Client**: VP of Sales at a national retail chain

**Objectives**:
- Monitor real-time sales performance across 100+ stores
- Identify top/bottom performing regions and products
- Track sales targets and forecast performance
- Enable drill-down from summary to transaction level

**Key Stakeholders**:
- Executive Team: High-level KPIs
- Regional Managers: Regional performance
- Store Managers: Store-level metrics
- Product Team: Product category analysis

### Dataset Design

```
TABLES AND COLUMNS
===================

Fact_Sales (500,000 rows)
├── SaleKey (PK)
├── DateKey (FK)
├── ProductKey (FK)
├── StoreKey (FK)
├── CustomerKey (FK)
├── Quantity
├── UnitPrice
├── Discount
├── TotalAmount
├── Cost
└── Profit

Dim_Product (5,000 rows)
├── ProductKey (PK)
├── ProductName
├── CategoryKey (FK)
├── SubcategoryKey (FK)
├── BrandKey (FK)
├── SupplierKey (FK)
├── CostPrice
├── MRP
└── LaunchDate

Dim_Store (200 rows)
├── StoreKey (PK)
├── StoreName
├── RegionKey (FK)
├── City
├── State
├── Country
├── StoreType
├── StoreSize
└── OpenDate

Dim_Date (3,650 rows)
├── DateKey (PK)
├── Date
├── Year
├── Quarter
├── Month
├── MonthName
├── Week
├── DayOfWeek
├── DayName
├── IsWeekend
├── IsHoliday
└── FiscalYear

Dim_Customer (100,000 rows)
├── CustomerKey (PK)
├── CustomerName
├── Segment
├── City
├── State
├── Country
├── CustomerSince
└── LifetimeValue
```

### Data Model Diagram

```
STAR SCHEMA
============

                    Dim_Date
                       │
                       │ 1:*
                       │
Dim_Brand ─── Dim_Product ──── Fact_Sales ──── Dim_Store
                       │            │              │
                       │            │              │
                    Dim_Category  Dim_Customer  Dim_Region
```

### DAX Measures

```dax
// Base Measures
Total Sales = SUM(Fact_Sales[TotalAmount])
Total Cost = SUM(Fact_Sales[Cost])
Total Profit = [Total Sales] - [Total Cost]
Total Quantity = SUM(Fact_Sales[Quantity])
Order Count = DISTINCTCOUNT(Fact_Sales[SaleKey])
Customer Count = DISTINCTCOUNT(Fact_Sales[CustomerKey])

// Profitability
Profit Margin = DIVIDE([Total Profit], [Total Sales], 0)
Average Order Value = DIVIDE([Total Sales], [Order Count], 0)
Revenue per Customer = DIVIDE([Total Sales], [Customer Count], 0)

// Time Intelligence
Sales MTD = TOTALMTD([Total Sales], Dim_Date[Date])
Sales QTD = TOTALQTD([Total Sales], Dim_Date[Date])
Sales YTD = TOTALYTD([Total Sales], Dim_Date[Date])
Sales SPLY = CALCULATE([Total Sales], SAMEPERIODLASTYEAR(Dim_Date[Date]))
YoY Growth = DIVIDE([Total Sales] - [Sales SPLY], [Sales SPLY], 0)
MoM Growth = DIVIDE([Total Sales] - [Total Sales Prev Month], [Total Sales Prev Month], 0)

// Ranking
Sales Rank = RANKX(ALL(Dim_Product), [Total Sales], , DESC, DENSE)
Store Rank = RANKX(ALL(Dim_Store), [Total Sales], , DESC, DENSE)

// Target Achievement
Target Achievement = DIVIDE([Total Sales], [Total Target], 0)
```

### Dashboard Wireframe

```
RETAIL ANALYTICS DASHBOARD
=============================

+----------------------------------------------------------+
|  RETAIL ANALYTICS DASHBOARD                              |
|  [Company Logo]                    Last Updated: [Auto]  |
+----------------------------------------------------------+
|                                                            |
|  FILTERS: [Date Range] [Region] [Category] [Store Type]  |
|                                                            |
+----------------------------------------------------------+
|                                                            |
|  ┌────────────┐ ┌────────────┐ ┌────────────┐            |
|  │  TOTAL     │ │  TOTAL     │ │  PROFIT    │            |
|  │  SALES     │ │  ORDERS    │ │  MARGIN    │            |
|  │  $12.5M    │ │  45,230    │ │  18.5%     │            |
|  │  ▲ +12.3%  │ │  ▲ +8.7%   │ │  ▲ +2.1%   │            |
|  │  vs PY     │ │  vs PY     │ │  vs PY     │            |
|  └────────────┘ └────────────┘ └────────────┘            |
|                                                            |
|  ┌─────────────────────────┐ ┌─────────────────────────┐ |
|  │                         │ │                         │ |
|  │  SALES TREND            │ │  REGIONAL PERFORMANCE   │ |
|  │  (Line Chart)           │ │  (Map or Bar Chart)     │ |
|  │  - Monthly trend        │ │  - Sales by region      │ |
|  │  - Target line          │ │  - Bubble size = sales  │ |
|  │  - Last year comparison │ │  - Color = growth       │ |
|  │                         │ │                         │ |
|  └─────────────────────────┘ └─────────────────────────┘ |
|                                                            |
|  ┌─────────────────────────┐ ┌─────────────────────────┐ |
|  │                         │ │                         │ |
|  │  CATEGORY BREAKDOWN     │ │  TOP 10 PRODUCTS        │ |
|  │  (Treemap or Donut)     │ │  (Horizontal Bar)       │ |
|  │  - By category          │ │  - Sorted by sales      │ |
|  │  - Drill to subcategory │ │  - Color = profit margin│ |
|  │                         │ │                         │ |
|  └─────────────────────────┘ └─────────────────────────┘ |
|                                                            |
|  ┌──────────────────────────────────────────────────────┐ |
|  │                                                      │ |
|  │  STORE PERFORMANCE MATRIX                            │ |
|  │  (Table with Conditional Formatting)                 │ |
|  │  Store | Region | Sales | Target | Achievement | Var │ |
|  │                                                      │ |
|  └──────────────────────────────────────────────────────┘ |
+----------------------------------------------------------+
```

### Visual Selection Justification

| Visual | Purpose | Why This Type |
|--------|---------|---------------|
| Card | KPI display | Single number with context |
| Line Chart | Trend analysis | Shows change over time |
| Bar Chart | Comparison | Easy to compare categories |
| Map | Geographic analysis | Visual location context |
| Table | Detailed data | Shows exact numbers |
| Slicer | Filtering | Interactive control |

### Final Insights

The dashboard should reveal:
1. Which regions are performing above/below target
2. Seasonal sales patterns and trends
3. Top and bottom performing products
4. Store performance variations
5. Profit margin distribution across categories

---

## Project 2: HR Analytics Dashboard

### Business Requirement

**Client**: Chief Human Resources Officer (CHRO)

**Objectives**:
- Track workforce demographics and diversity
- Monitor attrition and retention metrics
- Analyze compensation and pay equity
- Measure performance distribution

### Dataset Design

```
TABLES
=======

Fact_Employee (5,000 rows)
├── EmployeeKey (PK)
├── DepartmentKey (FK)
├── PositionKey (FK)
├── LocationKey (FK)
├── ManagerKey (FK)
├── HireDate
├── BirthDate
├── Gender
├── Ethnicity
├── Salary
├── PerformanceRating
├── LastReviewDate
├── Status
└── TerminationDate

Dim_Department (20 rows)
├── DepartmentKey (PK)
├── DepartmentName
├── Division
├── CostCenter
└── DepartmentHead

Dim_Position (200 rows)
├── PositionKey (PK)
├── PositionTitle
├── JobFamily
├── Level
├── MinSalary
└── MaxSalary

Dim_Location (50 rows)
├── LocationKey (PK)
├── City
├── State
├── Country
└── TimeZone

Fact_Attrition (1,000 rows)
├── AttritionKey (PK)
├── EmployeeKey (FK)
├── TerminationDate
├── ReasonCategory
├── ReasonDetail
├── ExitInterviewScore
└── Regrettable
```

### Key DAX Measures

```dax
// Headcount
Total Headcount = COUNTROWS(FILTER(Fact_Employee, Fact_Employee[Status] = "Active"))
New Hires = COUNTROWS(FILTER(Fact_Employee, Fact_Employee[HireDate] >= [PeriodStart]))
Terminations = COUNTROWS(Fact_Attrition)

// Attrition
Attrition Rate = DIVIDE([Terminations], [Average Headcount], 0)
Voluntary Attrition = DIVIDE(CALCULATE([Terminations], Fact_Attrition[ReasonCategory] = "Voluntary"), [Terminations], 0)
First Year Attrition = DIVIDE(CALCULATE([Terminations], DATEDIFF(Fact_Attrition[HireDate], Fact_Attrition[TerminationDate], YEAR) < 1), [Terminations], 0)

// Compensation
Average Salary = AVERAGE(Fact_Employee[Salary])
Median Salary = MEDIAN(Fact_Employee[Salary])
Salary Range = MAX(Fact_Employee[Salary]) - MIN(Fact_Employee[Salary])
Pay Equity Ratio = DIVIDE(AVERAGE(FILTER(Fact_Employee, Fact_Employee[Gender] = "Female")[Salary]), AVERAGE(FILTER(Fact_Employee, Fact_Employee[Gender] = "Male")[Salary]), 0)

// Performance
Average Rating = AVERAGE(Fact_Employee[PerformanceRating])
High Performers = COUNTROWS(FILTER(Fact_Employee, Fact_Employee[PerformanceRating] >= 4))
Low Performers = COUNTROWS(FILTER(Fact_Employee, Fact_Employee[PerformanceRating] <= 2))
```

### Dashboard Layout

```
HR ANALYTICS DASHBOARD
=======================

+----------------------------------------------------------+
|  HR ANALYTICS DASHBOARD                                   |
|  Period: [Dropdown] Department: [Dropdown]                |
+----------------------------------------------------------+
|                                                            |
|  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐     |
|  │HEADCOUNT │ │ATTRITION │ │AVG SALARY│ │AVG RATING│     |
|  │  4,523   │ │  12.3%   │ │ $72,500  │ │   3.8    │     |
|  │  ▲ +5.2% │ │  ▼ -2.1% │ │  ▲ +4.5% │ │  ▲ +0.2  │     |
|  └──────────┘ └──────────┘ └──────────┘ └──────────┘     |
|                                                            |
|  ┌─────────────────────────┐ ┌─────────────────────────┐ |
|  │  HEADCOUNT TREND        │ │  DEPARTMENT MIX         │ |
|  │  (Stacked Area)         │ │  (Donut Chart)          │ |
|  │  - By department        │ │  - By department        │ |
|  └─────────────────────────┘ └─────────────────────────┘ |
|                                                            |
|  ┌─────────────────────────┐ ┌─────────────────────────┐ |
|  │  ATTRITION ANALYSIS     │ │  PERFORMANCE MATRIX     │ |
|  │  (Clustered Bar)        │ │  (Heat Map)             │ |
|  │  - By reason            │ │  - Dept vs Rating       │ |
|  │  - By department        │ │                         │ |
|  └─────────────────────────┘ └─────────────────────────┘ |
|                                                            |
|  ┌─────────────────────────┐ ┌─────────────────────────┐ |
|  │  DIVERSITY METRICS      │ │  COMPENSATION BANDS     │ |
|  │  (Stacked Bar)          │ │  (Box Plot style)       │ |
|  │  - Gender distribution  │ │  - By level             │ |
|  └─────────────────────────┘ └─────────────────────────┘ |
+----------------------------------------------------------+
```

---

## Project 3: E-Commerce Dashboard

### Business Requirement

**Client**: Head of E-Commerce

**Objectives**:
- Monitor online sales and conversion rates
- Analyze customer behavior and segmentation
- Track marketing campaign effectiveness
- Identify product performance trends

### Dataset Design

```
TABLES
=======

Fact_Orders (1,000,000 rows)
├── OrderKey (PK)
├── DateKey (FK)
├── CustomerKey (FK)
├── ProductKey (FK)
├── ChannelKey (FK)
├── CampaignKey (FK)
├── Quantity
├── OrderAmount
├── Discount
├── ShippingCost
├── Tax
├── TotalAmount
├── Status
└── PaymentMethod

Fact_Web_Analytics (5,000,000 rows)
├── SessionKey (PK)
├── DateKey (FK)
├── CustomerKey (FK)
├── ProductKey (FK)
├── PageViews
├── SessionDuration
├── BounceRate
├── ConversionFlag
└── DeviceType

Dim_Product (10,000 rows)
├── ProductKey (PK)
├── ProductName
├── Category
├── Subcategory
├── Brand
├── Price
├── Cost
└── LaunchDate

Dim_Customer (500,000 rows)
├── CustomerKey (PK)
├── CustomerName
├── Email
├── Segment
├── AcquisitionDate
├── City
├── State
├── Country
├── LifetimeValue
└── LastPurchaseDate

Dim_Marketing (500 rows)
├── CampaignKey (PK)
├── CampaignName
├── Channel
├── StartDate
├── EndDate
├── Budget
└── TargetAudience
```

### Key DAX Measures

```dax
// Sales Metrics
Total Revenue = SUM(Fact_Orders[TotalAmount])
Average Order Value = DIVIDE([Total Revenue], DISTINCTCOUNT(Fact_Orders[OrderKey]))
Revenue per Visitor = DIVIDE([Total Revenue], DISTINCTCOUNT(Fact_Web_Analytics[SessionKey]))

// Conversion Metrics
Conversion Rate = DIVIDE(DISTINCTCOUNT(Fact_Orders[OrderKey]), DISTINCTCOUNT(Fact_Web_Analytics[SessionKey]))
Cart Abandonment Rate = 1 - [Conversion Rate]

// Customer Metrics
Customer Count = DISTINCTCOUNT(Fact_Orders[CustomerKey])
Repeat Customer Rate = DIVIDE(CALCULATE([Customer Count], FILTER(Values(Fact_Orders[CustomerKey]), [Order Count] > 1)), [Customer Count])
Customer Lifetime Value = DIVIDE([Total Revenue], [Customer Count])

// Marketing Metrics
Marketing ROI = DIVIDE([Total Revenue] - [Total Marketing Cost], [Total Marketing Cost])
Cost per Acquisition = DIVIDE([Total Marketing Cost], [New Customer Count])
Campaign Performance = DIVIDE([Campaign Revenue], [Campaign Budget])
```

### Dashboard Layout

```
E-COMMERCE ANALYTICS DASHBOARD
================================

+----------------------------------------------------------+
|  E-COMMERCE ANALYTICS DASHBOARD                          |
|  Period: [Date Range] Channel: [Dropdown]                 |
+----------------------------------------------------------+
|                                                            |
|  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐     |
|  │ REVENUE  │ │ ORDERS   │ │   AOV    │ │CONVERSION│     |
|  │ $2.8M    │ │ 125,430  │ │ $223     │ │  3.2%    │     |
|  │ ▲ +18%   │ │ ▲ +15%   │ │ ▲ +3%    │ │ ▲ +0.5%  │     |
|  └──────────┘ └──────────┘ └──────────┘ └──────────┘     |
|                                                            |
|  ┌─────────────────────────┐ ┌─────────────────────────┐ |
|  │  SALES TREND            │ │  CHANNEL PERFORMANCE    │ |
|  │  (Line Chart)           │ │  (Stacked Bar)          │ |
|  │  - Daily trend          │ │  - Web vs Mobile vs App │ |
|  └─────────────────────────┘ └─────────────────────────┘ |
|                                                            |
|  ┌─────────────────────────┐ ┌─────────────────────────┐ |
|  │  PRODUCT CATEGORIES     │ │  CUSTOMER SEGMENTS      │ |
|  │  (Treemap)              │ │  (Pie Chart)            │ |
|  │  - Revenue by category  │ │  - By lifetime value    │ |
|  └─────────────────────────┘ └─────────────────────────┘ |
|                                                            |
|  ┌──────────────────────────────────────────────────────┐ |
|  │  TOP PRODUCTS BY REVENUE                             │ |
|  │  (Table with sparklines)                             │ |
|  │  Product | Revenue | Orders | Growth | Trend         │ |
|  └──────────────────────────────────────────────────────┘ |
+----------------------------------------------------------+
```

---

## Project 4: Financial Dashboard

### Business Requirement

**Client**: Chief Financial Officer (CFO)

**Objectives**:
- Track revenue, expenses, and profitability
- Monitor budget vs actual performance
- Analyze department-wise financial performance
- Support financial planning and forecasting

### Dataset Design

```
TABLES
=======

Fact_GL_Entries (2,000,000 rows)
├── EntryKey (PK)
├── DateKey (FK)
├── AccountKey (FK)
├── DepartmentKey (FK)
├── CostCenterKey (FK)
├── Debit
├── Credit
├── Balance
└── Description

Dim_Account (500 rows)
├── AccountKey (PK)
├── AccountCode
├── AccountName
├── AccountType (Asset/Liability/Equity/Revenue/Expense)
├── AccountGroup
├── ParentAccountKey
└── IsActive

Dim_Department (30 rows)
├── DepartmentKey (PK)
├── DepartmentName
├── Division
├── CostCenter
└── DepartmentHead

Fact_Budget (10,000 rows)
├── BudgetKey (PK)
├── DateKey (FK)
├── AccountKey (FK)
├── DepartmentKey (FK)
├── BudgetAmount
└── ForecastAmount
```

### Key DAX Measures

```dax
// P&L Metrics
Total Revenue = CALCULATE([Total Balance], Dim_Account[AccountType] = "Revenue")
Total Expenses = CALCULATE([Total Balance], Dim_Account[AccountType] = "Expense")
Net Income = [Total Revenue] - [Total Expenses]
Operating Income = [Net Income] - [Interest Expense] - [Tax Expense]

// Margins
Gross Margin = DIVIDE([Gross Profit], [Total Revenue])
Operating Margin = DIVIDE([Operating Income], [Total Revenue])
Net Margin = DIVIDE([Net Income], [Total Revenue])

// Budget Analysis
Budget Variance = [Total Actual] - [Total Budget]
Budget Variance % = DIVIDE([Budget Variance], [Total Budget])
On Track = IF([Budget Variance %] >= -0.05, "Yes", "No")

// Growth
Revenue Growth YoY = DIVIDE([Total Revenue] - [Revenue PY], [Revenue PY])
Expense Growth YoY = DIVIDE([Total Expenses] - [Expenses PY], [Expenses PY])
```

### Dashboard Layout

```
FINANCIAL DASHBOARD
====================

+----------------------------------------------------------+
|  FINANCIAL PERFORMANCE DASHBOARD                         |
|  Fiscal Year: [FY 2024] Department: [All]                |
+----------------------------------------------------------+
|                                                            |
|  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐     |
|  │ REVENUE  │ │ EXPENSES │ │ NET INC  │ │ MARGIN   │     |
|  │ $52.3M   │ │ $41.2M   │ │ $11.1M   │ │  21.2%   │     |
|  │ ▲ +12%   │ │ ▲ +8%    │ │ ▲ +22%   │ │ ▲ +3.1%  │     |
|  └──────────┘ └──────────┘ └──────────┘ └──────────┘     |
|                                                            |
|  ┌──────────────────────────────────────────────────────┐ |
|  │  MONTHLY P&L TREND                                    │ |
|  │  (Combo Chart: Revenue bars + Expense line + Margin)  │ |
|  └──────────────────────────────────────────────────────┘ |
|                                                            |
|  ┌─────────────────────┐ ┌─────────────────────────────┐ |
|  │  BUDGET vs ACTUAL   │ │  EXPENSE BREAKDOWN          │ |
|  │  (Waterfall Chart)  │ │  (Treemap)                  │ |
|  └─────────────────────┘ └─────────────────────────────┘ |
|                                                            |
|  ┌──────────────────────────────────────────────────────┐ |
|  │  DEPARTMENT P&L SUMMARY                               │ |
|  │  (Matrix with conditional formatting)                 │ |
|  │  Dept | Revenue | Expenses | Income | Margin | Var   │ |
|  └──────────────────────────────────────────────────────┘ |
+----------------------------------------------------------+
```

---

## Project 5: Sales Performance Dashboard

### Business Requirement

**Client**: Sales Director

**Objectives**:
- Track individual and team sales performance
- Monitor pipeline and conversion rates
- Analyze sales by product, region, and rep
- Forecast quarterly sales

### Dataset Design

```
TABLES
=======

Fact_Sales (100,000 rows)
├── SaleKey (PK)
├── DateKey (FK)
├── ProductKey (FK)
├── CustomerKey (FK)
├── SalesRepKey (FK)
├── RegionKey (FK)
├── DealSize
├── Revenue
├── Cost
├── Profit
├── Stage
└── CloseDate

Fact_Pipeline (50,000 rows)
├── PipelineKey (PK)
├── DateKey (FK)
├── ProductKey (FK)
├── CustomerKey (FK)
├── SalesRepKey (FK)
├── ExpectedRevenue
├── Probability
├── Stage
├── CreatedDate
└── ExpectedCloseDate

Dim_SalesRep (100 rows)
├── SalesRepKey (PK)
├── RepName
├── Team
├── Region
├── HireDate
├── Quota
└── Manager

Dim_Product (500 rows)
├── ProductKey (PK)
├── ProductName
├── Category
├── Price
└── Cost
```

### Key DAX Measures

```dax
// Sales Metrics
Total Revenue = SUM(Fact_Sales[Revenue])
Total Profit = SUM(Fact_Sales[Profit])
Profit Margin = DIVIDE([Total Profit], [Total Revenue])
Deal Count = COUNTROWS(Fact_Sales)
Average Deal Size = DIVIDE([Total Revenue], [Deal Count])

// Target
Quota Achievement = DIVIDE([Total Revenue], [Sales Rep Quota])
Team Quota Achievement = DIVIDE([Team Revenue], [Team Quota])

// Pipeline
Pipeline Value = SUM(Fact_Pipeline[ExpectedRevenue])
Weighted Pipeline = SUMX(Fact_Pipeline, Fact_Pipeline[ExpectedRevenue] * Fact_Pipeline[Probability])
Pipeline Coverage = DIVIDE([Pipeline Value], [Remaining Quota])

// Conversion
Win Rate = DIVIDE([Closed Won Deals], [Total Opportunities])
Sales Cycle = AVERAGE(DATEDIFF(Fact_Pipeline[CreatedDate], Fact_Sales[CloseDate], DAY))

// Forecasting
Forecast Accuracy = 1 - ABS([Forecast] - [Actual]) / [Actual]
```

### Dashboard Layout

```
SALES PERFORMANCE DASHBOARD
=============================

+----------------------------------------------------------+
|  SALES PERFORMANCE DASHBOARD                             |
|  Rep: [All] Region: [All] Product: [All]                 |
+----------------------------------------------------------+
|                                                            |
|  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐     |
|  │ REVENUE  │ │   QUOTA  │ │ PIPELINE │ │ WIN RATE │     |
|  │ $4.2M    │ │  105%    │ │ $8.5M    │ │  28%     │     |
|  │ ▲ +15%   │ │  ▲ +5%   │ │ ▲ +22%   │ │  ▲ +3%   │     |
|  └──────────┘ └──────────┘ └──────────┘ └──────────┘     |
|                                                            |
|  ┌─────────────────────────┐ ┌─────────────────────────┐ |
|  │  REVENUE TREND          │ │  REP LEADERBOARD        │ |
|  │  (Combo Chart)          │ │  (Bar Chart)            │ |
|  │  - Actual vs Target     │ │  - Top performers       │ |
|  └─────────────────────────┘ └─────────────────────────┘ |
|                                                            |
|  ┌─────────────────────────┐ ┌─────────────────────────┐ |
|  │  PIPELINE FUNNEL        │ │  REGIONAL PERFORMANCE   │ |
|  │  (Funnel Chart)         │ │  (Map)                  │ |
|  │  - By stage             │ │  - Sales by region      │ |
|  └─────────────────────────┘ └─────────────────────────┘ |
|                                                            |
|  ┌──────────────────────────────────────────────────────┐ |
|  │  TOP DEALS TABLE                                     │ |
|  │  Customer | Product | Amount | Stage | Rep | Close   │ |
|  └──────────────────────────────────────────────────────┘ |
+----------------------------------------------------------+
```

---

## Project Implementation Checklist

### Pre-Development

- [ ] Requirements gathering complete
- [ ] Dataset design approved
- [ ] Data model diagram created
- [ ] DAX measures documented
- [ ] Dashboard wireframe approved

### Development

- [ ] Data imported and transformed
- [ ] Data model created
- [ ] Relationships configured
- [ ] DAX measures implemented
- [ ] Visuals created
- [ ] Formatting applied
- [ ] Filters and slicers added
- [ ] Interactivity tested

### Testing

- [ ] Data accuracy verified
- [ ] Calculations validated
- [ ] Performance tested
- [ ] User acceptance testing
- [ ] Mobile view tested

### Deployment

- [ ] Published to Power BI Service
- [ ] Workspace configured
- [ ] Access permissions set
- [ ] Scheduled refresh configured
- [ ] Documentation complete

---

*Next: Section 9 - Datasets*
