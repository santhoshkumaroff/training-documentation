# SECTION 6: DATA MODELING (VERY IMPORTANT)

## Complete Guide to Data Modeling in Power BI

---

## 6.1 Why Data Modeling Matters

### The Foundation of Analytics

Data modeling is the process of creating a logical structure for your data that enables efficient analysis and reporting. A well-designed data model is the foundation of any successful Power BI implementation.

```
IMPORTANCE OF DATA MODELING
============================

Without Proper Modeling:
├── Slow report performance
├── Incorrect calculations
├── Difficult maintenance
├── User frustration
└── Business distrust

With Proper Modeling:
├── Fast query performance
├── Accurate calculations
├── Easy maintenance
├── User confidence
└── Business value
```

---

## 6.2 Fact Table

### What is a Fact Table

A Fact Table contains the measures (numeric values) and foreign keys that reference dimension tables. It stores the "what happened" in your business.

### Fact Table Characteristics

| Characteristic | Description |
|----------------|-------------|
| Contains measures | Numeric values to analyze |
| Contains foreign keys | References to dimension tables |
| Large row count | Usually the largest table |
| Granular data | Most detailed level of data |
| Additive measures | Can be summed across dimensions |

### Example: Sales Fact Table

```
FACT_SALES (100,000 rows)
===========================

| SaleID | DateKey | ProductKey | StoreKey | CustomerKey | Quantity | Amount | Profit |
|--------|---------|------------|----------|-------------|----------|--------|--------|
| 1 | 20240115 | 101 | 5 | 1001 | 2 | 1600 | 400 |
| 2 | 20240115 | 205 | 5 | 1002 | 5 | 125 | 25 |
| 3 | 20240116 | 101 | 8 | 1003 | 1 | 800 | 200 |
| 4 | 20240116 | 302 | 12 | 1001 | 3 | 450 | 90 |

Columns:
- SaleID: Primary Key (unique identifier)
- DateKey: Foreign Key → Dim_Date
- ProductKey: Foreign Key → Dim_Product
- StoreKey: Foreign Key → Dim_Store
- CustomerKey: Foreign Key → Dim_Customer
- Quantity: Measure (can be summed)
- Amount: Measure (can be summed)
- Profit: Measure (can be summed)
```

### Fact Table Types

| Type | Description | Example |
|------|-------------|---------|
| Transaction Fact | One row per event | Each sale transaction |
| Periodic Snapshot | One row per time period | Daily sales summary |
| Accumulating Snapshot | One row per lifecycle | Order status tracking |
| Factless Fact | Only keys, no measures | Student attendance |

---

## 6.3 Dimension Table

### What is a Dimension Table

A Dimension Table contains descriptive attributes that provide context for facts. It stores the "who, what, where, when" of your business.

### Dimension Table Characteristics

| Characteristic | Description |
|----------------|-------------|
| Contains descriptive attributes | Text, dates, categories |
| Contains primary key | Unique identifier |
| Relatively small | Fewer rows than fact tables |
| Hierarchical data | Levels like Region > City |
| Slowly changing | Attributes change over time |

### Example: Product Dimension Table

```
DIM_PRODUCT (500 rows)
=======================

| ProductKey | ProductName | Category | Subcategory | Brand | CostPrice |
|------------|-------------|----------|-------------|-------|-----------|
| 101 | Laptop Pro 15 | Electronics | Laptops | TechBrand | 600 |
| 102 | Laptop Air 13 | Electronics | Laptops | TechBrand | 500 |
| 201 | Phone X | Electronics | Phones | PhoneCo | 300 |
| 202 | Phone Y | Electronics | Phones | PhoneCo | 250 |
| 301 | Tablet Z | Electronics | Tablets | TabInc | 200 |
| 401 | Office Chair | Furniture | Chairs | FurnCo | 150 |
| 402 | Standing Desk | Furniture | Desks | FurnCo | 300 |

Columns:
- ProductKey: Primary Key (unique identifier)
- ProductName: Descriptive attribute
- Category: Grouping attribute
- Subcategory: Detailed grouping
- Brand: Grouping attribute
- CostPrice: Attribute for calculations
```

### Common Dimension Tables

```
TYPICAL DIMENSION TABLES
=========================

Dim_Date (Date Dimension)
├── DateKey
├── Date
├── Day
├── DayOfWeek
├── Week
├── Month
├── MonthName
├── Quarter
├── Year
├── IsWeekend
├── IsHoliday
└── FiscalYear

Dim_Product
├── ProductKey
├── ProductName
├── Category
├── Subcategory
├── Brand
├── Supplier
└── IsActive

Dim_Customer
├── CustomerKey
├── CustomerName
├── Segment
├── City
├── State
├── Country
├── ZipCode
└── CustomerSince

Dim_Store
├── StoreKey
├── StoreName
├── Region
├── City
├── State
├── Country
├── StoreType
└── OpenDate

Dim_Employee
├── EmployeeKey
├── EmployeeName
├── Department
├── Designation
├── Manager
├── HireDate
└── Location
```

---

## 6.4 Star Schema

### What is Star Schema

Star Schema is a data modeling pattern where a central fact table is surrounded by dimension tables, forming a star shape. It's the most common and recommended pattern for Power BI.

### Star Schema Structure

```
STAR SCHEMA DIAGRAM
====================

                    Dim_Date
                       │
                       │ (1:*)
                       │
Dim_Product ───────── Fact_Sales ───────── Dim_Store
    │                    │                    │
    │ (1:*)              │ (*:1)              │ (1:*)
    │                    │                    │
  Dim_Product          Fact_Sales            Dim_Store
  (500 rows)          (100,000 rows)        (50 rows)

                       │
                       │ (*:1)
                       │
                    Dim_Customer
                    (10,000 rows)

KEY CHARACTERISTICS:
✓ One fact table at the center
✓ Dimension tables radiate outward
✓ Simple, intuitive structure
✓ Optimized for query performance
✓ Easy to understand and maintain
```

### Star Schema Benefits

| Benefit | Description |
|---------|-------------|
| Simplicity | Easy to understand and implement |
| Performance | Fewer joins = faster queries |
| Flexibility | Easy to add new dimensions |
| Scalability | Can handle large data volumes |
| User-friendly | Intuitive for business users |

### Real-World Example: Retail

```
RETAIL STAR SCHEMA
===================

                    Dim_Date
                       │
                       │
Dim_Product ────── Fact_Sales ────── Dim_Store
                       │
                       │
                    Dim_Customer

Fact_Sales Measures:
- Quantity
- UnitPrice
- Discount
- TotalAmount
- Cost
- Profit

Dimension Attributes:
Dim_Date: Month, Quarter, Year, IsWeekend
Dim_Product: Category, Brand, Price
Dim_Store: Region, City, Size
Dim_Customer: Segment, Location, Tenure
```

---

## 6.5 Snowflake Schema

### What is Snowflake Schema

Snowflake Schema is a normalized version of Star Schema where dimension tables are further normalized into sub-dimensions. It reduces data redundancy but adds complexity.

### Snowflake Schema Structure

```
SNOWFLAKE SCHEMA DIAGRAM
==========================

                    Dim_Date
                       │
                       │
Dim_Category ──── Dim_Product ──── Fact_Sales ──── Dim_Store
     │                │                │                │
     │                │                │                │
 Dim_Brand        Dim_Product      Fact_Sales      Dim_Region
                       │                                │
                       │                                │
                    Dim_Supplier                    Dim_Country


SNOWFLAKE vs STAR
==================

STAR SCHEMA:
Dim_Product (500 rows)
├── ProductKey
├── ProductName
├── Category
├── Subcategory
└── Brand

SNOWFLAKE SCHEMA:
Dim_Product (500 rows)
├── ProductKey
├── ProductName
├── CategoryKey (FK)
└── BrandKey (FK)

Dim_Category (50 rows)
├── CategoryKey
├── CategoryName
└── DepartmentKey (FK)

Dim_Brand (100 rows)
├── BrandKey
├── BrandName
└── CountryKey (FK)
```

### Star vs Snowflake Comparison

| Aspect | Star Schema | Snowflake Schema |
|--------|-------------|------------------|
| Complexity | Simple | Complex |
| Performance | Faster | Slower |
| Storage | More redundancy | Less redundancy |
| Maintenance | Easier | Harder |
| Query Writing | Simpler | More complex |
| Recommendation | Power BI | Data warehouses |

### When to Use Each

| Scenario | Recommended |
|----------|-------------|
| Power BI reports | Star Schema |
| Self-service BI | Star Schema |
| Data warehouse | Snowflake |
| Storage optimization | Snowflake |
| Performance critical | Star Schema |
| Simple relationships | Star Schema |

---

## 6.6 Relationship Types

### One-to-Many (1:*) - Most Common

```
ONE-TO-MANY RELATIONSHIP
==========================

Dim_Store (1)                  Fact_Sales (*)
┌─────────────┐               ┌─────────────────────┐
│ StoreKey    │──────────────>│ StoreKey            │
│ StoreName   │               │ SaleID              │
│ Region      │               │ Amount              │
└─────────────┘               └─────────────────────┘

One store can have many sales
Each sale belongs to one store

Examples:
- Dim_Customer (1) ────< Fact_Orders (*)
- Dim_Product (1) ────< Fact_Sales (*)
- Dim_Date (1) ────< Fact_Transactions (*)
```

### One-to-One (1:1) - Rare

```
ONE-TO-ONE RELATIONSHIP
=========================

Employee (1)                  EmployeeDetails (1)
┌─────────────┐              ┌─────────────────┐
│ EmployeeID  │─────────────>│ EmployeeID      │
│ Name        │              │ PassportNumber  │
│ Department  │              │ BloodType       │
└─────────────┘              └─────────────────┘

Each employee has one detail record
Each detail record belongs to one employee

Use case: Vertical partitioning for performance
```

### Many-to-Many (*:*) - Avoid if Possible

```
MANY-TO-MANY RELATIONSHIP
===========================

Fact_Sales (*)              Fact_Inventory (*)
┌─────────────┐            ┌─────────────────┐
│ ProductKey  │>──────────<│ ProductKey      │
│ StoreKey    │            │ WarehouseKey    │
│ Amount      │            │ Quantity        │
└─────────────┘            └─────────────────┘

A product can have many sales AND many inventory records
An inventory record can relate to many sales

SOLUTION: Use bridge table or composite model
```

### Many-to-Many Solutions

```
SOLUTION 1: BRIDGE TABLE
===========================

Fact_Sales (*)         Bridge_Product_Warehouse (*)        Dim_Warehouse (1)
┌────────────┐         ┌──────────────────────────┐         ┌──────────────┐
│ SaleID     │         │ ProductKey               │         │ WarehouseKey │
│ ProductKey │>───────<│ WarehouseKey             │>───────<│ WarehouseName│
│ Amount     │         │ Allocation               │         │ Location     │
└────────────┘         └──────────────────────────┘         └──────────────┘

SOLUTION 2: COMPOSITE MODEL
==============================

Use Import mode for one table, DirectQuery for another
Power BI handles the relationship automatically
```

---

## 6.7 Cardinality

### What is Cardinality

Cardinality defines the uniqueness of values in a relationship. It determines how tables are related and affects filtering behavior.

### Cardinality Options

| Cardinality | Description | Example |
|-------------|-------------|---------|
| One-to-Many (1:*) | One side has unique values | Store to Sales |
| Many-to-One (*:1) | Reverse of one-to-many | Sales to Store |
| One-to-One (1:1) | Both sides have unique values | Employee to Badge |
| Many-to-Many (*:*) | Neither side is unique | Products to Tags |

### How to Determine Cardinality

```
CARDINALITY DECISION TREE
===========================

Question: Does the "one" side have unique values?
│
├── YES
│   │
│   ├── Does the "many" side have unique values?
│   │   │
│   │   ├── YES → One-to-One (1:1)
│   │   │
│   │   └── NO → One-to-Many (1:*)
│   │
│   └── (Or reverse for Many-to-One)
│
└── NO
    │
    └── Many-to-Many (*:*)
        (Consider restructuring data)
```

### Cardinality Best Practices

| Practice | Reason |
|----------|--------|
| Always prefer 1:* | Most efficient for Power BI |
| Avoid *:* when possible | Causes ambiguity in calculations |
| Ensure unique keys | Prevents incorrect aggregations |
| Document exceptions | Explain why *:* is necessary |

---

## 6.8 Cross Filter Direction

### What is Cross Filter Direction

Cross Filter Direction determines how filters propagate between related tables. It affects which tables can filter which other tables.

### Cross Filter Types

```
CROSS FILTER DIRECTION
========================

SINGLE (Both/One)
==================
Filter flows in one direction only

Dim_Store ──────> Fact_Sales
                  (Filters Store data)
                  (Cannot filter Store data)

Use when: Dimension filters fact table

─────────────────────────────────────────

BIDIRECTIONAL (Both)
======================
Filters flow in both directions

Dim_Store <──────> Fact_Sales
                  (Filters Store data)
                  (Store filters back)

Use when: Need to filter dimension from fact
```

### Cross Filter Examples

```
EXAMPLE 1: SINGLE DIRECTION
=============================

Dim_Product ──────> Fact_Sales
                       │
                       v
                    Dim_Date

Filtering Product filters Sales ✓
Filtering Sales does NOT filter Product ✗
Filtering Date filters Sales ✓

─────────────────────────────────────────

EXAMPLE 2: BIDIRECTIONAL
===========================

Dim_Product <──────> Fact_Sales
                       │
                       v
                    Dim_Date

Filtering Product filters Sales ✓
Filtering Sales filters Product ✓ (Bidirectional)
Filtering Date filters Sales ✓
```

### When to Use Each

| Scenario | Direction | Reason |
|----------|-----------|--------|
| Dimension to Fact | Single | Standard pattern |
| Need to filter dimension from slicer on another dimension | Bidirectional | Cross-dimensional filtering |
| Performance critical | Single | Bidirectional can slow queries |
| Complex models | Bidirectional | Enables more flexibility |

### Performance Impact

```
PERFORMANCE COMPARISON
=======================

Single Direction:
├── Query time: 100ms
├── Memory usage: Normal
├── CPU usage: Normal
└── Recommendation: Default choice

Bidirectional:
├── Query time: 150-300ms (+50-200%)
├── Memory usage: Higher
├── CPU usage: Higher
└── Recommendation: Use only when needed
```

---

## 6.9 Active vs Inactive Relationships

### Active Relationship

An Active Relationship is the default relationship used for filtering and calculations. Each column pair can have only one active relationship.

```
ACTIVE RELATIONSHIP
====================

Dim_Date ──────────(Active)──────────> Fact_Sales
   │                                      │
   │                                      │
   └──────(Inactive)──────────────────────┘

When you filter Dim_Date:
- Fact_Sales is filtered ✓
- This is the default behavior
```

### Inactive Relationship

An Inactive Relationship exists but isn't used by default. You can activate it temporarily using the USERELATIONSHIP function.

```
INACTIVE RELATIONSHIP
======================

Dim_Date ────────(Active)────────> Fact_Sales [OrderDate]
   │                                  │
   │                                  │
   └───────(Inactive)────────────────> Fact_Sales [ShipDate]

Default: Filtering Dim_Date filters by OrderDate
With USERELATIONSHIP: Can filter by ShipDate
```

### When to Use Inactive Relationships

| Scenario | Use Case |
|----------|----------|
| Multiple date dimensions | Order Date vs Ship Date vs Due Date |
| Historical analysis | Current vs Previous period |
| Role-playing dimensions | Employee as Manager vs Employee |
| Budget vs Actual | Different time periods |

### USERELATIONSHIP Function

```dax
Sales by Ship Date = 
CALCULATE(
    [Total Sales],
    USERELATIONSHIP(Dim_Date[DateKey], Fact_Sales[ShipDateKey])
)

Sales by Order Date = 
CALCULATE(
    [Total Sales],
    USERELATIONSHIP(Dim_Date[DateKey], Fact_Sales[OrderDateKey])
)
```

---

## 6.10 Data Modeling Best Practices

### Design Principles

```
DATA MODELING BEST PRACTICES
==============================

1. USE STAR SCHEMA
   ├── Central fact table
   ├── Surrounding dimension tables
   └── Avoid snowflake when possible

2. OPTIMIZE FOR PERFORMANCE
   ├── Minimize number of tables
   ├── Reduce column count
   ├── Use appropriate data types
   └── Remove unnecessary columns

3. NAMING CONVENTIONS
   ├── Fact tables: Fact_[Name]
   ├── Dimension tables: Dim_[Name]
   ├── Keys: [Table]Key
   └── Measures: [Metric] (no prefix)

4. DATA TYPES
   ├── Use integer keys for relationships
   ├── Use appropriate date types
   ├── Use decimal for currency
   └── Avoid text keys

5. RELATIONSHIPS
   ├── Prefer single direction
   ├── Avoid many-to-many
   ├── Document exceptions
   └── Test filter behavior
```

### Common Mistakes by Freshers

```
COMMON MISTAKES
================

1. FLAT FILE APPROACH
   ✗ Putting everything in one table
   ✓ Separate facts and dimensions

2. TOO MANY RELATIONSHIPS
   ✗ Connecting every table to every other
   ✓ Star schema with minimal relationships

3. WRONG DATA TYPES
   ✗ Using text for numeric keys
   ✓ Use integer keys

4. MISSING DATE TABLE
   ✗ Using date column directly
   ✓ Create dedicated date dimension

5. BIDIRECTIONAL OVERUSE
   ✗ Making all relationships bidirectional
   ✓ Use single direction, bidirectional only when needed

6. NOT DOCUMENTING
   ✗ No documentation of data model
   ✓ Document all relationships and decisions

7. IGNORING PERFORMANCE
   ✗ Loading all columns from source
   ✓ Only load necessary columns
```

### Model Documentation Template

```
DATA MODEL DOCUMENTATION
==========================

Model Name: Retail Sales Analytics
Created: 2024-01-15
Author: Data Analyst

TABLES:
1. Fact_Sales
   - Grain: One row per transaction
   - Row Count: 100,000
   - Refresh: Daily at 2:00 AM

2. Dim_Date
   - Grain: One row per day
   - Row Count: 3,650 (10 years)
   - Special: Fiscal year starts April

3. Dim_Product
   - Grain: One row per product
   - Row Count: 500
   - Hierarchy: Category > Subcategory > Product

RELATIONSHIPS:
1. Dim_Date[DateKey] → Fact_Sales[DateKey]
   - Type: 1:*
   - Direction: Single
   - Active: Yes

2. Dim_Product[ProductKey] → Fact_Sales[ProductKey]
   - Type: 1:*
   - Direction: Single
   - Active: Yes

MEASURES:
1. Total Sales = SUM(Fact_Sales[Amount])
2. Total Profit = SUM(Fact_Sales[Profit])
3. Profit Margin = DIVIDE([Total Profit],[Total Sales])
```

---

## Interview Questions: Data Modeling

### Conceptual Questions

**Q1: What is the difference between a fact and dimension table?**
**A:** Fact tables contain measures (numeric values) and foreign keys. Dimension tables contain descriptive attributes and primary keys. Facts answer "how much/many" while dimensions answer "who, what, where, when."

**Q2: What is a star schema and why is it preferred in Power BI?**
**A:** Star schema has a central fact table surrounded by dimension tables. It's preferred because it's simple, performs well, and is easy for business users to understand.

**Q3: Explain the difference between one-to-many and many-to-many relationships.**
**A:** One-to-many (1:*) is when one record in Table A relates to multiple records in Table B. Many-to-many (*:*) is when multiple records in Table A relate to multiple records in Table B, which requires special handling.

### Technical Questions

**Q4: What is cross-filter direction and when would you use bidirectional?**
**A:** Cross-filter direction determines how filters propagate between tables. Bidirectional allows filtering in both directions. Use it when you need to filter a dimension table based on a slicer from another dimension (e.g., filtering Products by Region through Sales).

**Q5: What is the difference between active and inactive relationships?**
**A:** Active relationships are used by default for filtering. Inactive relationships exist but aren't used unless activated with USERELATIONSHIP. Use inactive relationships for role-playing dimensions like multiple date columns.

**Q6: How do you handle many-to-many relationships in Power BI?**
**A:** Options include: creating a bridge table, using composite models, or using the TREATAS function. The best approach depends on the specific scenario and performance requirements.

### Scenario Questions

**Q7: You have sales data with Order Date, Ship Date, and Due Date. How do you model this?**
**A:** Create one Dim_Date table with relationships to each date column in Fact_Sales. Make Order Date active and Ship Date/Due Date inactive. Use USERELATIONSHIP in measures to switch between dates.

**Q8: A user wants to see products that have no sales. How do you handle this?**
**A:** This is a "zero sales" scenario. Use DAX with LEFTJOIN or TREATAS to include products with no matching sales records, showing 0 for sales measures.

**Q9: How would you optimize a model with 50 million rows?**
**A:** Consider: aggregation tables for common queries, reducing column count, appropriate data types, removing relationships where possible, and using Import mode with incremental refresh.

---

*Next: Section 7 - DAX Complete Guide*
