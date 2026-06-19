# SECTION 2: COMPLETE 40-DAY ROADMAP

## Day-Wise Learning Plan with Topics, Exercises, and Outcomes

---

## Roadmap Overview

```
40-Day Learning Journey
========================

PHASE 1: EXCEL FOUNDATIONS (Days 1-10)
├── Day 1-2: Excel Interface & Basics
├── Day 3-4: Data Entry & Formatting
├── Day 5-6: Essential Functions
├── Day 7-8: Sorting, Filtering & Validation
├── Day 9-10: Charts & Visualization Basics

PHASE 2: ADVANCED EXCEL (Days 11-20)
├── Day 11-12: Advanced Functions (Lookup)
├── Day 13-14: Pivot Tables
├── Day 15-16: Advanced Charts & Conditional Formatting
├── Day 17-18: Power Query
├── Day 19-20: Dashboard Design & Excel Projects

PHASE 3: POWER BI FUNDAMENTALS (Days 21-30)
├── Day 21-22: Power BI Architecture & Setup
├── Day 23-24: Data Loading & Power Query
├── Day 25-26: Data Modeling Basics
├── Day 27-28: DAX Fundamentals
├── Day 29-30: Basic Visualizations

PHASE 4: ADVANCED POWER BI (Days 31-40)
├── Day 31-32: Advanced DAX
├── Day 33-34: Advanced Data Modeling
├── Day 35-36: Dashboard Projects
├── Day 37-38: Interview Preparation
├── Day 39-40: Capstone Project & Review
```

---

## PHASE 1: EXCEL FOUNDATIONS (Days 1-10)

---

### DAY 1: Excel Interface & Navigation

**Topic**: Introduction to Microsoft Excel

**Concepts Covered**:
- Opening Excel and interface overview
- Ribbon, Quick Access Toolbar, Formula Bar
- Workbook vs Worksheet distinction
- Cell referencing (A1, R1C1)
- Scroll bars, Status bar, Name box
- Keyboard shortcuts for navigation
- Saving formats (.xlsx, .xls, .csv, .pdf)

**Practical Exercise**:
1. Open Excel and identify all interface elements
2. Create a new workbook with 5 worksheets
3. Navigate between worksheets using mouse and keyboard
4. Use keyboard shortcuts: Ctrl+N, Ctrl+S, Ctrl+Z, Ctrl+Y
5. Practice scrolling and selecting ranges

**Assignment**:
- Create a worksheet with your personal information (Name, Address, Phone, Email)
- Add at least 10 rows of sample data
- Save the file in both .xlsx and .csv formats

**Expected Outcome**:
- Confidently navigate Excel interface
- Understand workbook/worksheet relationship
- Use basic keyboard shortcuts

**Interview Questions**:
1. What is the difference between a workbook and a worksheet?
2. What are the different file formats Excel can save to?
3. What is the Name Box used for?

---

### DAY 2: Data Entry & Cell Formatting

**Topic**: Efficient Data Entry and Basic Formatting

**Concepts Covered**:
- Data types in Excel (Text, Number, Date, Currency, Percentage)
- AutoFill and Flash Fill
- Copy, Cut, Paste, Paste Special
- Cell formatting (Font, Alignment, Border, Fill)
- Format Painter usage
- Column width and Row height adjustment
- Inserting and deleting rows/columns

**Practical Exercise**:
1. Enter different data types in columns (names, numbers, dates, currency)
2. Use AutoFill to create sequences (1, 2, 3... and Jan, Feb, Mar...)
3. Apply formatting to create a professional-looking table
4. Use Paste Special to transpose data
5. Adjust column widths to fit content

**Assignment**:
- Create a sample employee database with:
  - Employee ID (auto-generated)
  - Name, Department, Designation
  - Joining Date, Salary
  - Apply professional formatting

**Expected Outcome**:
- Efficient data entry techniques
- Professional cell formatting
- Understanding of data types

**Interview Questions**:
1. What is Flash Fill and how do you use it?
2. What is the difference between Copy and Cut?
3. How do you transpose data in Excel?

---

### DAY 3: Essential Functions - Part 1

**Topic**: Basic Mathematical and Statistical Functions

**Concepts Covered**:
- SUM, SUMIF, SUMIFS
- AVERAGE, AVERAGEIF, AVERAGEIFS
- COUNT, COUNTA, COUNTBLANK
- COUNTIF, COUNTIFS
- MAX, MIN, LARGE, SMALL
- ROUND, ROUNDUP, ROUNDDOWN
- ABS, MOD, POWER

**Practical Exercise**:
1. Create a sales dataset with 50 rows
2. Calculate total sales using SUM
3. Calculate average sales by region using AVERAGEIF
4. Count orders by status using COUNTIF
5. Find top 5 and bottom 5 sales using LARGE/SMALL

**Practice Dataset**:
```
| Order ID | Region | Product | Quantity | Unit Price | Total | Status |
|----------|--------|---------|----------|------------|-------|--------|
| 1001 | North | Laptop | 5 | 800 | 4000 | Completed |
| 1002 | South | Phone | 10 | 500 | 5000 | Pending |
| 1003 | East | Tablet | 8 | 300 | 2400 | Completed |
| ... | ... | ... | ... | ... | ... | ... |
```

**Assignment**:
- Using the practice dataset, calculate:
  1. Total sales for each region
  2. Average quantity sold per product
  3. Count of completed vs pending orders
  4. Highest and lowest order values

**Expected Outcome**:
- Master basic statistical functions
- Apply conditional summing and counting
- Handle different data scenarios

**Interview Questions**:
1. What is the difference between COUNT and COUNTA?
2. When would you use SUMIFS vs SUMIF?
3. How do you count blank cells?

---

### DAY 4: Essential Functions - Part 2

**Topic**: Text and Date Functions

**Concepts Covered**:
- **Text Functions**:
  - LEFT, RIGHT, MID
  - LEN, TRIM, CLEAN
  - UPPER, LOWER, PROPER
  - CONCATENATE, TEXTJOIN
  - FIND, SEARCH, SUBSTITUTE
  - TEXT function for formatting

- **Date Functions**:
  - TODAY, NOW
  - DATE, DATEVALUE
  - YEAR, MONTH, DAY
  - EOMONTH, EDATE
  - DATEDIF
  - WEEKDAY, WEEKNUM

**Practical Exercise**:
1. Extract first name and last name from full name using LEFT/MID/FIND
2. Clean messy data using TRIM and CLEAN
3. Combine first and last names using TEXTJOIN
4. Calculate age from date of birth using DATEDIF
5. Find days between two dates

**Practice Dataset**:
```
| Full Name | Date of Birth | Email | Joining Date |
|-----------|---------------|-------|--------------|
| John Smith | 1990-05-15 | john.smith@email.com | 2023-01-15 |
| Jane Doe | 1985-11-22 | jane.doe@email.com | 2022-06-01 |
| Bob Johnson | 1992-03-08 | bob.j@email.com | 2023-09-10 |
```

**Assignment**:
- Create a function to:
  1. Extract domain from email addresses
  2. Calculate years of service from joining date
  3. Generate employee IDs from names
  4. Convert dates to different formats

**Expected Outcome**:
- Manipulate text data efficiently
- Perform date calculations
- Clean and transform data

**Interview Questions**:
1. What is the difference between FIND and SEARCH?
2. How do you extract the domain from an email address?
3. What function calculates the difference between two dates in months?

---

### DAY 5: Logical Functions

**Topic**: IF, AND, OR, Nested IFs, and Switch

**Concepts Covered**:
- IF function (basic and nested)
- AND function
- OR function
- NOT function
- IFS function (Excel 2019+)
- SWITCH function
- IFERROR, IFNA
- Combining logical functions

**Practical Exercise**:
1. Grade calculation using nested IF
2. Bonus eligibility using AND/OR
3. Error handling with IFERROR
4. Multi-condition grading with IFS
5. Category assignment using SWITCH

**Practice Dataset**:
```
| Student | Score | Grade | Status |
|---------|-------|-------|--------|
| Alice | 85 | ? | ? |
| Bob | 72 | ? | ? |
| Charlie | 91 | ? | ? |
| Diana | 65 | ? | ? |
```

**Assignment**:
- Create formulas to:
  1. Assign grades (A, B, C, D, F) based on score
  2. Determine pass/fail status
  3. Calculate bonus based on performance rating
  4. Handle errors in division operations

**Expected Outcome**:
- Build complex conditional logic
- Handle errors gracefully
- Create dynamic calculations

**Interview Questions**:
1. What is the difference between AND and OR functions?
2. How do you handle errors in Excel formulas?
3. When would you use IFS over nested IF?

---

### DAY 6: Lookup Functions - VLOOKUP & HLOOKUP

**Topic**: Vertical and Horizontal Lookup

**Concepts Covered**:
- VLOOKUP (exact and approximate match)
- HLOOKUP
- Limitations of VLOOKUP/HLOOKUP
- Common errors (#N/A, #REF!)
- Alternative approaches
- Dynamic column reference with MATCH

**Practical Exercise**:
1. Look up employee details by ID using VLOOKUP
2. Find product prices using HLOOKUP
3. Combine VLOOKUP with MATCH for dynamic columns
4. Handle #N/A errors with IFERROR

**Practice Dataset**:
```
Employee Table:
| Emp ID | Name | Department | Salary |
|--------|------|------------|--------|
| E001 | John | IT | 60000 |
| E002 | Jane | HR | 55000 |
| E003 | Bob | Finance | 65000 |

Lookup Table:
| Emp ID | ? Name | ? Department | ? Salary |
|--------|--------|--------------|----------|
| E002 | =VLOOKUP() | =VLOOKUP() | =VLOOKUP() |
```

**Assignment**:
- Create a lookup system that:
  1. Retrieves employee information by ID
  2. Looks up product prices from a catalog
  3. Calculates commission based on sales tier
  4. Handles missing data gracefully

**Expected Outcome**:
- Use VLOOKUP/HLOOKUP effectively
- Understand limitations and alternatives
- Combine with other functions

**Interview Questions**:
1. What are the limitations of VLOOKUP?
2. How do you make VLOOKUP column reference dynamic?
3. What causes #N/A errors in VLOOKUP?

---

### DAY 7: Advanced Lookup - INDEX-MATCH & XLOOKUP

**Topic**: Modern Lookup Techniques

**Concepts Covered**:
- INDEX function
- MATCH function
- INDEX-MATCH combination
- Advantages over VLOOKUP
- XLOOKUP (Excel 365/2021)
- XLOOKUP with multiple criteria
- Two-way lookup with INDEX-MATCH-MATCH

**Practical Exercise**:
1. Replace VLOOKUP with INDEX-MATCH
2. Perform two-way lookup
3. Use XLOOKUP with multiple conditions
4. Handle errors in lookup formulas

**Practice Dataset**:
```
Sales Matrix:
| Product | Q1 | Q2 | Q3 | Q4 |
|---------|-----|-----|-----|-----|
| Laptop | 150 | 180 | 200 | 170 |
| Phone | 300 | 350 | 280 | 320 |
| Tablet | 100 | 120 | 140 | 130 |

Lookup Requirements:
- Find Q2 sales for Phone
- Find which product had highest Q3 sales
- Find all products with sales > 200 in any quarter
```

**Assignment**:
- Build a lookup system that:
  1. Retrieves data from any column position
  2. Performs bidirectional lookups
  3. Handles multiple criteria
  4. Works with dynamic ranges

**Expected Outcome**:
- Master INDEX-MATCH for flexible lookups
- Use XLOOKUP for modern Excel versions
- Handle complex lookup scenarios

**Interview Questions**:
1. What are the advantages of INDEX-MATCH over VLOOKUP?
2. How does XLOOKUP differ from VLOOKUP?
3. How do you perform a two-way lookup?

---

### DAY 8: Sorting, Filtering & Data Validation

**Topic**: Data Organization and Quality Control

**Concepts Covered**:
- Sorting (single and multiple levels)
- Custom sorting orders
- AutoFilter
- Advanced filtering
- Data Validation (dropdown lists, numeric restrictions)
- Custom validation formulas
- Error alerts and input messages
- Removing duplicates

**Practical Exercise**:
1. Sort data by multiple columns
2. Create custom sort orders (High, Medium, Low)
3. Apply AutoFilter and filter by multiple criteria
4. Create dropdown lists for data entry
5. Set up validation rules for numeric inputs

**Practice Dataset**:
```
Customer Database:
| Customer ID | Name | Region | Priority | Status | Rating |
|-------------|------|--------|----------|--------|--------|
| C001 | ABC Corp | North | High | Active | 4.5 |
| C002 | XYZ Ltd | South | Medium | Inactive | 3.2 |
| C003 | PQR Inc | East | Low | Active | 4.8 |
```

**Assignment**:
- Create a data entry form with:
  1. Dropdown for Region selection
  2. Numeric validation for Rating (1-5)
  3. Date validation for Joining Date
  4. Remove duplicate entries
  5. Filter and sort by different criteria

**Expected Outcome**:
- Organize data efficiently
- Ensure data quality through validation
- Filter and sort data for analysis

**Interview Questions**:
1. What is the difference between Sort and Filter?
2. How do you create a dependent dropdown list?
3. How do you remove duplicates in Excel?

---

### DAY 9: Conditional Formatting

**Topic**: Visual Data Analysis with Conditional Formatting

**Concepts Covered**:
- Highlight Cell Rules
- Top/Bottom Rules
- Data Bars
- Color Scales
- Icon Sets
- Formula-based conditional formatting
- Managing rules (order, precedence)
- Custom formatting rules

**Practical Exercise**:
1. Highlight cells above/below average
2. Apply color scales to show performance trends
3. Use data bars for visual comparison
4. Create custom rules using formulas
5. Layer multiple formatting rules

**Practice Dataset**:
```
Performance Dashboard:
| Employee | Sales | Target | Achievement | Status |
|----------|-------|--------|-------------|--------|
| John | 85000 | 80000 | ? | ? |
| Jane | 72000 | 75000 | ? | ? |
| Bob | 95000 | 90000 | ? | ? |
| Diana | 68000 | 70000 | ? | ? |
```

**Assignment**:
- Create visual indicators for:
  1. Sales above target (green)
  2. Sales below target (red)
  3. Top 10% performers (gold)
  4. Achievement percentage with data bars
  5. Monthly trend with color scales

**Expected Outcome**:
- Create visually informative spreadsheets
- Apply conditional formatting for quick insights
- Manage multiple formatting rules

**Interview Questions**:
1. What types of conditional formatting are available?
2. How do you prioritize multiple conditional formatting rules?
3. How do you use formulas in conditional formatting?

---

### DAY 10: Charts & Visualization Basics

**Topic**: Creating Effective Charts in Excel

**Concepts Covered**:
- Chart types and when to use them
- Column/Bar charts
- Line charts
- Pie/Donut charts
- Scatter/Bubble charts
- Chart formatting and design
- Trendlines
- Sparklines
- Chart best practices

**Practical Exercise**:
1. Create a column chart for sales comparison
2. Create a line chart for trend analysis
3. Create a pie chart for composition analysis
4. Add trendlines for forecasting
5. Create sparklines for inline visualization

**Practice Dataset**:
```
Monthly Sales Data:
| Month | Sales | Target | Profit | Orders |
|-------|-------|--------|--------|--------|
| Jan | 120000 | 115000 | 35000 | 450 |
| Feb | 135000 | 125000 | 42000 | 520 |
| Mar | 142000 | 130000 | 45000 | 490 |
| ... | ... | ... | ... | ... |
```

**Assignment**:
- Create a complete visualization dashboard with:
  1. Sales trend line chart
  2. Regional performance column chart
  3. Product mix pie chart
  4. KPI sparklines
  5. Formatted and labeled properly

**Expected Outcome**:
- Choose appropriate chart types
- Create professional visualizations
- Format charts for presentation

**Interview Questions**:
1. When would you use a line chart vs a column chart?
2. How do you add a trendline to a chart?
3. What are sparklines and when would you use them?

---

## PHASE 2: ADVANCED EXCEL (Days 11-20)

---

### DAY 11: Pivot Tables - Part 1

**Topic**: Introduction to Pivot Tables

**Concepts Covered**:
- Creating Pivot Tables
- Pivot Table fields (Rows, Columns, Values, Filters)
- Summarizing data (Sum, Count, Average, etc.)
- Grouping data (dates, numbers)
- Calculated fields
- Refreshing data
- Pivot Table layouts

**Practical Exercise**:
1. Create a Pivot Table from sales data
2. Analyze sales by region and product
3. Group dates by month/quarter
4. Add calculated fields for profit margin
5. Apply different layouts (Compact, Outline, Tabular)

**Practice Dataset**:
```
Transaction Data (100 rows):
| Transaction ID | Date | Region | Product | Category | Quantity | Unit Price | Total |
|----------------|------|--------|---------|----------|----------|------------|-------|
| T001 | 2024-01-15 | North | Laptop | Electronics | 2 | 800 | 1600 |
| T002 | 2024-01-16 | South | Shirt | Clothing | 5 | 30 | 150 |
| ... | ... | ... | ... | ... | ... | ... | ... |
```

**Assignment**:
- Create Pivot Tables to:
  1. Summarize total sales by region
  2. Show product performance by category
  3. Analyze monthly sales trends
  4. Create a cross-tabulation of Region vs Product
  5. Add calculated fields for metrics

**Expected Outcome**:
- Create and configure Pivot Tables
- Summarize large datasets quickly
- Apply grouping and calculated fields

**Interview Questions**:
1. What are the four areas of a Pivot Table?
2. How do you refresh a Pivot Table?
3. What is a calculated field?

---

### DAY 12: Pivot Tables - Part 2

**Topic**: Advanced Pivot Table Techniques

**Concepts Covered**:
- Slicers and Timelines
- Pivot Charts
- Value Field Settings
- Show Values As (% of Total, Running Total, etc.)
- Multiple consolidation ranges
- GetPivotData function
- Pivot Table best practices

**Practical Exercise**:
1. Add slicers for interactive filtering
2. Create a Timeline for date filtering
3. Show values as percentage of total
4. Create a Pivot Chart from Pivot Table
5. Use GetPivotData for dynamic references

**Assignment**:
- Build an interactive report with:
  1. Slicers for Region and Product
  2. Timeline for date selection
  3. Multiple value summarizations
  4. Pivot Chart visualization
  5. Formatted for presentation

**Expected Outcome**:
- Create interactive reports
- Use slicers and timelines
- Apply advanced value calculations

**Interview Questions**:
1. What is the difference between a slicer and a filter?
2. How do you create a running total in a Pivot Table?
3. What is GetPivotData and when would you use it?

---

### DAY 13: Advanced Charts & Dynamic Visualizations

**Topic**: Professional Charting Techniques

**Concepts Covered**:
- Combination charts
- Dynamic chart titles
- Interactive charts with Form Controls
- Waterfall charts
- Funnel charts
- Sunburst charts
- Map charts
- Advanced formatting techniques

**Practical Exercise**:
1. Create a combination chart (column + line)
2. Add form controls for interactivity
3. Create a waterfall chart for variance analysis
4. Build a dynamic chart with form controls
5. Design a professional chart template

**Assignment**:
- Create a dashboard with:
  1. Multiple chart types
  2. Interactive elements
  3. Professional formatting
  4. Dynamic titles and labels
  5. Consistent design theme

**Expected Outcome**:
- Create advanced chart types
- Build interactive visualizations
- Design professional-looking charts

**Interview Questions**:
1. When would you use a waterfall chart?
2. How do you create a dynamic chart title?
3. What are Form Controls and how are they used?

---

### DAY 14: Power Query - Part 1

**Topic**: Introduction to Power Query

**Concepts Covered**:
- What is Power Query
- Getting data from different sources
- Power Query Editor interface
- Basic transformations
- Filtering rows
- Selecting columns
- Changing data types
- Splitting columns
- Merging queries

**Practical Exercise**:
1. Import data from CSV file
2. Clean and transform the data
3. Split full name into first and last name
4. Filter and sort data
5. Merge two tables

**Practice Dataset**:
```
Source Files:
1. customers.csv - Customer information
2. orders.csv - Transaction data
3. products.csv - Product catalog
```

**Assignment**:
- Import and transform data to:
  1. Clean customer names and addresses
  2. Merge orders with customer details
  3. Calculate derived columns
  4. Filter for specific criteria
  5. Export to Excel table

**Expected Outcome**:
- Import data from various sources
- Perform basic data transformations
- Merge and append queries

**Interview Questions**:
1. What is Power Query and why is it important?
2. What is the difference between Merge and Append?
3. How do you refresh Power Query data?

---

### DAY 15: Power Query - Part 2

**Topic**: Advanced Power Query Transformations

**Concepts Covered**:
- Unpivoting and pivoting columns
- Grouping and aggregating
- Custom columns with M language
- Error handling
- Parameter queries
- Query folding
- Performance optimization
- Loading to Data Model

**Practical Exercise**:
1. Unpivot sales data for analysis
2. Create custom columns with calculations
3. Group data and perform aggregations
4. Handle errors in data transformation
5. Load data to Data Model

**Assignment**:
- Transform complex data to:
  1. Unpivot monthly columns to rows
  2. Calculate profit margins
  3. Group by category and summarize
  4. Handle missing and error values
  5. Optimize query performance

**Expected Outcome**:
- Handle complex transformations
- Write basic M language
- Optimize query performance

**Interview Questions**:
1. What is unpivoting and when would you use it?
2. What is query folding?
3. How do you handle errors in Power Query?

---

### DAY 16: Dashboard Design Principles

**Topic**: Creating Effective Dashboards

**Concepts Covered**:
- Dashboard design principles
- Layout and arrangement
- Color theory and palettes
- Chart selection guidelines
- KPI design
- Interactive elements
- Mobile responsiveness
- Common design mistakes

**Practical Exercise**:
1. Design a dashboard wireframe
2. Select appropriate chart types
3. Apply consistent color scheme
4. Add interactive elements
5. Test on different screen sizes

**Dashboard Layout Template**:
```
+--------------------------------------------------+
|                   TITLE / LOGO                    |
+--------------------------------------------------+
|  KPI 1  |  KPI 2  |  KPI 3  |  KPI 4  |  KPI 5  |
+--------------------------------------------------+
|                        |                          |
|    CHART 1             |      CHART 2             |
|                        |                          |
+--------------------------------------------------+
|                        |                          |
|    CHART 3             |      CHART 4             |
|                        |                          |
+--------------------------------------------------+
|                   FILTERS / SLICERS               |
+--------------------------------------------------+
```

**Assignment**:
- Design a dashboard for:
  1. Sales performance monitoring
  2. Employee KPI tracking
  3. Financial reporting
  4. Marketing analytics
  5. Operations monitoring

**Expected Outcome**:
- Apply dashboard design principles
- Create visually appealing layouts
- Design for different audiences

**Interview Questions**:
1. What are the key principles of dashboard design?
2. How do you choose the right chart type?
3. What are common dashboard design mistakes?

---

### DAY 17: Excel Project 1 - Sales Dashboard

**Topic**: Building a Complete Sales Dashboard

**Concepts Covered**:
- Project planning and requirements
- Data preparation and cleaning
- Pivot Table analysis
- Chart creation and formatting
- Dashboard assembly
- Interactivity implementation
- Testing and validation

**Project Requirements**:
- **Business Problem**: Sales manager needs a dashboard to monitor regional performance
- **Data**: 12 months of sales data with 500+ transactions
- **KPIs**: Total Revenue, Total Orders, Average Order Value, Top Products
- **Visuals**: Regional map, Monthly trend, Product mix, Top performers

**Step-by-Step Solution**:
1. Import and clean data using Power Query
2. Create summary tables
3. Build Pivot Tables for analysis
4. Create charts for each metric
5. Assemble dashboard layout
6. Add slicers for interactivity
7. Format and test

**Assignment**:
- Complete the sales dashboard with:
  1. All required KPIs
  2. Interactive filters
  3. Professional formatting
  4. Documentation

**Expected Outcome**:
- Build a complete Excel dashboard
- Apply all learned techniques
- Deliver a professional product

---

### DAY 18: Excel Project 2 - HR Dashboard

**Topic**: Building an HR Analytics Dashboard

**Project Requirements**:
- **Business Problem**: HR needs to track employee metrics
- **Data**: Employee database with 100+ records
- **KPIs**: Headcount, Attrition Rate, Average Salary, Tenure
- **Visuals**: Department distribution, Salary trends, Attrition analysis

**Step-by-Step Solution**:
1. Prepare employee data
2. Calculate HR metrics
3. Create demographic charts
4. Build attrition analysis
5. Design executive summary

**Assignment**:
- Complete the HR dashboard with all metrics and visuals

---

### DAY 19: Excel Project 3 - Finance Dashboard

**Topic**: Building a Financial Reporting Dashboard

**Project Requirements**:
- **Business Problem**: Finance team needs monthly reporting
- **Data**: Revenue, expenses, and budget data
- **KPIs**: Revenue, Expenses, Net Profit, Budget Variance
- **Visuals**: P&L summary, Budget vs Actual, Trend analysis

**Step-by-Step Solution**:
1. Import financial data
2. Calculate financial metrics
3. Create variance analysis
4. Build trend charts
5. Design executive report

**Assignment**:
- Complete the finance dashboard with all requirements

---

### DAY 20: Excel Review & Assessment

**Topic**: Comprehensive Review and Assessment

**Concepts Covered**:
- Review of all Excel topics
- Common mistakes and solutions
- Best practices recap
- Performance optimization
- Assessment preparation

**Assessment Components**:
1. **Practical Test** (60 minutes):
   - Data cleaning task
   - Function writing task
   - Pivot Table creation
   - Chart building

2. **Project Review** (30 minutes):
   - Present completed projects
   - Answer questions
   - Demonstrate techniques

**Assignment**:
- Complete self-assessment checklist
- Review and revise projects
- Prepare for Power BI phase

**Expected Outcome**:
- Demonstrate Excel proficiency
- Receive feedback on projects
- Prepare for next phase

---

## PHASE 3: POWER BI FUNDAMENTALS (Days 21-30)

---

### DAY 21: Introduction to Power BI

**Topic**: Power BI Overview and Setup

**Concepts Covered**:
- What is Power BI
- Power BI ecosystem (Desktop, Service, Mobile)
- Power BI Desktop interface
- Installing Power BI Desktop
- Navigating the interface
- Workspaces and Visualizations pane
- Power BI file types (.pbix, .pbit)

**Practical Exercise**:
1. Install Power BI Desktop
2. Explore the interface
3. Create a new report
4. Connect to sample data
5. Create a basic visual

**Assignment**:
- Set up Power BI environment
- Connect to a sample dataset
- Create your first visualization

**Expected Outcome**:
- Understand Power BI architecture
- Navigate Power BI Desktop
- Create basic visualizations

**Interview Questions**:
1. What is Power BI and how does it differ from Excel?
2. What are the components of Power BI?
3. What is a .pbix file?

---

### DAY 22: Data Sources & Connections

**Topic**: Connecting to Various Data Sources

**Concepts Covered**:
- File sources (Excel, CSV, JSON, XML)
- Database sources (SQL Server, Oracle, MySQL)
- Web sources (Web API, SharePoint)
- Cloud sources (Azure, Google Analytics)
- DirectQuery vs Import mode
- Connection properties
- Parameters for dynamic connections

**Practical Exercise**:
1. Connect to Excel file
2. Connect to CSV file
3. Connect to SQL Server database
4. Configure import properties
5. Create a parameter for file path

**Practice Dataset**:
```
Data Sources to Connect:
1. Sales_Data.xlsx - Excel workbook
2. customer_data.csv - CSV file
3. product_database - SQL Server
```

**Assignment**:
- Connect to multiple data sources and:
  1. Import data from Excel
  2. Import data from CSV
  3. Configure refresh settings
  4. Create a parameter
  5. Document connection details

**Expected Outcome**:
- Connect to various data sources
- Understand import vs DirectQuery
- Configure connection properties

**Interview Questions**:
1. What is the difference between Import and DirectQuery?
2. What data sources can Power BI connect to?
3. What are parameters in Power BI?

---

### DAY 23: Power Query in Power BI - Part 1

**Topic**: Data Transformation Fundamentals

**Concepts Covered**:
- Power Query Editor in Power BI
- Data type detection and conversion
- Column operations (split, merge, add)
- Row operations (filter, remove, sort)
- Grouping and aggregation
- Merging queries (join types)
- Appending queries
- Error handling

**Practical Exercise**:
1. Open Power Query Editor
2. Transform sales data
3. Split columns
4. Merge with lookup table
5. Append multiple files

**Assignment**:
- Transform raw data to:
  1. Clean and standardize columns
  2. Merge related tables
  3. Append monthly data files
  4. Create calculated columns
  5. Load to data model

**Expected Outcome**:
- Transform data using Power Query
- Apply various join types
- Prepare data for modeling

**Interview Questions**:
1. What types of joins are available in Power Query?
2. How do you handle errors in Power Query?
3. What is the difference between Merge and Append?

---

### DAY 24: Power Query in Power BI - Part 2

**Topic**: Advanced Transformations and M Language

**Concepts Covered**:
- Advanced transformations
- Unpivoting and pivoting
- Custom functions
- Parameterized queries
- M language basics
- Query dependencies
- Performance considerations
- Best practices

**Practical Exercise**:
1. Unpivot sales data
2. Create custom transformations
3. Write M language functions
4. Optimize query performance
5. Document query steps

**Assignment**:
- Create advanced transformations to:
  1. Reshape data structure
  2. Create custom calculations
  3. Handle complex data scenarios
  4. Optimize for performance
  5. Document all steps

**Expected Outcome**:
- Write M language code
- Perform complex transformations
- Optimize query performance

---

### DAY 25: Data Modeling - Part 1

**Topic**: Introduction to Data Modeling

**Concepts Covered**:
- What is data modeling
- Why data modeling matters
- Fact tables vs Dimension tables
- Star Schema concept
- Snowflake Schema concept
- Table relationships
- Relationship properties

**Conceptual Diagram**:
```
STAR SCHEMA EXAMPLE
====================

                    Dim_Date
                       |
                       |
Dim_Product --- Fact_Sales --- Dim_Store
                       |
                       |
                    Dim_Customer

Fact_Sales (Center):
- Sale_ID
- Date_Key
- Product_Key
- Store_Key
- Customer_Key
- Quantity
- Amount
- Profit

Dim_Product (Dimension):
- Product_Key
- Product_Name
- Category
- Subcategory
- Brand

Dim_Store (Dimension):
- Store_Key
- Store_Name
- Region
- City
- State
```

**Practical Exercise**:
1. Identify fact and dimension tables
2. Create relationships between tables
3. Set up a star schema
4. Configure relationship properties
5. Test relationships

**Assignment**:
- Design a data model for:
  1. Sales data with product and store dimensions
  2. Employee data with department dimension
  3. Customer data with geographic dimension

**Expected Outcome**:
- Understand data modeling concepts
- Identify fact and dimension tables
- Create basic relationships

**Interview Questions**:
1. What is the difference between a fact and dimension table?
2. What is a star schema?
3. Why is data modeling important?

---

### DAY 26: Data Modeling - Part 2

**Topic**: Advanced Relationships and Cardinality

**Concepts Covered**:
- Relationship types (1:1, 1:*, *:*)
- Cardinality options
- Cross-filter direction
- Active vs Inactive relationships
- Relationship behavior
- Composite models
- Best practices

**Relationship Diagram**:
```
RELATIONSHIP TYPES
==================

One-to-Many (1:*):
DimCustomer (1) ----< FactSales (*)
  CustomerKey         CustomerKey
  - One customer has many sales

Many-to-One (*:1):
FactSales (*) >---- DimProduct (1)
  ProductKey         ProductKey
  - Many sales reference one product

Many-to-Many (*:*):
FactSales (*) >----< FactInventory (*)
  - Requires bridge table or special handling
```

**Practical Exercise**:
1. Create one-to-many relationships
2. Configure cross-filter direction
3. Set up inactive relationships
4. Use USERELATIONSHIP function
5. Test relationship behavior

**Assignment**:
- Configure a data model with:
  1. Multiple one-to-many relationships
  2. Bidirectional cross-filtering
  3. Inactive relationships for specific analysis
  4. Documentation of all relationships

**Expected Outcome**:
- Configure relationship properties
- Handle complex relationship scenarios
- Apply best practices

---

### DAY 27: DAX Fundamentals - Part 1

**Topic**: Introduction to DAX

**Concepts Covered**:
- What is DAX
- Calculated Columns vs Measures
- DAX syntax basics
- Aggregation functions (SUM, AVERAGE, COUNT)
- DISTINCTCOUNT
- Basic CALCULATE
- FILTER function
- Variable declarations (VAR/RETURN)

**DAX Examples**:
```dax
// Basic Aggregation
Total Sales = SUM(Sales[Amount])

// Average
Average Order = AVERAGE(Sales[Amount])

// Count
Order Count = COUNT(Sales[OrderID])

// Distinct Count
Unique Customers = DISTINCTCOUNT(Sales[CustomerID])

// Calculated Column with Logic
Profit = Sales[Amount] - Sales[Cost]

// Measure with Filter
High Value Sales = 
CALCULATE(
    SUM(Sales[Amount]),
    Sales[Amount] > 1000
)
```

**Practical Exercise**:
1. Create basic aggregation measures
2. Add calculated columns
3. Use FILTER in measures
4. Declare variables
5. Test calculations

**Assignment**:
- Create DAX measures for:
  1. Total Revenue
  2. Total Cost
  3. Profit
  4. Order Count
  5. Average Order Value

**Expected Outcome**:
- Write basic DAX expressions
- Create measures and calculated columns
- Understand DAX syntax

**Interview Questions**:
1. What is the difference between a measure and a calculated column?
2. What is CALCULATE in DAX?
3. How do you declare variables in DAX?

---

### DAY 28: DAX Fundamentals - Part 2

**Topic**: Intermediate DAX Functions

**Concepts Covered**:
- CALCULATE with multiple filters
- ALL function
- ALLEXCEPT
- RELATED
- RELATEDTABLE
- EARLIER (for calculated columns)
- Iterators (SUMX, AVERAGEX)
- Basic time intelligence

**DAX Examples**:
```dax
// CALCULATE with multiple filters
Regional Sales = 
CALCULATE(
    SUM(Sales[Amount]),
    Sales[Region] = "North",
    Sales[Status] = "Completed"
)

// ALL - Remove filters
Total Sales All Regions = 
CALCULATE(
    SUM(Sales[Amount]),
    ALL(Sales[Region])
)

// Percentage of Total
Sales % of Total = 
DIVIDE(
    SUM(Sales[Amount]),
    CALCULATE(SUM(Sales[Amount]), ALL(Sales))
)

// RELATED - Get related value
Product Category = 
RELATED(Products[Category])

// RELATEDTABLE - Get related rows
Product Sales Count = 
COUNTROWS(RELATEDTABLE(Sales))

// SUMX - Iterator
Total Profit = 
SUMX(
    Sales,
    Sales[Amount] - Sales[Cost]
)
```

**Practical Exercise**:
1. Create percentage of total measures
2. Use ALL to ignore filters
3. Create ranking measures
4. Use RELATED for cross-table calculations
5. Build iterator measures

**Assignment**:
- Create advanced measures for:
  1. Percentage of total by region
  2. Cumulative sales
  3. Running average
  4. Year-over-year comparison
  5. Rank by sales

**Expected Outcome**:
- Use CALCULATE with complex filters
- Apply iterator functions
- Create percentage calculations

---

### DAY 29: Basic Visualizations in Power BI

**Topic**: Creating Effective Visuals

**Concepts Covered**:
- Bar and Column charts
- Line and Area charts
- Pie and Donut charts
- Card visuals
- Table and Matrix visuals
- Slicers and Filters
- Map visuals
- Formatting options

**Visual Selection Guide**:
```
VISUAL SELECTION MATRIX
========================

Comparison:
  Few categories  → Bar Chart
  Many categories → Column Chart
  Over time       → Line Chart

Composition:
  Static          → Pie/Donut
  Over time       → Stacked Bar
  Part-to-whole   → Treemap

Distribution:
  Single variable → Histogram
  Two variables   → Scatter
  Geographic      → Map

KPIs:
  Single number   → Card
  Trend + Target  → Gauge
  Multiple KPIs   → Multi-Card

Details:
  Raw data        → Table
  Aggregated data → Matrix
```

**Practical Exercise**:
1. Create a bar chart for regional comparison
2. Add a line chart for trends
3. Build a card visual for KPIs
4. Create a slicer for filtering
5. Format all visuals consistently

**Assignment**:
- Create a report with:
  1. 5 different visual types
  2. Consistent formatting
  3. Interactive slicers
  4. Tooltips
  5. Custom titles

**Expected Outcome**:
- Choose appropriate visualizations
- Format visuals professionally
- Create interactive reports

**Interview Questions**:
1. When would you use a bar chart vs a column chart?
2. What is the difference between a slicer and a filter?
3. How do you format visuals in Power BI?

---

### DAY 30: Power BI Review & Assessment

**Topic**: Power BI Fundamentals Review

**Concepts Covered**:
- Review of Power BI fundamentals
- Common issues and solutions
- Performance basics
- Assessment preparation

**Assessment Components**:
1. **Practical Test** (60 minutes):
   - Connect to data source
   - Transform data
   - Create data model
   - Build basic report

2. **Q&A Session** (30 minutes):
   - Concept review
   - Interview questions
   - Best practices

**Assignment**:
- Complete self-assessment
- Review and revise work
- Prepare for advanced topics

**Expected Outcome**:
- Demonstrate Power BI proficiency
- Receive feedback
- Prepare for advanced phase

---

## PHASE 4: ADVANCED POWER BI (Days 31-40)

---

### DAY 31: Advanced DAX - Time Intelligence

**Topic**: Time Intelligence Functions

**Concepts Covered**:
- Date table requirements
- Year-to-Date (YTD)
- Quarter-to-Date (QTD)
- Month-to-Date (MTD)
- Same Period Last Year
- Date comparisons
- Rolling calculations
- Custom time periods

**DAX Examples**:
```dax
// YTD
Sales YTD = 
TOTALYTD(
    SUM(Sales[Amount]),
    Dates[Date]
)

// MTD
Sales MTD = 
TOTALMTD(
    SUM(Sales[Amount]),
    Dates[Date]
)

// Same Period Last Year
Sales SPLY = 
CALCULATE(
    SUM(Sales[Amount]),
    SAMEPERIODLASTYEAR(Dates[Date])
)

// YoY Growth %
YoY Growth = 
DIVIDE(
    [Sales SPLY] - [Sales Current],
    [Sales SPLY]
)

// Rolling 3 Month Average
Rolling 3M Avg = 
AVERAGEX(
    DATESINPERIOD(
        Dates[Date],
        MAX(Dates[Date]),
        -3,
        MONTH
    ),
    [Total Sales]
)
```

**Practical Exercise**:
1. Create a date table
2. Calculate YTD, MTD, QTD
3. Compare with previous year
4. Calculate growth percentages
5. Create rolling calculations

**Assignment**:
- Build time intelligence measures for:
  1. Current period sales
  2. Previous period comparison
  3. Growth calculations
  4. Rolling averages
  5. Cumulative totals

**Expected Outcome**:
- Implement time intelligence
- Create comparative analysis
- Handle date-based calculations

---

### DAY 32: Advanced DAX - Complex Calculations

**Topic**: Advanced DAX Patterns

**Concepts Covered**:
- RANKX function
- Complex CALCULATE patterns
- Dynamic segmentation
- ABC analysis (Pareto)
- Cohort analysis
- Window functions
- Advanced iterators
- Performance optimization

**DAX Examples**:
```dax
// RANKX
Sales Rank = 
RANKX(
    ALL(Products[ProductID]),
    [Total Sales],
    ,
    DESC,
    DENSE
)

// ABC Analysis (Pareto)
Sales % of Total = 
DIVIDE(
    [Total Sales],
    CALCULATE([Total Sales], ALL(Products))
)

Cumulative % = 
CALCULATE(
    [Sales % of Total],
    FILTER(
        ALL(Products),
        [Sales Rank] <= MAX(Products[Sales Rank])
    )
)

Category = 
VAR CumulativePct = [Cumulative %]
RETURN
SWITCH(
    TRUE(),
    CumulativePct <= 0.8, "A",
    CumulativePct <= 0.95, "B",
    "C"
)

// Dynamic Segmentation
High Value Customer = 
VAR CustomerTotal = [Total Sales]
VAR Threshold = 10000
RETURN
IF(CustomerTotal >= Threshold, "Yes", "No")
```

**Practical Exercise**:
1. Create ranking measures
2. Implement ABC analysis
3. Build dynamic segmentation
4. Create advanced calculations
5. Optimize performance

**Assignment**:
- Create advanced measures for:
  1. Product ranking
  2. Customer segmentation
  3. Pareto analysis
  4. Dynamic calculations
  5. Performance-optimized measures

**Expected Outcome**:
- Write complex DAX patterns
- Implement advanced analytics
- Optimize DAX performance

---

### DAY 33: Advanced Data Modeling

**Topic**: Enterprise Data Modeling

**Concepts Covered**:
- Large dataset optimization
- Aggregation tables
- Composite models
- Row-level security
- Calculation groups
- Date tables (standard vs custom)
- Many-to-many relationships
- Performance testing

**Advanced Model Diagram**:
```
ENTERPRISE DATA MODEL
=====================

Dim_Date (Standard Date Table)
    |
    |--- Fact_Daily_Sales (Grain: Day)
    |         |
    |         |--- Dim_Product (SCD Type 2)
    |         |
    |         |--- Dim_Store
    |         |
    |         |--- Dim_Customer
    |
    |--- Fact_Monthly_Summary (Aggregation)
              |
              |--- Dim_Region

Security:
  Row-Level Security on Dim_Store
  - Store Managers see only their store
  - Regional Managers see their region
  - Executives see all data
```

**Practical Exercise**:
1. Create a standard date table
2. Implement aggregation tables
3. Set up row-level security
4. Test model performance
5. Document the data model

**Assignment**:
- Build an enterprise model with:
  1. Optimized table structures
  2. Aggregation tables
  3. Security implementation
  4. Performance documentation
  5. Model documentation

**Expected Outcome**:
- Design enterprise-grade models
- Implement security
- Optimize for performance

---

### DAY 34: Dashboard Design & Storytelling

**Topic**: Advanced Dashboard Design

**Concepts Covered**:
- Storytelling with data
- Dashboard layout patterns
- Color psychology
- Typography for dashboards
- Interactive design patterns
- Mobile-first design
- Accessibility considerations
- Brand consistency

**Dashboard Layout Patterns**:
```
EXECUTIVE SUMMARY LAYOUT
==========================

+--------------------------------------------------+
|                    HEADER                         |
|              Title | Date | Filter                |
+--------------------------------------------------+
|  KPI  |  KPI  |  KPI  |  KPI  |  KPI  |  KPI   |
+--------------------------------------------------+
|                                                   |
|              MAIN CHART AREA                      |
|         (Primary visualization)                   |
|                                                   |
+--------------------------------------------------+
|    SECONDARY CHART 1    |    SECONDARY CHART 2    |
+--------------------------------------------------+
|    SECONDARY CHART 3    |    SECONDARY CHART 4    |
+--------------------------------------------------+
|              FILTERS / SLICERS                     |
+--------------------------------------------------+
```

**Practical Exercise**:
1. Design a dashboard wireframe
2. Create a color palette
3. Apply consistent typography
4. Add interactive elements
5. Test on mobile view

**Assignment**:
- Design a professional dashboard with:
  1. Clear visual hierarchy
  2. Consistent design system
  3. Interactive elements
  4. Mobile responsiveness
  5. Accessibility features

**Expected Outcome**:
- Apply advanced design principles
- Create visually stunning dashboards
- Design for different devices

---

### DAY 35: Power BI Project 1 - Retail Analytics

**Topic**: Complete Retail Dashboard

**Business Requirement**:
- Monitor sales performance across regions
- Track product category performance
- Analyze customer segments
- Identify top and bottom performers

**Dataset Design**:
```
Tables:
1. Fact_Sales (10,000 rows)
   - SaleID, DateKey, ProductKey, CustomerKey, StoreKey
   - Quantity, UnitPrice, Discount, TotalAmount

2. Dim_Product (500 rows)
   - ProductKey, ProductName, Category, Subcategory, Brand

3. Dim_Customer (2,000 rows)
   - CustomerKey, CustomerName, Segment, City, State

4. Dim_Store (50 rows)
   - StoreKey, StoreName, Region, City, State

5. Dim_Date (3 years)
   - DateKey, Date, Month, Quarter, Year, DayOfWeek
```

**KPIs**:
- Total Revenue
- Total Orders
- Average Order Value
- Customer Count
- Revenue Growth %
- Top Products by Revenue
- Regional Performance

**Step-by-Step Solution**:
1. Import and transform all tables
2. Create data model with relationships
3. Write DAX measures
4. Design dashboard layout
5. Create all visuals
6. Add interactivity
7. Test and optimize
8. Document and publish

**Assignment**:
- Complete the retail dashboard with:
  1. All required KPIs
  2. Interactive visuals
  3. Professional formatting
  4. Documentation

---

### DAY 36: Power BI Project 2 - HR Analytics

**Topic**: Complete HR Dashboard

**Business Requirement**:
- Track employee demographics
- Monitor attrition and retention
- Analyze compensation
- Measure performance metrics

**Dataset Design**:
```
Tables:
1. Fact_Employee (1,000 rows)
   - EmployeeID, Name, DepartmentKey, PositionKey
   - HireDate, Salary, PerformanceRating, Status

2. Dim_Department (20 rows)
   - DepartmentKey, DepartmentName, Manager

3. Dim_Position (100 rows)
   - PositionKey, PositionName, Level

4. Fact_Attrition (200 rows)
   - EmployeeID, TerminationDate, Reason
```

**KPIs**:
- Total Headcount
- Attrition Rate
- Average Salary
- Average Tenure
- Performance Distribution
- Diversity Metrics

**Assignment**:
- Complete the HR dashboard with all metrics

---

### DAY 37: Power BI Project 3 - E-Commerce Analytics

**Topic**: Complete E-Commerce Dashboard

**Business Requirement**:
- Track online sales performance
- Analyze customer behavior
- Monitor marketing effectiveness
- Identify trends and patterns

**Dataset Design**:
```
Tables:
1. Fact_Orders (50,000 rows)
2. Dim_Product (1,000 rows)
3. Dim_Customer (10,000 rows)
4. Dim_Date (2 years)
5. Dim_Marketing (campaigns)
```

**KPIs**:
- Total Revenue
- Order Count
- Conversion Rate
- Average Order Value
- Customer Lifetime Value
- Marketing ROI

**Assignment**:
- Complete the e-commerce dashboard

---

### DAY 38: Interview Preparation - Part 1

**Topic**: Excel Interview Questions

**Concepts Covered**:
- Common Excel interview questions
- Scenario-based questions
- Hands-on challenges
- Best practices discussion
- Common mistakes to avoid

**Top 50 Excel Interview Questions with Answers**:

**Q1: What is the difference between SUMIF and SUMIFS?**
**A:** SUMIF checks one condition, SUMIFS checks multiple conditions. SUMIFS is more versatile and works with multiple criteria ranges.

**Q2: How do you remove duplicates in Excel?**
**A:** Use Data > Remove Duplicates, or use COUNTIF formula to identify duplicates, or use Power Query for complex deduplication.

**Q3: What is a Pivot Table and when would you use it?**
**A:** A Pivot Table is a tool that summarizes and analyzes large datasets. Use it for aggregation, cross-tabulation, and dynamic reporting.

**Q4: Explain VLOOKUP and its limitations.**
**A:** VLOOKUP searches for a value in the first column of a table and returns a value in the same row from a specified column. Limitations: can only look right, column reference is static, no error handling.

**Q5: What is the difference between COUNT and COUNTA?**
**A:** COUNT counts numeric cells only, COUNTA counts all non-empty cells (numbers, text, dates, errors).

**Q6: How do you create a dynamic named range?**
**A:** Use OFFSET function with COUNTA, or use Excel Tables which auto-expand.

**Q7: What is Flash Fill?**
**A:** Flash Fill automatically fills data when it detects a pattern. Use Ctrl+E to trigger it.

**Q8: Explain the difference between absolute and relative cell references.**
**A:** Relative references (A1) change when copied, absolute references ($A$1) stay fixed. Mixed references ($A1 or A$1) fix either row or column.

**Q9: What is Power Query?**
**A:** Power Query is a data transformation tool that cleans, reshapes, and combines data from various sources before loading to Excel or Data Model.

**Q10: How do you handle errors in Excel formulas?**
**A:** Use IFERROR, IFNA, or ISERROR functions to handle errors gracefully.

**Assignment**:
- Practice answering these questions verbally
- Complete hands-on exercises for each concept

---

### DAY 39: Interview Preparation - Part 2

**Topic**: Power BI Interview Questions

**Top 50 Power BI Interview Questions with Answers**:

**Q1: What is the difference between Import and DirectQuery?**
**A:** Import loads data into memory (fast, limited by memory), DirectQuery queries live (slow, unlimited data size).

**Q2: What is DAX?**
**A:** Data Analysis Expressions is a formula language for creating custom calculations in Power BI, similar to Excel formulas but for data models.

**Q3: What is the difference between a measure and a calculated column?**
**A:** Measures are calculated at query time (dynamic), calculated columns are calculated at data load time (static, add to table).

**Q4: What is a star schema?**
**A:** A data model design with a central fact table surrounded by dimension tables, optimized for query performance.

**Q5: Explain CALCULATE function.**
**A:** CALCULATE modifies filter context, allowing you to evaluate an expression with specific filters applied.

**Q6: What is row-level security?**
**A:** A security feature that restricts data access based on user identity, showing only relevant rows.

**Q7: How do you handle many-to-many relationships?**
**A:** Use bridge tables, composite models, or TREATAS function depending on the scenario.

**Q8: What is query folding?**
**A:** When Power Query translates transformations to the source query language (SQL) for better performance.

**Q9: How do you optimize Power BI performance?**
**A:** Reduce data model size, optimize DAX, use aggregations, minimize visuals, and use appropriate storage modes.

**Q10: What is the difference between ALL and ALLEXCEPT?**
**A:** ALL removes all filters, ALLEXCEPT removes all filters except specified columns.

**Assignment**:
- Practice answering these questions
- Build scenarios around each concept

---

### DAY 40: Capstone Project & Final Review

**Topic**: Enterprise Capstone Project

**Project Overview**:
Build a complete end-to-end analytics solution combining Excel and Power BI.

**Business Scenario**:
A retail company needs a comprehensive analytics platform to monitor sales, inventory, and customer performance.

**Requirements**:

1. **Excel Components**:
   - Data collection templates
   - Automated data cleaning (Power Query)
   - Quick analysis workbooks
   - Pivot Table reports

2. **Power BI Components**:
   - Executive dashboard
   - Regional analysis
   - Product performance
   - Customer analytics
   - Forecasting

3. **Data Model**:
   - Fact tables: Sales, Inventory, Transactions
   - Dimension tables: Product, Customer, Store, Date

4. **DAX Measures**:
   - Revenue, Cost, Profit
   - Growth calculations
   - Rankings
   - Time intelligence

5. **Dashboard Features**:
   - Interactive filters
   - Drill-through pages
   - Mobile layout
   - Performance optimization

**Implementation Steps**:

**Step 1: Data Preparation (Excel)**
1. Create data templates
2. Set up Power Query connections
3. Automate data cleaning
4. Document data dictionary

**Step 2: Data Modeling (Power BI)**
1. Import all data sources
2. Design star schema
3. Create relationships
4. Optimize model

**Step 3: DAX Development**
1. Create base measures
2. Build time intelligence
3. Add calculations
4. Optimize performance

**Step 4: Dashboard Design**
1. Create wireframes
2. Build executive summary
3. Add detail pages
4. Implement interactivity

**Step 5: Testing & Documentation**
1. Test all visuals
2. Validate calculations
3. Document everything
4. Create user guide

**Final Assessment Components**:

| Component | Weight | Duration |
|-----------|--------|----------|
| Data Preparation | 20% | Day 39 |
| Data Modeling | 25% | Day 39 |
| DAX Development | 25% | Day 40 |
| Dashboard Design | 20% | Day 40 |
| Documentation | 10% | Day 40 |

**Expected Outcome**:
- Complete enterprise-grade project
- Demonstrate all learned skills
- Ready for interview presentations

---

## Daily Time Commitment

```
RECOMMENDED DAILY SCHEDULE
===========================

Weekdays (Monday-Friday):
  Learning:        4-5 hours
  Practice:        2-3 hours
  Assignment:      1-2 hours
  Total:           7-10 hours

Weekends (Saturday-Sunday):
  Review:          2-3 hours
  Projects:        3-4 hours
  Total:           5-7 hours

Total Weekly:      45-55 hours
Course Total:      350-400 hours
```

---

*Next: Section 3 - Excel Module (Beginner to Advanced)*
