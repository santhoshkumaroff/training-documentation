# SECTION 5: POWER BI FUNDAMENTALS

## Complete Guide to Power BI for Data Analysts

---

## 5.1 Power BI Architecture

### What is Power BI

Power BI is a business analytics service by Microsoft that provides interactive visualizations and business intelligence capabilities with an interface simple enough for end users to create their own reports and dashboards.

### Power BI Ecosystem

```
POWER BI ARCHITECTURE
======================

┌─────────────────────────────────────────────────────────────┐
│                    POWER BI ECOSYSTEM                        │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌──────────────┐    ┌──────────────┐    ┌──────────────┐  │
│  │  POWER BI    │    │  POWER BI    │    │  POWER BI    │  │
│  │  DESKTOP     │───>│  SERVICE     │───>│  MOBILE      │  │
│  │  (Authoring) │    │  (Publish)   │    │  (Consuming) │  │
│  └──────────────┘    └──────────────┘    └──────────────┘  │
│         │                   │                    │           │
│         │                   │                    │           │
│         v                   v                    v           │
│  ┌──────────────┐    ┌──────────────┐    ┌──────────────┐  │
│  │  Data Sources│    │  Gateway     │    │  Reports     │  │
│  │  (Connect)   │    │  (On-premise)│    │  (View)      │  │
│  └──────────────┘    └──────────────┘    └──────────────┘  │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

### Component Details

| Component | Purpose | Users |
|-----------|---------|-------|
| Power BI Desktop | Author reports and data models | Developers, Analysts |
| Power BI Service | Publish, share, collaborate | All users |
| Power BI Mobile | View reports on mobile devices | Executives, Managers |
| Power BI Gateway | Connect on-premises data to cloud | IT, Admins |
| Power BI Report Server | On-premises reporting | Enterprise |

### Real-Time Use Case

**Scenario**: A retail company needs to track daily sales across 100 stores.

**Architecture Flow**:
1. Store POS systems → SQL Database (on-premises)
2. Power BI Gateway → Connects to database
3. Power BI Service → Refreshes data hourly
4. Power BI Reports → Sales dashboard
5. Mobile App → Executive views on phones

---

## 5.2 Power BI Desktop

### Interface Overview

```
POWER BI DESKTOP INTERFACE
============================

┌─────────────────────────────────────────────────────────────┐
│ File | Home | Insert | Modeling | View | Help               │
├─────────────────────────────────────────────────────────────┤
│ ┌─────────────┐ ┌─────────────────────────────────────────┐ │
│ │  FIELDS     │ │                                         │ │
│ │  PANE       │ │         REPORT CANVAS                  │ │
│ │             │ │                                         │ │
│ │  □ Sales    │ │    ┌─────────┐    ┌─────────┐          │ │
│ │  □ Products │ │    │  Chart  │    │  Card   │          │ │
│ │  □ Stores   │ │    │         │    │  $1.2M  │          │ │
│ │             │ │    └─────────┘    └─────────┘          │ │
│ ├─────────────┤ │                                         │ │
│ │  VISUALIZ-  │ │                                         │ │
│ │  ATIONS     │ │                                         │ │
│ │  PANE       │ └─────────────────────────────────────────┘ │
│ │  [Bar]      │                                             │
│ │  [Line]     │ ┌─────────────────────────────────────────┐ │
│ │  [Pie]      │ │ FILTERS PANE                           │ │
│ │  [Card]     │ │ □ Region: [North] [South] [East] [West]│ │
│ │  [Table]    │ │ □ Year: [2023] [2024]                  │ │
│ └─────────────┘ └─────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
```

### Key Features

| Feature | Description |
|---------|-------------|
| Report View | Design and build reports |
| Data View | View and transform data |
| Model View | Design data model relationships |
| DAX Editor | Write DAX formulas |
| Visualizations Pane | Add and configure visuals |
| Filters Pane | Apply report/page/visual filters |

---

## 5.3 Power BI Service

### What is Power BI Service

Power BI Service (app.powerbi.com) is the cloud-based platform for sharing, collaborating, and distributing Power BI content.

### Key Concepts

```
POWER BI SERVICE HIERARCHY
===========================

WORKSPACE (Container)
├── Dashboard (Single page, pinned visuals)
├── Report (Multi-page, interactive)
├── Dataset (Data source + model)
├── Dataflow (ETL in cloud)
└── Workbook (Excel files)

SHARING METHODS
├── Workspace collaboration
├── App distribution
├── Dashboard sharing
├── Report embedding
└── Teams integration
```

### Workspace Types

| Type | Purpose | Access |
|------|---------|--------|
| My Workspace | Personal development | Individual |
| Workspace | Team collaboration | Group members |
| App Workspace | App distribution | App viewers |
| Premium Workspace | Enterprise capacity | Licensed users |

### Interview Questions

**Q1: What is the difference between a dashboard and a report in Power BI?**
**A:** A dashboard is a single-page view that pins visuals from one or more reports. A report is a multi-page, interactive document with drill-through capabilities. Dashboards are for at-a-glance monitoring; reports are for deep analysis.

**Q2: What are the sharing options in Power BI Service?**
**A:** You can share via workspaces, apps, direct sharing, embedding in Teams/SharePoint, or generating links. Each method has different permission and licensing implications.

---

## 5.4 Power BI Gateway

### What is a Gateway

A Power BI Gateway is a bridge between on-premises data sources and Power BI Service in the cloud. It enables secure data transfer without moving data to the cloud.

### Gateway Types

| Type | Use Case | Setup |
|------|----------|-------|
| Personal Gateway | Individual use | Simple install |
| Standard Gateway | Team/department | Shared installation |
| VNet Gateway | Azure VNet | Cloud-based |

### How Gateway Works

```
GATEWAY ARCHITECTURE
=====================

On-Premises Network              Cloud
┌─────────────────────┐    ┌─────────────────────┐
│                     │    │                     │
│  SQL Server         │    │  Power BI Service   │
│  Excel Files        │    │                     │
│  SharePoint         │<──>│  Scheduled Refresh  │
│                     │    │  Live Connection    │
│  ┌─────────────┐   │    │                     │
│  │  Gateway    │───┼────│                     │
│  │  Server     │   │    │                     │
│  └─────────────┘   │    │                     │
│                     │    │                     │
└─────────────────────┘    └─────────────────────┘

Data Flow:
1. Power BI Service sends query request
2. Gateway receives request
3. Gateway queries on-premises source
4. Gateway returns encrypted results
5. Power BI Service displays data
```

### Real-Time Use Case

**Scenario**: Company has SQL Server database on-premises but wants to use Power BI Service.

**Solution**:
1. Install Power BI Gateway on a server in the network
2. Configure gateway with data source credentials
3. Set up scheduled refresh in Power BI Service
4. Gateway handles secure data transfer

---

## 5.5 Import Mode

### What is Import Mode

Import Mode loads data into Power BI's in-memory columnar database (VertipAQ). Once imported, data is stored in the .pbix file and queried from memory.

### How Import Mode Works

```
IMPORT MODE FLOW
=================

Data Source → Power Query → Data Model → In-Memory → Report
(SQL, CSV,     (Transform)   (Relationships)  (VertipAQ)  (Visuals)
 Excel)

Characteristics:
✓ Fastest query performance
✓ Full DAX functionality
✓ Works offline after import
✗ Data is static until refresh
✗ Limited by available memory
✗ Not real-time
```

### Import Mode Configuration

**Steps**:
1. Get Data > Select source
2. Choose "Import" in Navigator
3. Transform data if needed
4. Click "Load" to import
5. Set up scheduled refresh

### When to Use Import Mode

| Scenario | Recommended | Reason |
|----------|-------------|--------|
| Dashboard with < 1GB data | Import | Best performance |
| Complex DAX calculations | Import | Full DAX support |
| Offline access needed | Import | Data stored locally |
| Real-time data required | No | Use DirectQuery |
| Very large datasets (>10GB) | No | Use Import with aggregation |

### Interview Questions

**Q1: What are the limitations of Import Mode?**
**A:** Data is limited by available memory, requires scheduled refresh for updates, and the .pbix file size grows with data volume.

**Q2: How often can you refresh data in Import Mode?**
**A:** With Power BI Pro: 8 refreshes per day. With Power BI Premium: 48 refreshes per day. You can also use incremental refresh for large datasets.

---

## 5.6 DirectQuery

### What is DirectQuery

DirectQuery sends queries directly to the source database instead of importing data. Power BI acts as a visualization layer on top of the source.

### How DirectQuery Works

```
DIRECTQUERY FLOW
=================

Report Visuals → DAX Query → Power BI → Source Database → Results
(Click filter)   (Generated)  (Service)   (SQL Server)    (Return)

Characteristics:
✓ Always up-to-date data
✓ No data stored in Power BI
✓ Works with large datasets
✗ Slower query performance
✗ Limited DAX functionality
✗ Requires source availability
```

### DirectQuery Limitations

| Feature | Support |
|---------|---------|
| DAX Time Intelligence | Limited |
| Complex Calculations | Limited |
| calculated tables | Not supported |
| Unpivot | Not supported |
| Many-to-many relationships | Limited |
| Row-level security | Source-dependent |

### When to Use DirectQuery

| Scenario | Recommended | Reason |
|----------|-------------|--------|
| Real-time dashboards | DirectQuery | Live data |
| Very large datasets (>10GB) | DirectQuery | No memory limit |
| Regulatory data requirements | DirectQuery | Data stays on-premises |
| Complex DAX needed | No | Use Import |
| Offline access needed | No | Use Import |

---

## 5.7 Live Connection

### What is Live Connection

Live Connection connects Power BI directly to a SQL Server Analysis Services (SSAS) model, Azure Analysis Services, or Power BI dataset without importing data.

### Live Connection vs DirectQuery

| Feature | Live Connection | DirectQuery |
|---------|-----------------|-------------|
| Source | SSAS, AAS, Power BI Dataset | Any supported source |
| Data Model | Defined in source | Defined in Power BI |
| DAX | Use source model | Create in Power BI |
| Refresh | Always live | Depends on configuration |
| Use Case | Enterprise BI | Departmental BI |

### When to Use Live Connection

- Enterprise has existing SSAS/AAS models
- Need to leverage existing data models
- Want centralized model management
- Multiple reports sharing same model

---

## 5.8 Data Loading

### Data Loading Process

```
DATA LOADING PIPELINE
======================

Step 1: GET DATA
├── Select source type
├── Provide connection details
└── Choose tables/views

Step 2: NAVIGATOR
├── Preview data
├── Select tables
├── Transform data (optional)
└── Choose load method

Step 3: POWER QUERY
├── Clean data
├── Transform columns
├── Filter rows
└── Merge/Append

Step 4: LOAD
├── Import to model
├── Create relationships
└── Define calculations

Step 5: VISUALIZE
├── Create visuals
├── Apply formatting
└── Add interactivity
```

### Supported Data Sources

| Category | Sources |
|----------|---------|
| Files | Excel, CSV, JSON, XML, PDF |
| Database | SQL Server, Oracle, MySQL, PostgreSQL |
| Azure | SQL Database, Synapse, Data Lake |
| Online Services | SharePoint, Google Analytics, Salesforce |
| Other | Web (HTML tables), OData, ODBC |

### Real-Time Use Case

**Scenario**: Load sales data from multiple sources.

**Steps**:
1. Connect to SQL Server for transaction data
2. Connect to Excel for product master
3. Connect to SharePoint for target data
4. Merge in Power Query
5. Load to data model
6. Create relationships

---

## 5.9 Power Query in Power BI

### Power Query Editor

```
POWER QUERY EDITOR INTERFACE
==============================

┌─────────────────────────────────────────────────────────────┐
│ File | Home | Transform | Add Column | View                 │
├─────────────────────────────────────────────────────────────┤
│ ┌──────────────┐ ┌────────────────────────────────────────┐ │
│ │ QUERIES      │ │                                        │ │
│ │ PANE         │ │       DATA PREVIEW                     │ │
│ │              │ │                                        │ │
│ │ □ Sales      │ │  Col1    Col2    Col3    Col4          │ │
│ │ □ Products   │ │  ─────  ─────   ─────   ─────         │ │
│ │ □ Stores     │ │  Data1   Data2   Data3   Data4         │ │
│ │              │ │  Data1   Data2   Data3   Data4         │ │
│ ├──────────────┤ │  Data1   Data2   Data3   Data4         │ │
│ │ APPLIED      │ │                                        │ │
│ │ STEPS        │ └────────────────────────────────────────┘ │
│ │              │                                            │
│ │ □ Source     │ ┌────────────────────────────────────────┐ │
│ │ □ Promoted   │ │ QUERY SETTINGS                        │ │
│ │ □ Changed    │ │                                        │ │
│ │   Type       │ │ NAME: Sales                            │ │
│ │ □ Filtered   │ │ PROPERTIES:                            │ │
│ │   Rows       │ │ Description: [                      ] │ │
│ └──────────────┘ └────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
```

### Common Power Query Operations

| Operation | Home Tab | Description |
|-----------|----------|-------------|
| Remove Columns | Remove Columns | Delete unnecessary data |
| Filter Rows | Keep Rows / Remove Rows | Filter data |
| Change Type | Data Type | Convert column types |
| Split Column | Split Column | Divide text columns |
| Merge Queries | Merge Queries | Join tables (like SQL JOIN) |
| Append Queries | Append Queries | Stack tables (like SQL UNION) |
| Group By | Group By | Aggregate data |
| Pivot/Unpivot | Transform | Reshape data |

### Merge Join Types

```
MERGE JOIN TYPES
=================

1. INNER JOIN (Inner)
   Returns only matching rows from both tables
   ┌─────┐
   │  A  │ ∩ │  B  │
   └─────┘   └─────┘

2. LEFT OUTER (Left Outer)
   All rows from left, matching from right
   ┌─────────┐
   │  A      │∩│  B  │
   └─────────┘

3. RIGHT OUTER (Right Outer)
   All rows from right, matching from left
       ┌─────────┐
   │  A │∩│      B  │
       └─────────┘

4. FULL OUTER (Full Outer)
   All rows from both tables
   ┌─────────────────┐
   │  A      │∩│      B  │
   └─────────────────┘

5. LEFT ANTI (Left Anti)
   Rows in left that don't match right
   ┌───────┐
   │  A    │
   └───────┘

6. RIGHT ANTI (Right Anti)
   Rows in right that don't match left
           ┌───────┐
           │    B  │
           └───────┘
```

### Interview Questions

**Q1: What is the difference between Merge and Append in Power Query?**
**A:** Merge combines columns from different tables horizontally (like SQL JOIN). Append stacks rows from similar tables vertically (like SQL UNION).

**Q2: What is query folding and why is it important?**
**A:** Query folding is when Power Query translates transformation steps into the source query language (e.g., SQL). It's important because it improves performance by executing transformations at the source rather than in memory.

---

## 5.10 Data Cleaning

### Common Data Quality Issues

```
DATA QUALITY ISSUES
====================

1. STRUCTURAL ISSUES
   ├── Headers in wrong row
   ├── Multiple tables in one sheet
   ├── Merged cells
   └── Blank rows/columns

2. DATA TYPE ISSUES
   ├── Numbers stored as text
   ├── Dates stored as text
   ├── Inconsistent formats
   └── Mixed data types in column

3. CONTENT ISSUES
   ├── Missing values (null/blank)
   ├── Extra spaces
   ├── Special characters
   ├── Duplicate records
   └── Inconsistent naming

4. INTEGRITY ISSUES
   ├── Orphaned records
   ├── Duplicate primary keys
   ├── Invalid foreign keys
   └── Business rule violations
```

### Data Cleaning Checklist

| Step | Action | Power Query Tool |
|------|--------|------------------|
| 1 | Remove duplicates | Remove Rows > Duplicates |
| 2 | Handle blanks | Remove Rows > Blank Rows |
| 3 | Fix data types | Data Type dropdown |
| 4 | Trim spaces | Transform > Trim |
| 5 | Standardize text | Transform > Clean, Lower, Proper |
| 6 | Split columns | Split Column |
| 7 | Replace values | Transform > Replace Values |
| 8 | Filter invalid | Filter Rows |
| 9 | Validate ranges | Add Column > Custom Column |

### Real-Time Use Case

**Scenario**: Customer database with quality issues.

**Issues Found**:
- Names with extra spaces
- Emails in different cases
- Phone numbers with different formats
- Duplicate customer records
- Missing addresses

**Cleaning Steps**:
```
1. TRIM all text columns
2. LOWER email addresses
3. STANDARDIZE phone format (remove special chars)
4. REMOVE DUPLICATES based on email
5. FILTER out records with missing critical fields
6. FILL DOWN for hierarchical data
```

### Interview Questions

**Q1: How do you handle missing values in Power Query?**
**A:** Options include: Remove rows with blanks, replace with default value (0, "N/A", etc.), fill forward/backward, or interpolate. The choice depends on the business context and data type.

**Q2: What is the difference between Clean and Trim in Power Query?**
**A:** Trim removes leading and trailing whitespace. Clean removes non-printable characters from text. Use both for thorough text cleanup.

---

## End-of-Module Assessment

### Practical Test (45 minutes)

**Task 1: Connect to Data (10 minutes)**
- Connect to an Excel file
- Connect to a CSV file
- Preview and select tables

**Task 2: Transform Data (20 minutes)**
- Clean a messy dataset
- Merge two tables
- Append multiple files
- Create calculated columns

**Task 3: Load and Model (15 minutes)**
- Load data to model
- Create basic relationships
- Verify data integrity

---

*Next: Section 6 - Data Modeling (In Depth)*
