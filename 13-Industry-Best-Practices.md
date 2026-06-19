# SECTION 13: INDUSTRY BEST PRACTICES

## Standards and Guidelines for Professional Work

---

## 13.1 Dashboard Design Standards

### Design Principles

```
DASHBOARD DESIGN PRINCIPLES
==============================

1. CLARITY
   ├── Every element has a purpose
   ├── Labels are clear and concise
   ├── Colors are used meaningfully
   └── Layout guides the eye

2. SIMPLICITY
   ├── Avoid chartjunk
   ├── Limit to 6-8 visuals per page
   ├── Use white space effectively
   └── Focus on key metrics

3. CONSISTENCY
   ├── Use consistent color palette
   ├── Standardize fonts and sizes
   ├── Apply uniform formatting
   └── Maintain layout patterns

4. INTERACTIVITY
   ├── Enable meaningful filtering
   ├── Provide drill-down capability
   ├── Use tooltips for context
   └── Allow user exploration

5. ACCESSIBILITY
   ├── Use colorblind-friendly palettes
   ├── Provide alt text for visuals
   ├── Ensure readable fonts
   └── Support keyboard navigation
```

### Color Palette Guidelines

```
RECOMMENDED COLOR PALETTE
===========================

Primary Colors:
├── #2C3E50 (Dark Blue) - Headers, Primary text
├── #3498DB (Blue) - Primary data, Links
├── #1ABC9C (Teal) - Secondary data
└── #9B59B6 (Purple) - Accent

Status Colors:
├── #27AE60 (Green) - Positive, Success
├── #E74C3C (Red) - Negative, Warning
├── #F39C12 (Orange) - Caution, Medium
└── #34495E (Gray) - Neutral, Disabled

Background Colors:
├── #FFFFFF (White) - Main background
├── #ECF0F1 (Light Gray) - Card background
└── #BDC3C7 (Medium Gray) - Borders, Dividers

Color Usage Rules:
1. Maximum 5-6 colors in one visual
2. Use sequential colors for ordered data
3. Use diverging colors for positive/negative
4. Use categorical colors for distinct groups
5. Ensure sufficient contrast (4.5:1 ratio)
```

### Typography Standards

```
TYPOGRAPHY GUIDELINES
=======================

Fonts:
├── Primary: Segoe UI (Microsoft) or Arial
├── Secondary: Segoe UI Light or Calibri
└── Monospace: Consolas (for code/data)

Sizes:
├── Dashboard Title: 24-28pt
├── Section Headers: 16-20pt
├── KPI Values: 24-36pt
├── KPI Labels: 10-12pt
├── Chart Titles: 12-14pt
├── Axis Labels: 9-10pt
└── Data Labels: 8-10pt

Rules:
1. Maximum 2 font families per dashboard
2. Maintain consistent hierarchy
3. Use bold for emphasis, not caps
4. Ensure readability at display size
5. Avoid decorative fonts
```

### Layout Templates

```
EXECUTIVE SUMMARY LAYOUT
==========================

+----------------------------------------------------------+
|                    HEADER / TITLE                         |
|              [Company Logo] | Date | Filter               |
+----------------------------------------------------------+
|  KPI 1  |  KPI 2  |  KPI 3  |  KPI 4  |  KPI 5         |
+----------------------------------------------------------+
|                        |                                  |
|    PRIMARY CHART       |      SECONDARY CHART             |
|    (Large, Central)    |      (Supporting)                |
|                        |                                  |
+----------------------------------------------------------+
|    CHART 3            |      CHART 4                      |
|    (Detail)           |      (Detail)                     |
+----------------------------------------------------------+
|              FILTERS / SLICERS / NAVIGATION               |
+----------------------------------------------------------+
```

---

## 13.2 Data Modeling Standards

### Naming Conventions

```
NAMING STANDARDS
=================

Tables:
├── Fact tables: Fact_[Name] (e.g., Fact_Sales)
├── Dimension tables: Dim_[Name] (e.g., Dim_Product)
├── Bridge tables: Bridge_[Name] (e.g., Bridge_Product_Tag)
└── Staging tables: Stg_[Name] (e.g., Stg_Raw_Data)

Columns:
├── Primary keys: [Table]Key (e.g., ProductKey)
├── Foreign keys: [ReferencedTable]Key (e.g., CategoryKey)
├── Dates: [Purpose]Date (e.g., OrderDate, ShipDate)
├── Measures: [Metric Name] (e.g., Total Sales)
└── Calculated columns: Descriptive name

Measures:
├── Base measures: [Noun] (e.g., Sales, Quantity)
├── Calculated measures: [Adjective] + [Noun] (e.g., Total Sales)
├── Time intelligence: [Metric] + [Period] (e.g., Sales YTD)
└── Ratios: [Numerator] per [Denominator] (e.g., Sales per Customer)
```

### Relationship Standards

```
RELATIONSHIP GUIDELINES
========================

1. PREFER STAR SCHEMA
   ├── One fact table at center
   ├── Dimension tables radiate outward
   └── Avoid snowflake when possible

2. USE INTEGER KEYS
   ├── Primary keys: Integer (1, 2, 3...)
   ├── Avoid text keys
   └── Use surrogate keys for dimensions

3. SINGLE DIRECTION CROSS-FILTER
   ├── Default to single direction
   ├── Use bidirectional only when necessary
   └Document exceptions

4. ACTIVE vs INACTIVE
   ├── One active relationship per column pair
   ├── Use inactive for role-playing dimensions
   └── Document with USERELATIONSHIP

5. AVOID MANY-TO-MANY
   ├── Use bridge tables
   ├── Document business justification
   └── Test thoroughly
```

### Data Type Standards

```
DATA TYPE GUIDELINES
=====================

Keys:
├── Primary Keys: Integer (Whole Number)
├── Foreign Keys: Integer (Whole Number)
└── Avoid: Text, GUID

Numbers:
├── Quantities: Whole Number
├── Money: Decimal (2 places)
├── Percentages: Decimal (4 places for calculation)
└── IDs: Text (if contains letters)

Text:
├── Names: Text
├── Categories: Text
├── Descriptions: Text
└── Avoid: Storing numbers as text

Dates:
├── Use Date type (not DateTime for dates)
├── Use DateTime for timestamps
└── Ensure consistent format
```

---

## 13.3 DAX Optimization

### Performance Best Practices

```
DAX OPTIMIZATION TECHNIQUES
=============================

1. USE VARIABLES
   ├── Break complex formulas into parts
   ├── Avoids recalculation
   └── Improves readability

   Example:
   Good:
   VAR TotalSales = SUM(Fact_Sales[Amount])
   VAR TotalCost = SUM(Fact_Sales[Cost])
   RETURN TotalSales - TotalCost

   Bad:
   SUM(Fact_Sales[Amount]) - SUM(Fact_Sales[Cost])

2. AVOID CALCULATE IN FILTERS
   ├── Don't use CALCULATE inside FILTER
   ├── Use direct filter arguments instead
   └── Reduces context transitions

3. MINIMIZE ALL FUNCTION
   ├── ALL removes all filters (expensive)
   ├── Use ALLEXCEPT when possible
   └── Be specific about what to remove

4. USE APPROPRIATE ITERATORS
   ├── SUMX for row-level calculations
   ├── AVERAGEX for averages
   ├── Avoid unnecessary iteration
   └── Use aggregation functions when possible

5. REDUCE COLUMN COUNT
   ├── Only import necessary columns
   ├── Remove unused calculated columns
   └── Use measures instead of columns
```

### Common Anti-Patterns

```
DAX ANTI-PATTERNS TO AVOID
=============================

1. NESTED CALCULATE
   Bad:  CALCULATE(CALCULATE([Measure], Filter1), Filter2)
   Good: CALCULATE([Measure], Filter1, Filter2)

2. FILTER WITH LARGE TABLES
   Bad:  FILTER(ALL(Table), condition)
   Good: Use CALCULATE with filter arguments

3. EARLIER FUNCTION
   Bad:  Use EARLIER for row context
   Good: Use VAR/RETURN for clarity

4. SELECTEDVALUE WITHOUT ALTERNATIVE
   Bad:  SELECTEDVALUE(Column)
   Good: SELECTEDVALUE(Column, "Default")

5. DIVIDE WITHOUT ALTERNATIVE
   Bad:  DIVIDE(A, B)
   Good: DIVIDE(A, B, 0)
```

---

## 13.4 Performance Tuning

### Power BI Performance Checklist

```
PERFORMANCE OPTIMIZATION CHECKLIST
====================================

DATA MODEL:
□ Remove unused columns
□ Use appropriate data types
□ Use integer keys for relationships
□ Avoid calculated columns (use measures)
□ Minimize relationship count
□ Use single direction cross-filter

DAX MEASURES:
□ Use variables
□ Avoid CALCULATE in filters
□ Minimize ALL usage
□ Use appropriate functions
□ Test with DAX Studio
□ Document complex calculations

VISUALS:
□ Limit to 6-8 per page
□ Avoid too many filters
□ Use appropriate chart types
□ Minimize conditional formatting
□ Use aggregations
□ Test on different devices

DATA SOURCE:
□ Optimize source queries
□ Use query folding
□ Filter data early
□ Reduce column count
□ Use incremental refresh
□ Consider composite models
```

### Refresh Optimization

```
REFRESH OPTIMIZATION STRATEGIES
=================================

1. INCREMENTAL REFRESH
   ├── Only refresh new/changed data
   ├── Define date parameters
   ├── Configure in Power BI Service
   └── Reduces refresh time significantly

2. QUERY FOLDING
   ├── Ensure transformations fold to source
   ├── Use native query when possible
   └── Test in Power Query Editor

3. PARALLEL PROCESSING
   ├── Enable parallel refresh (Premium)
   ├── Optimize dependency chain
   └── Reduce table dependencies

4. DATA REDUCTION
   ├── Filter early in Power Query
   ├── Remove unnecessary rows/columns
   └── Use aggregation tables
```

---

## 13.5 Documentation Standards

### Documentation Template

```
POWER BI PROJECT DOCUMENTATION
================================

1. PROJECT OVERVIEW
   ├── Business objective
   ├── Key stakeholders
   ├── Success metrics
   └── Timeline

2. DATA DICTIONARY
   ├── Table descriptions
   ├── Column definitions
   ├── Data types
   ├── Source systems
   └── Refresh schedule

3. DATA MODEL
   ├── Entity relationship diagram
   ├── Relationship definitions
   ├── Grain documentation
   └── Special considerations

4. DAX MEASURES
   ├── Measure name
   ├── Formula
   ├── Description
   ├── Business logic
   └── Dependencies

5. REPORT DESIGN
   ├── Page layout
   ├── Visual descriptions
   ├── Filter logic
   └── Navigation

6. SECURITY
   ├── RLS configuration
   ├── Access permissions
   └── Data sensitivity

7. MAINTENANCE
   ├── Refresh procedures
   ├── Troubleshooting guide
   ├── Change log
   └── Support contacts
```

### Code Documentation

```
DAX DOCUMENTATION FORMAT
==========================

// Measure Name: Total Sales
// Description: Calculates sum of all sales amounts
// Business Logic: Includes only completed orders, excludes cancelled
// Dependencies: Fact_Sales[Amount], Fact_Sales[Status]
// Last Updated: 2024-01-15
// Author: Data Analyst

Total Sales = 
CALCULATE(
    SUM(Fact_Sales[Amount]),
    Fact_Sales[Status] = "Completed"
)
```

---

## 13.6 Git Version Control

### Git Best Practices for Power BI

```
VERSION CONTROL WORKFLOW
==========================

1. BRANCHING STRATEGY
   ├── main: Production-ready code
   ├── develop: Development branch
   ├── feature/*: New features
   └── bugfix/*: Bug fixes

2. COMMIT MESSAGES
   ├── Use present tense
   ├── Keep under 72 characters
   ├── Reference issue numbers
   └── Be descriptive

   Example:
   ✓ "Add sales YTD calculation"
   ✓ "Fix date table relationship"
   ✗ "Updated stuff"
   ✗ "Fix"

3. FILE ORGANIZATION
   ├── /reports: Power BI files
   ├── /data: Sample datasets
   ├── /docs: Documentation
   └── /scripts: Helper scripts

4. PULL REQUESTS
   ├── Describe changes
   ├── Include screenshots
   ├── Request review
   └── Test before merge
```

---

*Next: Section 14 - Capstone Project*
