# SECTION 7: DAX COMPLETE GUIDE

## Data Analysis Expressions for Power BI

---

## 7.1 What is DAX

### Overview

DAX (Data Analysis Expressions) is a formula language used in Power BI, SQL Server Analysis Services, and Power Pivot for Excel. It's used to create custom calculations, measures, and calculated columns.

### DAX vs Excel Formulas

| Aspect | Excel Formulas | DAX |
|--------|----------------|-----|
| Context | Cell-based | Table/Filter-based |
| Iteration | Cell by cell | Iterator functions |
| Relationships | Manual VLOOKUP | Automatic via relationships |
| Performance | Limited | Optimized for large data |
| Learning Curve | Easier | Moderate to steep |

### DAX Execution Context

```
DAX EXECUTION CONTEXT
=======================

1. ROW CONTEXT
   └── Current row being evaluated
       Used in: Calculated columns, iterator functions

2. FILTER CONTEXT
   └── Set of filters applied to the data model
       Used in: Measures, CALCULATE

Example:
Row Context: Evaluating row for Product = "Laptop"
Filter Context: Region = "North", Year = 2024

Result: Sales of Laptops in North region in 2024
```

---

## 7.2 Calculated Columns vs Measures

### Calculated Columns

Calculated columns are computed at data load time and stored in the table. They add a new column to your table.

```dax
// Calculated Column
Profit = Fact_Sales[Amount] - Fact_Sales[Cost]

// With Logic
Profit Category = 
IF(
    Fact_Sales[Profit] > 1000, 
    "High", 
    IF(Fact_Sales[Profit] > 500, "Medium", "Low")
)
```

**When to Use**:
- Need to use the value in visuals as a category
- Need to use in row-level calculations
- Value doesn't change based on filters

### Measures

Measures are calculated at query time based on the current filter context. They're dynamic and respond to slicers/filters.

```dax
// Basic Measure
Total Sales = SUM(Fact_Sales[Amount])

// Measure with Logic
High Value Sales = 
CALCULATE(
    [Total Sales],
    Fact_Sales[Amount] > 1000
)

// Complex Measure
Profit Margin = 
DIVIDE(
    SUM(Fact_Sales[Profit]),
    SUM(Fact_Sales[Amount]),
    0
)
```

**When to Use**:
- Need aggregations (SUM, AVERAGE, COUNT)
- Need to respond to filter context
- Need to be used across multiple visuals

### Comparison

| Aspect | Calculated Column | Measure |
|--------|-------------------|---------|
| Storage | Stored in model | Not stored |
| Calculation | At load time | At query time |
| Performance | Slower (uses memory) | Faster |
| Filter Context | No | Yes |
| Use Case | Categories, row-level | Aggregations |

---

## 7.3 Basic DAX Functions

### Aggregation Functions

```dax
// SUM - Add values
Total Sales = SUM(Fact_Sales[Amount])

// AVERAGE - Mean value
Average Order = AVERAGE(Fact_Sales[Amount])

// COUNT - Count rows
Order Count = COUNT(Fact_Sales[OrderID])

// COUNTA - Count non-blank
Customer Count = COUNTA(Fact_Sales[CustomerID])

// DISTINCTCOUNT - Unique values
Unique Customers = DISTINCTCOUNT(Fact_Sales[CustomerID])

// MIN/MAX
Highest Sale = MAX(Fact_Sales[Amount])
Lowest Sale = MIN(Fact_Sales[Amount])
```

### DIVIDE Function

```dax
// Safe division (handles divide by zero)
Profit Margin = 
DIVIDE(
    SUM(Fact_Sales[Profit]),
    SUM(Fact_Sales[Amount]),
    0  // Alternative result if divide by zero
)

// Percentage Calculation
Sales % of Total = 
DIVIDE(
    [Total Sales],
    CALCULATE([Total Sales], ALL(Fact_Sales))
)
```

### Real-Time Example

```dax
// Sales Analytics Measures
Total Revenue = SUM(Fact_Sales[NetAmount])

Total Cost = SUM(Fact_Sales[Cost])

Gross Profit = [Total Revenue] - [Total Cost]

Profit Margin = DIVIDE([Gross Profit], [Total Revenue], 0)

Average Order Value = DIVIDE([Total Revenue], COUNTROWS(Fact_Sales))

Revenue per Customer = DIVIDE([Total Revenue], DISTINCTCOUNT(Fact_Sales[CustomerID]))
```

---

## 7.4 CALCULATE Function

### What is CALCULATE

CALCULATE is the most important function in DAX. It modifies the filter context in which a calculation is evaluated.

### CALCULATE Syntax

```dax
CALCULATE(
    <expression>,
    <filter1>,
    <filter2>,
    ...
)
```

### Basic CALCULATE Examples

```dax
// Filter by single value
North Sales = 
CALCULATE(
    [Total Sales],
    Dim_Store[Region] = "North"
)

// Filter by multiple conditions
North Laptop Sales = 
CALCULATE(
    [Total Sales],
    Dim_Store[Region] = "North",
    Dim_Product[Category] = "Laptops"
)

// Filter with list
Regional Sales = 
CALCULATE(
    [Total Sales],
    Dim_Store[Region] IN {"North", "South"}
)

// Filter with table
Q1 Sales = 
CALCULATE(
    [Total Sales],
    Dim_Date[Quarter] = "Q1"
)
```

### Advanced CALCULATE

```dax
// Remove all filters
Total Sales All Regions = 
CALCULATE(
    [Total Sales],
    ALL(Dim_Store[Region])
)

// Remove all filters except one
Total Sales by Region = 
CALCULATE(
    [Total Sales],
    ALLEXCEPT(Dim_Store, Dim_Store[Region])
)

// Keep only specific filter
Only North Filter = 
CALCULATE(
    [Total Sales],
    REMOVEFILTERS(Dim_Store[Region]),
    Dim_Store[Region] = "North"
)
```

---

## 7.5 FILTER Function

### What is FILTER

FILTER returns a table that represents a subset of another table or expression. It's used inside CALCULATE to define filter conditions.

### FILTER Syntax

```dax
FILTER(<table>, <filterExpression>)
```

### FILTER Examples

```dax
// Filter with condition
High Value Sales = 
CALCULATE(
    [Total Sales],
    FILTER(Fact_Sales, Fact_Sales[Amount] > 1000)
)

// Filter with multiple conditions
Premium Orders = 
CALCULATE(
    [Total Sales],
    FILTER(
        Fact_Sales,
        Fact_Sales[Amount] > 500 && Fact_Sales[Quantity] > 10
    )
)

// Filter with related table
Electronics Sales = 
CALCULATE(
    [Total Sales],
    FILTER(
        Fact_Sales,
        RELATED(Dim_Product[Category]) = "Electronics"
    )
)

// Percentage of filtered total
Top 10 Products Sales = 
CALCULATE(
    [Total Sales],
    TOPN(10, Dim_Product, [Total Sales])
)
```

### FILTER vs Boolean Expression

```dax
// These are equivalent:
Method 1: Boolean Expression
North Sales = 
CALCULATE(
    [Total Sales],
    Dim_Store[Region] = "North"
)

// Method 2: FILTER function
North Sales = 
CALCULATE(
    [Total Sales],
    FILTER(Dim_Store, Dim_Store[Region] = "North")
)

// FILTER is needed for:
// 1. Complex conditions
// 2. Iterator functions
// 3. Related table conditions
```

---

## 7.6 ALL and ALLEXCEPT Functions

### ALL Function

ALL removes all filters from a table or column. It's used for calculations that need to ignore current filters.

```dax
// Percentage of Total (ignoring all filters)
Sales % of Total = 
DIVIDE(
    [Total Sales],
    CALCULATE([Total Sales], ALL(Fact_Sales))
)

// Percentage by Region (ignoring product filter)
Region % = 
DIVIDE(
    [Total Sales],
    CALCULATE([Total Sales], ALL(Dim_Product))
)

// Remove filter from specific column
Total Sales Regardless of Filter = 
CALCULATE(
    [Total Sales],
    ALL(Dim_Store[Region])
)
```

### ALLEXCEPT Function

ALLEXCEPT removes all filters except those specified. It's useful for maintaining some filters while removing others.

```dax
// Sales % of Region total (keeps Region filter, removes others)
Product % of Region = 
DIVIDE(
    [Total Sales],
    CALCULATE(
        [Total Sales],
        ALLEXCEPT(Dim_Store, Dim_Store[Region])
    )
)

// Keep all filters except one
Sales without Product Filter = 
CALCULATE(
    [Total Sales],
    ALLEXCEPT(Fact_Sales, Fact_Sales[Region])
)
```

---

## 7.7 RELATED and RELATEDTABLE Functions

### RELATED Function

RELATED retrieves a value from a related table. It works on the "one" side of a one-to-many relationship.

```dax
// Get product category for each sale (Calculated Column)
Product Category = RELATED(Dim_Product[Category])

// Get store region for each sale
Store Region = RELATED(Dim_Store[Region])

// Use in CALCULATE
Electronics Sales = 
CALCULATE(
    [Total Sales],
    FILTER(Fact_Sales, RELATED(Dim_Product[Category]) = "Electronics")
)
```

### RELATEDTABLE Function

RELATEDTABLE returns a table of related rows. It works on the "many" side of a relationship.

```dax
// Count of sales for each product (Calculated Column)
Product Sales Count = COUNTROWS(RELATEDTABLE(Fact_Sales))

// Total sales for each product (Measure)
Product Total Sales = 
SUMX(
    RELATEDTABLE(Fact_Sales),
    Fact_Sales[Amount]
)

// Check if product has sales
Has Sales = 
IF(
    COUNTROWS(RELATEDTABLE(Fact_Sales)) > 0,
    "Yes",
    "No"
)
```

---

## 7.8 Iterator Functions (SUMX, AVERAGEX, etc.)

### What are Iterator Functions

Iterator functions iterate over a table and evaluate an expression for each row, then return an aggregation. They have an "X" suffix.

### SUMX Example

```dax
// Calculate total profit (Amount - Cost for each row)
Total Profit = 
SUMX(
    Fact_Sales,
    Fact_Sales[Amount] - Fact_Sales[Cost]
)

// Weighted average price
Weighted Avg Price = 
SUMX(
    Fact_Sales,
    Fact_Sales[Quantity] * Fact_Sales[UnitPrice]
) / SUM(Fact_Sales[Quantity])

// Calculate with discount
Total After Discount = 
SUMX(
    Fact_Sales,
    Fact_Sales[Amount] * (1 - Fact_Sales[Discount])
)
```

### AVERAGEX Example

```dax
// Average order value per customer
Avg Order per Customer = 
AVERAGEX(
    VALUES(Dim_Customer[CustomerKey]),
    [Total Sales]
)

// Average daily sales
Avg Daily Sales = 
AVERAGEX(
    VALUES(Dim_Date[Date]),
    [Total Sales]
)
```

### RANKX Example

```dax
// Rank products by sales
Product Rank = 
RANKX(
    ALL(Dim_Product),
    [Total Sales],
    ,
    DESC,
    DENSE
)

// Rank within category
Rank in Category = 
RANKX(
    ALLEXCEPT(Dim_Product, Dim_Product[Category]),
    [Total Sales],
    ,
    DESC,
    DENSE
)
```

### When to Use Iterator Functions

| Scenario | Function | Example |
|----------|----------|---------|
| Row-level calculations | SUMX, AVERAGEX | Profit = Amount - Cost |
| Weighted averages | AVERAGEX | Weighted price |
| Rankings | RANKX | Top 10 products |
| Complex aggregations | MAXX, MINX | Highest sale per customer |

---

## 7.9 Time Intelligence Functions

### Date Table Requirements

For time intelligence to work, you need a proper date table:

```dax
// Create Date Table
Date Table = 
ADDCOLUMNS(
    CALENDARAUTO(),
    "Year", YEAR([Date]),
    "Month", MONTH([Date]),
    "MonthName", FORMAT([Date], "MMMM"),
    "Quarter", "Q" & QUARTER([Date]),
    "DayOfWeek", WEEKDAY([Date], 2),
    "DayName", FORMAT([Date], "dddd"),
    "YearMonth", FORMAT([Date], "YYYY-MM"),
    "IsWeekend", IF(WEEKDAY([Date], 2) > 5, TRUE, FALSE)
)
```

### YTD, QTD, MTD

```dax
// Year-to-Date
Sales YTD = 
TOTALYTD(
    [Total Sales],
    Dim_Date[Date]
)

// Quarter-to-Date
Sales QTD = 
TOTALQTD(
    [Total Sales],
    Dim_Date[Date]
)

// Month-to-Date
Sales MTD = 
TOTALMTD(
    [Total Sales],
    Dim_Date[Date]
)
```

### Period Comparisons

```dax
// Same Period Last Year
Sales SPLY = 
CALCULATE(
    [Total Sales],
    SAMEPERIODLASTYEAR(Dim_Date[Date])
)

// Previous Month
Sales Previous Month = 
CALCULATE(
    [Total Sales],
    PREVIOUSMONTH(Dim_Date[Date])
)

// Previous Quarter
Sales Previous Quarter = 
CALCULATE(
    [Total Sales],
    PREVIOUSQUARTER(Dim_Date[Date])
)
```

### Growth Calculations

```dax
// YoY Growth %
YoY Growth = 
DIVIDE(
    [Total Sales] - [Sales SPLY],
    [Sales SPLY],
    0
)

// MoM Growth %
MoM Growth = 
DIVIDE(
    [Total Sales] - [Sales Previous Month],
    [Sales Previous Month],
    0
)

// Growth with IF
Growth Indicator = 
IF(
    [YoY Growth] > 0,
    "Growing",
    IF([YoY Growth] < 0, "Declining", "Stable")
)
```

### Rolling Calculations

```dax
// Rolling 7 Day Average
Rolling 7D Avg = 
AVERAGEX(
    DATESINPERIOD(
        Dim_Date[Date],
        MAX(Dim_Date[Date]),
        -7,
        DAY
    ),
    [Total Sales]
)

// Rolling 30 Day Total
Rolling 30D Total = 
CALCULATE(
    [Total Sales],
    DATESINPERIOD(
        Dim_Date[Date],
        MAX(Dim_Date[Date]),
        -30,
        DAY
    )
)

// Rolling 12 Month Total
Rolling 12M Total = 
CALCULATE(
    [Total Sales],
    DATESINPERIOD(
        Dim_Date[Date],
        MAX(Dim_Date[Date]),
        -12,
        MONTH
    )
)
```

### Cumulative Calculations

```dax
// Cumulative Sales
Cumulative Sales = 
CALCULATE(
    [Total Sales],
    FILTER(
        ALL(Dim_Date),
        Dim_Date[Date] <= MAX(Dim_Date[Date])
    )
)

// Cumulative % 
Cumulative % = 
DIVIDE(
    [Cumulative Sales],
    CALCULATE([Total Sales], ALL(Dim_Date))
)
```

---

## 7.10 Advanced DAX Patterns

### ABC Analysis (Pareto)

```dax
// Sales Rank
Sales Rank = 
RANKX(
    ALL(Dim_Product),
    [Total Sales],
    ,
    DESC,
    DENSE
)

// Product Count
Product Count = COUNTROWS(Dim_Product)

// Sales % of Total
Sales % = 
DIVIDE(
    [Total Sales],
    CALCULATE([Total Sales], ALL(Dim_Product))
)

// Cumulative %
Cumulative % = 
CALCULATE(
    [Sales %],
    FILTER(
        ALL(Dim_Product),
        [Sales Rank] <= MAX(Dim_Product[Sales Rank])
    )
)

// ABC Category
ABC Category = 
VAR CumPct = [Cumulative %]
RETURN
SWITCH(
    TRUE(),
    CumPct <= 0.8, "A",
    CumPct <= 0.95, "B",
    "C"
)
```

### Dynamic Segmentation

```dax
// Customer Segmentation by Sales
Customer Segment = 
VAR CustomerSales = [Total Sales]
VAR Thresholds = 
    SELECTCOLUMNS(
        {10000, 5000, 1000},
        "Threshold", [Value]
    )
RETURN
SWITCH(
    TRUE(),
    CustomerSales >= 10000, "Platinum",
    CustomerSales >= 5000, "Gold",
    CustomerSales >= 1000, "Silver",
    "Bronze"
)

// RFM Segmentation
Recency Score = 
VAR LastPurchase = MAX(Fact_Sales[Date])
VAR Today = TODAY()
VAR DaysSincePurchase = DATEDIFF(LastPurchase, Today, DAY)
RETURN
SWITCH(
    TRUE(),
    DaysSincePurchase <= 30, 5,
    DaysSincePurchase <= 60, 4,
    DaysSincePurchase <= 90, 3,
    DaysSincePurchase <= 180, 2,
    1
)
```

### Running Total

```dax
// Running Total by Date
Running Total = 
CALCULATE(
    [Total Sales],
    FILTER(
        ALL(Dim_Date),
        Dim_Date[Date] <= MAX(Dim_Date[Date])
    )
)

// Running Total by Category
Running Total by Category = 
CALCULATE(
    [Total Sales],
    FILTER(
        ALL(Dim_Product),
        [Sales Rank] <= MAX(Dim_Product[Sales Rank])
    )
)
```

---

## DAX Function Reference

### Quick Reference Table

| Function | Category | Description |
|----------|----------|-------------|
| SUM | Aggregation | Add values |
| AVERAGE | Aggregation | Calculate mean |
| COUNT | Aggregation | Count rows |
| COUNTA | Aggregation | Count non-blank |
| DISTINCTCOUNT | Aggregation | Count unique values |
| MIN/MAX | Aggregation | Find extremes |
| DIVIDE | Math | Safe division |
| CALCULATE | Filter | Modify filter context |
| FILTER | Filter | Return filtered table |
| ALL | Filter | Remove filters |
| ALLEXCEPT | Filter | Remove filters except |
| RELATED | Lookup | Get related value |
| RELATEDTABLE | Lookup | Get related rows |
| SUMX | Iterator | Sum with expression |
| AVERAGEX | Iterator | Average with expression |
| RANKX | Rank | Rank values |
| TOTALYTD | Time | Year-to-date |
| TOTALQTD | Time | Quarter-to-date |
| TOTALMTD | Time | Month-to-date |
| SAMEPERIODLASTYEAR | Time | Compare to last year |
| DATESINPERIOD | Time | Date range |
| TOPN | Filter | Top N rows |

---

## Interview Questions: DAX

**Q1: What is the difference between CALCULATE and FILTER?**
**A:** CALCULATE modifies the filter context for an expression. FILTER returns a table with rows that meet a condition. CALCULATE is used to apply filters, FILTER defines what those filters are.

**Q2: When would you use SUMX instead of SUM?**
**A:** Use SUMX when you need to evaluate an expression for each row before summing. SUM just adds existing values; SUMX can calculate (e.g., Quantity * Price) for each row first.

**Q3: What is the difference between ALL and ALLEXCEPT?**
**A:** ALL removes all filters from a table or column. ALLEXCEPT removes all filters except those you specify. Use ALL for total calculations, ALLEXCEPT for subtotals.

**Q4: How do you calculate year-over-year growth?**
**A:** Use SAMEPERIODLASTYEAR to get previous year's value, then calculate the difference: DIVIDE([Current Year] - [Previous Year], [Previous Year])

**Q5: What is row context vs filter context?**
**A:** Row context is the current row being evaluated (used in calculated columns and iterators). Filter context is the set of filters applied to the data model (used in measures).

---

*Next: Section 8 - Power BI Dashboard Projects*
