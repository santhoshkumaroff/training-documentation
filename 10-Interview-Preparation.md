# SECTION 10: INTERVIEW PREPARATION

## 300 Interview Questions with Detailed Answers

---

## Excel Interview Questions (100 Questions)

### Basic Excel Questions (1-25)

**Q1: What is the difference between a workbook and a worksheet?**
**A:** A workbook is an Excel file (.xlsx) that can contain multiple worksheets. A worksheet is a single spreadsheet within a workbook. Think of a workbook as a book and worksheets as individual pages.

**Q2: What are the different file formats Excel can save to?**
**A:** .xlsx (default), .xls (legacy), .csv (comma-separated), .pdf (portable document), .xlsm (with macros), .xlt (template), .txt (tab-delimited).

**Q3: What is the Name Box and what is it used for?**
**A:** The Name Box is located to the left of the formula bar. It shows the address of the active cell and can be used to navigate to specific cells or named ranges.

**Q4: How do you select an entire column or row?**
**A:** Click the column letter (A, B, C...) to select an entire column. Click the row number (1, 2, 3...) to select an entire row. Use Ctrl+Space for column, Shift+Space for row.

**Q5: What is Flash Fill and how do you use it?**
**A:** Flash Fill automatically detects patterns and fills data accordingly. Trigger it with Ctrl+E or Data > Flash Fill. Example: If you type "John" next to "John Smith", Excel will extract all first names.

**Q6: What is the difference between Cut and Copy?**
**A:** Cut (Ctrl+X) removes data from original location and moves it. Copy (Ctrl+C) duplicates data while keeping original. Both use Paste (Ctrl+V) to place data.

**Q7: How do you freeze panes in Excel?**
**A:** Go to View > Freeze Panes. "Freeze Panes" freezes above and left of selection. "Freeze Top Row" freezes row 1. "Freeze First Column" freezes column A.

**Q8: What is the difference between absolute and relative cell references?**
**A:** Relative references (A1) change when copied. Absolute references ($A$1) stay fixed. Mixed references ($A1 or A$1) fix either row or column.

**Q9: How do you create a named range?**
**A:** Select cells, type name in Name Box and press Enter. Or use Formulas > Define Name. Or use Formulas > Name Manager.

**Q10: What is the Quick Access Toolbar?**
**A:** A customizable toolbar at the top-left of Excel. Add frequently used commands for one-click access. Customize by right-clicking > Customize Quick Access Toolbar.

**Q11: What is the difference between Save and Save As?**
**A:** Save updates the current file. Save As creates a new file or saves with a different name/location/format.

**Q12: How do you insert multiple rows at once?**
**A:** Select the number of rows you want to insert, right-click > Insert. Or select rows, Ctrl+Shift++.

**Q13: What is the status bar and what information does it show?**
**A:** The status bar at the bottom shows current mode, Sum/Average/Count of selected cells, and view options. Right-click to customize.

**Q14: How do you navigate to the last cell with data?**
**A:** Press Ctrl+End to go to the last used cell. Press Ctrl+Home to return to A1.

**Q15: What is the difference between Hide and Group?**
**A:** Hide removes rows/columns from view. Group creates an outline that can be collapsed/expanded. Group is better for related data.

**Q16: How do you add a comment to a cell?**
**A:** Right-click > Insert Comment (or Shift+F2). Comments show as red triangles in cell corners.

**Q17: What is the difference between Text and Number formats?**
**A:** Text is left-aligned and treated as characters. Numbers are right-aligned and can be used in calculations. Text numbers won't work in formulas.

**Q18: How do you remove duplicates from a dataset?**
**A:** Select data > Data > Remove Duplicates. Choose columns to check. Or use COUNTIF formula to identify duplicates.

**Q19: What is the difference between Sort and Filter?**
**A:** Sort rearranges all rows in a specific order. Filter hides rows that don't meet criteria, showing only matching rows.

**Q20: How do you create a dropdown list?**
**A:** Select cells > Data > Data Validation > List. Enter values separated by commas or select a range.

**Q21: What is conditional formatting?**
**A:** Automatically applies formatting (colors, icons) based on cell values. Home > Conditional Formatting. Useful for visual analysis.

**Q22: How do you merge cells in Excel?**
**A:** Select cells > Home > Merge & Center (or Merge Cells). Note: Merged cells can cause issues with formulas and sorting.

**Q23: What is the difference between Find and Replace?**
**A:** Find (Ctrl+F) locates text. Replace (Ctrl+H) finds and replaces text. Replace is useful for bulk changes.

**Q24: How do you format cells as currency?**
**A:** Select cells > Ctrl+1 > Number > Currency. Or use Home > Number > Currency format dropdown.

**Q25: What is the difference between Cut and Delete?**
**A:** Cut removes and stores data for pasting. Delete (Ctrl+-) removes cells entirely, shifting remaining cells. Delete removes permanently.

---

### Function Questions (26-50)

**Q26: What is the difference between COUNT and COUNTA?**
**A:** COUNT counts numeric cells only. COUNTA counts all non-empty cells (numbers, text, dates, errors). Use COUNT for numbers, COUNTA for everything.

**Q27: What is the difference between SUMIF and SUMIFS?**
**A:** SUMIF checks one condition. SUMIFS checks multiple conditions. SUMIFS is more versatile: =SUMIFS(sum_range, criteria_range1, criteria1, ...)

**Q28: How do you calculate the difference between two dates?**
**A:** Simply subtract: =B1-A1 returns days. Use DATEDIF for specific units: =DATEDIF(A1,B1,"M") for months.

**Q29: What is VLOOKUP and what are its limitations?**
**A:** VLOOKUP searches for a value and returns a corresponding value. Limitations: can only look right, column reference is static, no error handling.

**Q30: What is the difference between VLOOKUP and INDEX-MATCH?**
**A:** INDEX-MATCH can look in any direction, has dynamic column references, and better performance. VLOOKUP is simpler but limited.

**Q31: How do you handle errors in formulas?**
**A:** Use IFERROR: =IFERROR(formula, value_if_error). Use IFNA for #N/A errors. Use ISERROR to test for errors.

**Q32: What is the IF function used for?**
**A:** IF makes decisions based on conditions: =IF(condition, value_if_true, value_if_false). Used for grading, categorization, calculations.

**Q33: How do you count cells that meet multiple criteria?**
**A:** Use COUNTIFS: =COUNTIFS(range1, criteria1, range2, criteria2, ...). Each pair adds another condition.

**Q34: What is the difference between AND and OR functions?**
**A:** AND returns TRUE if ALL conditions are TRUE. OR returns TRUE if ANY condition is TRUE. Used inside IF for complex logic.

**Q35: How do you extract text from the middle of a cell?**
**A:** Use MID: =MID(text, start_num, num_chars). Example: =MID("Excel",2,3) returns "xce".

**Q36: What is the SUMPRODUCT function?**
**A:** Multiplies corresponding elements in arrays and returns the sum. Useful for weighted averages and complex calculations.

**Q37: How do you count unique values in a range?**
**A:** Use SUMPRODUCT: =SUMPRODUCT(1/COUNTIF(range,range)). Or use UNIQUE function in Excel 365.

**Q38: What is the difference between LEFT, RIGHT, and MID?**
**A:** LEFT extracts from the start. RIGHT extracts from the end. MID extracts from a specified position. All return text.

**Q39: How do you round numbers in Excel?**
**A:** ROUND(number, digits) rounds to specified decimals. ROUNDUP rounds up. ROUNDDOWN rounds down. INT returns integer part.

**Q40: What is the CONCATENATE function?**
**A:** Joins text strings: =CONCATENATE("Hello"," ","World"). Or use & operator: ="Hello"&" "&"World". TEXTJOIN is more flexible.

**Q41: How do you calculate compound interest?**
**A:** Use formula: =PV*(1+r)^n where PV is principal, r is rate, n is periods. Or use FV function: =FV(rate,nper,pmt,pv).

**Q42: What is the difference between MAX and LARGE?**
**A:** MAX returns the largest value. LARGE returns the kth largest: =LARGE(range,2) returns second largest.

**Q43: How do you calculate moving average?**
**A:** Use AVERAGE with OFFSET: =AVERAGE(OFFSET(A1,0,0,3,1)) for 3-period moving average.

**Q44: What is the MOD function?**
**A:** Returns remainder after division: =MOD(10,3) returns 1. Useful for alternating colors or grouping.

**Q45: How do you concatenate text with numbers?**
**A:** Use TEXT function for formatting: ="Total: "&TEXT(A1,"$#,##0"). Or use & operator.

**Q46: What is the difference between FIND and SEARCH?**
**A:** FIND is case-sensitive. SEARCH is case-insensitive and supports wildcards. Use FIND when case matters.

**Q47: How do you calculate percentage change?**
**A:** =(New-Old)/Old or =(B1-A1)/A1. Format as percentage. Use IF to handle zero base.

**Q48: What is the TRIM function used for?**
**A:** Removes extra spaces from text: =TRIM(" Excel "). Essential for data cleaning before comparisons.

**Q49: How do you count blank cells?**
**A:** Use COUNTBLANK: =COUNTBLANK(range). Or COUNTIF with "": =COUNTIF(range,"").

**Q50: What is the difference between SUM and SUMIF?**
**A:** SUM adds all values in a range. SUMIF adds values that meet a condition: =SUMIF(range, criteria, sum_range).

---

### Pivot Table & Advanced Questions (51-75)

**Q51: What is a Pivot Table?**
**A:** A Pivot Table summarizes, analyzes, explores, and presents large data. It dynamically rearranges data without modifying the source.

**Q52: What are the four areas of a Pivot Table?**
**A:** Rows (row labels), Columns (column labels), Values (data to summarize), Filters (data to filter entire table).

**Q53: How do you create a calculated field in a Pivot Table?**
**A:** Click in Pivot Table > PivotTable Analyze > Fields, Items & Sets > Calculated Field. Enter name and formula.

**Q54: What is the difference between Count and Count Numbers in Pivot Tables?**
**A:** Count counts all non-empty cells. Count Numbers counts only numeric cells. Use Count Numbers for numeric data.

**Q55: How do you refresh a Pivot Table?**
**A:** Right-click > Refresh. Or PivotTable Analyze > Refresh. Or Data > Refresh All for all data connections.

**Q56: What is a Slicer?**
**A:** A visual filter for Pivot Tables and charts. Insert > Slicer. Provides easy-to-use buttons for filtering data.

**Q57: What is the difference between a Slicer and a Filter?**
**A:** Slicers are visual, user-friendly buttons. Filters are dropdown menus. Slicers are better for dashboards and presentations.

**Q58: How do you group dates in a Pivot Table?**
**A:** Right-click on date field > Group. Select grouping level (Months, Quarters, Years). Useful for time-based analysis.

**Q59: What is a Pivot Chart?**
**A:** A chart linked to a Pivot Table that updates dynamically. Insert > PivotChart. Creates interactive visualizations.

**Q60: How do you remove duplicates from a Pivot Table?**
**A:** Pivot Tables automatically show unique values. If duplicates appear, check source data or use Remove Duplicates on source.

**Q61: What is the GetPivotData function?**
**A:** Retrieves data from a Pivot Table: =GETPIVOTDATA("Sales",$A$3,"Region","North"). Useful for referencing Pivot Table values.

**Q62: How do you sort a Pivot Table?**
**A:** Right-click > Sort > Ascending/Descending. Or use More Sort Options for custom sorting.

**Q63: What is the difference between Compact and Tabular form?**
**A:** Compact combines row labels in one column. Tabular puts each field in separate columns. Tabular is better for exporting.

**Q64: How do you show values as percentage of total?**
**A:** Right-click value field > Show Values As > % of Grand Total. Other options: % of Column, % of Row, Running Total.

**Q65: What is a Power Pivot?**
**A:** An Excel add-in for creating data models. Handles millions of rows, creates relationships, uses DAX formulas. File > Options > Add-ins.

**Q66: How do you create a dashboard in Excel?**
**A:** Use Pivot Tables, charts, slicers, and form controls. Arrange on a dedicated sheet. Add interactivity with formulas and links.

**Q67: What is Conditional Formatting with formulas?**
**A:** Home > Conditional Formatting > New Rule > Use formula. Enter formula that returns TRUE for cells to format.

**Q68: How do you create a dynamic chart?**
**A:** Use named ranges with OFFSET or INDEX. Or use Excel Tables which auto-expand. Link chart data to named ranges.

**Q69: What is Data Validation?**
**A:** Controls what users can enter in cells. Data > Data Validation. Types: List, Number, Date, Text Length, Custom.

**Q70: How do you create a dependent dropdown list?**
**A:** Create named ranges for each category. Use INDIRECT function: =INDIRECT(A1) where A1 contains category name.

**Q71: What is the difference between a formula and a function?**
**A:** A formula is any expression starting with =. A function is a predefined formula (SUM, AVERAGE, etc.). All functions are formulas, but not all formulas are functions.

**Q72: How do you protect a worksheet?**
**A:** Review > Protect Sheet. Set password and choose allowed operations. Protect Workbook to prevent structure changes.

**Q73: What is an array formula?**
**A:** A formula that performs multiple calculations. Enter with Ctrl+Shift+Enter. Can perform operations that regular formulas cannot.

**Q74: How do you create a macro?**
**A:** Developer > Record Macro. Perform actions. Stop Recording. Or write VBA code directly in Visual Basic Editor.

**Q75: What is the difference between relative and absolute references in macros?**
**A:** Relative references change based on active cell position. Absolute references are fixed. Use relative for flexible macros.

---

### Data Analysis Questions (76-100)

**Q76: What is the difference between Descriptive and Inferential Statistics?**
**A:** Descriptive summarizes data (mean, median, mode). Inferential makes predictions from samples (hypothesis testing, confidence intervals).

**Q77: How do you calculate moving average in Excel?**
**A:** Use AVERAGE function with OFFSET: =AVERAGE(OFFSET(A1,0,0,3,1)). Or Data Analysis Toolpak > Moving Average.

**Q78: What is the Analysis ToolPak?**
**A:** Excel add-in for statistical analysis. File > Options > Add-ins > Go > Analysis ToolPak. Provides regression, histogram, etc.

**Q79: How do you create a histogram in Excel?**
**A:** Data > Data Analysis > Histogram. Or use Frequency array formula. Or use Pivot Table with date grouping.

**Q80: What is regression analysis?**
**A:** Statistical method to understand relationships between variables. Data Analysis > Regression. Shows R-squared, coefficients, significance.

**Q81: How do you handle missing data in Excel?**
**A:** Options: Delete rows, use AVERAGE/MEDIAN to fill, use IF to handle, or use statistical methods. Depends on data type and analysis needs.

**Q82: What is the difference between Mean, Median, and Mode?**
**A:** Mean is average. Median is middle value. Mode is most frequent value. Use Median for skewed data, Mode for categorical data.

**Q83: How do you identify outliers in data?**
**A:** Use Conditional Formatting, create Box Plot, or calculate Z-scores. Values beyond 2-3 standard deviations are potential outliers.

**Q84: What is correlation in Excel?**
**A:** CORREL function measures relationship between two variables. Returns -1 to 1. Close to 1 = strong positive, -1 = strong negative.

**Q85: How do you create a Pareto chart?**
**A:** Sort data descending, add cumulative percentage line. Use Pivot Table with running total. Or use combination chart.

**Q86: What is the difference between sample and population standard deviation?**
**A:** STDEV.S for sample (n-1 denominator). STDEV.P for population (n denominator). Use sample when working with subset of data.

**Q87: How do you calculate percentage of total?**
**A:** =Value/SUM(Range). Format as percentage. For Pivot Tables: Show Values As > % of Grand Total.

**Q88: What is a trendline and how do you add one?**
**A:** A line showing data trend. Click chart > Chart Design > Add Chart Element > Trendline. Options: Linear, Exponential, Moving Average.

**Q89: How do you create a Waterfall chart?**
**A:** Insert > Waterfall Chart. Requires positive and negative values. Shows cumulative effect of sequential values.

**Q90: What is the difference between a Bar and Column chart?**
**A:** Column charts have vertical bars (good for comparison). Bar charts have horizontal bars (good for many categories or long labels).

**Q91: How do you create a Sparkline?**
**A:** Insert > Sparklines > Line/Column/Win-Loss. Select data range and location. Small charts within cells.

**Q92: What is the difference between a Scatter and Bubble chart?**
**A:** Scatter shows X-Y relationship. Bubble adds a third variable as bubble size. Both show correlation between variables.

**Q93: How do you create a Dashboard in Excel?**
**A:** Use Pivot Tables, charts, slicers, form controls, and conditional formatting. Arrange on dedicated sheet. Add navigation with hyperlinks.

**Q94: What is Power Query?**
**A:** Data transformation tool in Excel. Get Data > from various sources. Clean, reshape, combine data. Data > Get Data > Launch Power Query Editor.

**Q95: How do you merge tables in Power Query?**
**A:** Power Query Editor > Home > Merge Queries. Select tables and join columns. Choose join type (Inner, Left, Right, Full).

**Q96: What is the difference between Merge and Append in Power Query?**
**A:** Merge combines columns from tables (like JOIN). Append stacks rows from tables (like UNION).

**Q97: How do you unpivot data in Power Query?**
**A:** Select columns > Transform > Unpivot Columns. Converts columns to rows. Useful for normalizing data.

**Q98: What is the difference between Import and DirectQuery in Power BI?**
**A:** Import loads data into memory (fast, limited by memory). DirectQuery queries live data (slow, unlimited size).

**Q99: How do you optimize Excel performance?**
**A:** Use fewer formulas, avoid volatile functions, use tables instead of ranges, minimize conditional formatting, close unused workbooks.

**Q100: What are the most important Excel skills for a Data Analyst?**
**A:** Pivot Tables, VLOOKUP/INDEX-MATCH, Power Query, Conditional Formatting, Data Validation, Dashboard Design, and basic statistics.

---

## Power BI Interview Questions (150 Questions)

### Basic Power BI Questions (1-30)

**Q1: What is Power BI?**
**A:** Power BI is a business analytics service by Microsoft. It provides interactive visualizations and business intelligence with an interface for creating reports and dashboards.

**Q2: What are the components of Power BI?**
**A:** Power BI Desktop (authoring), Power BI Service (cloud sharing), Power BI Mobile (mobile viewing), Power BI Gateway (on-premises connection), Power BI Report Server (on-premises reporting).

**Q3: What is the difference between Power BI Desktop and Power BI Service?**
**A:** Desktop is for creating reports locally. Service is cloud-based for sharing, collaboration, and scheduled refresh. Desktop is free; Service requires licensing.

**Q4: What is a .pbix file?**
**A:** Power BI file format containing report, data model, queries, and visualizations. It's the working file you edit in Power BI Desktop.

**Q5: What are the different types of Power BI visuals?**
**A:** Bar/Column, Line/Area, Pie/Donut, Card, Table/Matrix, Map, Scatter, Treemap, KPI, Slicer, and many more from the marketplace.

**Q6: What is the difference between a report and a dashboard?**
**A:** Report is multi-page, interactive, created in Desktop. Dashboard is single-page, pins visuals from reports, created in Service.

**Q7: What are the different data connectivity modes?**
**A:** Import (loads data), DirectQuery (queries live), Live Connection (connects to existing models), Composite (combination).

**Q8: What is Power Query?**
**A:** Data transformation and preparation tool. Used to clean, reshape, and combine data from various sources before loading to Power BI.

**Q9: What is DAX?**
**A:** Data Analysis Expressions - a formula language for creating custom calculations in Power BI. Similar to Excel formulas but for data models.

**Q10: What is the difference between Import and DirectQuery?**
**A:** Import loads data into memory (fast, limited by memory). DirectQuery queries source directly (slower, unlimited data).

**Q11: What is a Gateway?**
**A:** A bridge between on-premises data sources and Power BI Service. Enables scheduled refresh without moving data to cloud.

**Q12: How do you share a Power BI report?**
**A:** Publish to Service, then share via workspace, app, or direct link. Options depend on licensing (Pro vs Premium).

**Q13: What is the difference between Pro and Premium licensing?**
**A:** Pro is per-user, for sharing and collaboration. Premium is capacity-based, for enterprise features, larger datasets, and AI capabilities.

**Q14: What is a data model?**
**A:** The structure of tables and relationships in your Power BI file. Defines how data is organized and connected for analysis.

**Q15: What is the difference between a calculated column and a measure?**
**A:** Calculated column adds a column to a table (computed at load time). Measure is a calculation (computed at query time, dynamic).

**Q16: What is filter context?**
**A:** The set of filters applied to data model when evaluating a measure. Includes slicers, page filters, visual filters, and DAX filters.

**Q17: What is row context?**
**A:** The current row being evaluated in a calculation. Used in calculated columns and iterator functions (SUMX, AVERAGEX).

**Q18: What is the CALCULATE function?**
**A:** The most important DAX function. Modifies filter context for an expression. Used to apply specific filters to calculations.

**Q19: How do you handle refresh in Power BI?**
**A:** In Service: Settings > Scheduled Refresh. Configure frequency and credentials. Gateway required for on-premises data.

**Q20: What is the difference between cross-filter direction single and bidirectional?**
**A:** Single direction filters one way (dimension to fact). Bidirectional filters both ways. Single is default and better for performance.

**Q21: What is a slicer?**
**A:** A visual filter that allows users to filter data interactively. Supports dropdown, list, date range, and other selection types.

**Q22: What is drill-through?**
**A:** Allows users to right-click a data point and navigate to a detailed page filtered to that data. Useful for summary to detail navigation.

**Q23: What is the difference between a table and matrix visual?**
**A:** Table shows detailed rows. Matrix is like a Pivot Table with row and column grouping, expandable, and supports subtotals.

**Q24: How do you create a date table in Power BI?**
**A:** Use CALENDAR or CALENDARAUTO function in DAX. Or import from source. Must have unique date values for time intelligence.

**Q25: What is the difference between ALL and ALLEXCEPT?**
**A:** ALL removes all filters. ALLEXCEPT removes all filters except specified columns. Used for percentage of total calculations.

**Q26: What is the RELATED function?**
**A:** Retrieves a value from a related table. Works on the "one" side of a relationship. Example: RELATED(Dim_Product[Category]).

**Q27: What is the RELATEDTABLE function?**
**A:** Returns a table of related rows. Works on the "many" side. Example: COUNTROWS(RELATEDTABLE(Fact_Sales)) counts sales for each product.

**Q28: How do you optimize Power BI performance?**
**A:** Reduce model size, optimize DAX, use aggregations, minimize visuals, remove unused columns, use Import mode when possible.

**Q29: What is row-level security (RLS)?**
**A:** Restricts data access based on user identity. Users see only data they're authorized to view. Implemented in Desktop, configured in Service.

**Q30: What is the difference between DAX and M?**
**A:** DAX is for calculations (measures, columns). M is Power Query language for data transformation. Different purposes, different syntax.

---

### Intermediate Power BI Questions (31-80)

**Q31: What is the difference between CALCULATE and FILTER?**
**A:** CALCULATE modifies filter context. FILTER returns a table with rows meeting a condition. CALCULATE is used to apply filters, FILTER defines them.

**Q32: When would you use SUMX instead of SUM?**
**A:** SUMX evaluates an expression for each row before summing. SUM just adds existing values. Use SUMX for row-level calculations like Quantity * Price.

**Q33: What is the RANKX function?**
**A:** Ranks values in a table: RANKX(table, expression, [value], [order], [ties]). Returns rank of a value within a table.

**Q34: How do you calculate Year-to-Date in DAX?**
**A:** Use TOTALYTD: TOTALYTD(expression, dates, [filter], [year_end_date]).

**Q35: What is SAMEPERIODLASTYEAR?**
**A:** Returns dates from the same period last year. Used for year-over-year comparisons: CALCULATE([Sales], SAMEPERIODLASTYEAR(Dates[Date])).

**Q36: What is the difference between single and bidirectional cross-filter?**
**A:** Single filters one direction (dim to fact). Bidirectional filters both ways. Use bidirectional only when necessary for performance.

**Q37: What is the difference between active and inactive relationships?**
**A:** Active relationships are used by default. Inactive relationships exist but aren't used unless activated with USERELATIONSHIP function.

**Q38: How do you handle many-to-many relationships?**
**A:** Options: bridge table, composite models, TREATAS function. Best approach depends on scenario and performance requirements.

**Q39: What is the TREATAS function?**
**A:** Applies a table of values as a filter to a column. Useful for many-to-many relationships and complex filtering scenarios.

**Q40: What is the difference between SUMMARIZE and SUMMARIZECOLUMNS?**
**A:** SUMMARIZE creates a summary table with groups. SUMMARIZECOLUMNS is more efficient and supports filter arguments. Use SUMMARIZECOLUMNS when possible.

**Q41: How do you create a calculated table?**
**A:** In Modeling tab > New Table. Enter DAX expression that returns a table. Used for pre-calculated aggregations or bridge tables.

**Q42: What is the difference between VALUES and DISTINCT?**
**A:** VALUES returns unique values including blanks. DISTINCT returns unique values excluding blanks. Both remove duplicates.

**Q43: What is the FILTER function used for?**
**A:** Returns a table with rows meeting a condition. Used inside CALCULATE to define specific filter conditions.

**Q44: How do you handle division by zero in DAX?**
**A:** Use DIVIDE function: DIVIDE(numerator, denominator, [alternative_result]). Safely handles zero denominator.

**Q45: What is the difference between ISBLANK and =""?**
**A:** ISBLANK checks for actual blank/null values. ="" checks for empty text strings. Different behavior with different data types.

**Q46: What is the SWITCH function?**
**A:** Evaluates an expression against a list of values and returns matching result: SWITCH(expression, value1, result1, value2, result2, ..., [default]).

**Q47: How do you create a hierarchy in Power BI?**
**A:** In Fields pane, drag one field onto another. Creates expandable hierarchy (e.g., Year > Quarter > Month > Day).

**Q48: What is the difference between page level and report level filters?**
**A:** Page level filters affect all visuals on a page. Report level filters affect all visuals across all pages.

**Q49: What is the difference between basic and advanced filters?**
**A:** Basic filters show individual values. Advanced filters support complex conditions (AND/OR, contains, begins with, etc.).

**Q50: How do you create a tooltip page?**
**A:** Create a new page, set it as Tooltip in Page Information. Design tooltip content. Link to visuals in Format > Tooltip.

**Q51: What is the difference between Import and DirectQuery performance?**
**A:** Import is faster (data in memory). DirectQuery is slower (queries source). Use Import for dashboards, DirectQuery for very large datasets.

**Q52: What is query folding?**
**A:** When Power Query translates transformations to source query language (SQL). Improves performance by executing at source.

**Q53: How do you handle errors in Power Query?**
**A:** Replace Errors, Remove Errors, or use try/except in M code. Document errors for data quality tracking.

**Q54: What is the difference between Merge and Append in Power Query?**
**A:** Merge combines columns from tables (like JOIN). Append stacks rows from tables (like UNION).

**Q55: How do you create a parameter in Power Query?**
**A:** Home > Manage Parameters > New Parameter. Define name, type, and value. Use in queries for dynamic filtering.

**Q56: What is the difference between unpivot and pivot in Power Query?**
**A:** Unpivot converts columns to rows (normalizes). Pivot converts rows to columns (denormalizes). Both reshape data.

**Q57: How do you optimize Power Query performance?**
**A:** Remove unnecessary steps, filter early, reduce column count, use query folding, avoid nested queries.

**Q58: What is the difference between group by and summarize?**
**A:** Group By in Power Query aggregates data. SUMMARIZE in DAX creates summary tables. Different tools for different purposes.

**Q59: What is the difference between a theme and manual formatting?**
**A:** Themes apply consistent colors and formatting across all visuals. Manual formatting is visual-by-visual. Themes are easier to maintain.

**Q60: How do you create a custom theme?**
**A:** View > Themes > Browse for themes. Or Format > Theme > Customize current theme. Save as JSON file for reuse.

**Q61: What is the difference between a card and a multi-row card?**
**A:** Card shows a single KPI. Multi-row card shows multiple KPIs in one visual. Use cards for key metrics.

**Q62: What is the difference between a bar and column chart?**
**A:** Column charts have vertical bars (good for time comparison). Bar charts have horizontal bars (good for many categories).

**Q63: When would you use a treemap?**
**A:** Treemaps show hierarchical data as nested rectangles. Use when you need to show part-to-whole relationships with categories.

**Q64: What is the difference between a line and area chart?**
**A:** Line charts show trends. Area charts show trends with emphasis on volume. Area charts fill the space below the line.

**Q65: How do you create a custom visual?**
**A:** Import from marketplace (Visualizations pane > ... > Get more visuals). Or develop using Power BI Visuals SDK.

**Q66: What is the difference between a map and filled map?**
**A:** Map shows points on geography. Filled map (choropleth) shades regions based on values. Filled map is better for regional analysis.

**Q67: What is the difference between a scatter and bubble chart?**
**A:** Scatter shows X-Y relationship. Bubble adds a third variable as bubble size. Both show correlation.

**Q68: When would you use a waterfall chart?**
**A:** Waterfall shows cumulative effect of sequential values. Use for financial analysis (revenue to profit breakdown).

**Q69: What is the difference between a funnel and bar chart?**
**A:** Funnel shows stages in a process (conversion). Bar chart compares categories. Funnel is for sequential processes.

**Q70: How do you add conditional formatting to visuals?**
**A:** Select visual > Format > Data colors >fx. Or use background color, font color, or data bars based on values.

**Q71: What is the difference between page and visual level formatting?**
**A:** Page formatting applies to entire page. Visual formatting applies to specific visual. Visual overrides page settings.

**Q72: How do you create bookmarks?**
**A:** View > Bookmarks Pane > Add. Save current state (filters, visibility, page). Use for navigation or alternative views.

**Q73: What is the difference between bookmark and drill-through?**
**A:** Bookmark saves current view state. Drill-through navigates to filtered detail page. Bookmarks are for navigation, drill-through for analysis.

**Q74: How do you implement row-level security?**
**A:** In Desktop: Modeling > Manage Roles. Create roles with DAX filter expressions. In Service: Assign users to roles.

**Q75: What is the difference between static and dynamic RLS?**
**A:** Static RLS uses fixed DAX filters. Dynamic RLS uses USERPRINCIPALNAME() to filter based on logged-in user.

**Q76: What is the difference between a calculated column and a quick measure?**
**A:** Calculated column is custom DAX in a table. Quick measure is a pre-built calculation created through UI. Quick measures are easier but less flexible.

**Q77: How do you create a quick measure?**
**A:** Right-click field > New quick measure. Or Visualization pane > Quick measures. Select calculation type and parameters.

**Q78: What is the difference between a measure and a calculated table?**
**A:** Measure is a calculation used in visuals. Calculated table is a new table created with DAX. Measures are dynamic; tables are static.

**Q79: What is the difference between ALL and REMOVEFILTERS?**
**A:** ALL removes all filters. REMOVEFILTERS removes filters from specified columns. REMOVEFILTERS is more explicit and recommended.

**Q80: What is the difference between DISTINCTCOUNT and COUNT?**
**A:** DISTINCTCOUNT counts unique values. COUNT counts all non-blank values. Use DISTINCTCOUNT for unique customers, COUNT for orders.

---

### Advanced Power BI Questions (81-150)

**Q81: What is the difference between Star and Snowflake schema?**
**A:** Star has one fact table with dimensions. Snowflake normalizes dimensions into sub-dimensions. Star is simpler and faster; Snowflake saves storage.

**Q82: What is a degenerate dimension?**
**A:** A dimension that exists in the fact table (like Order ID). It's a key without a separate dimension table. Common for transaction-level identifiers.

**Q83: What is a role-playing dimension?**
**A:** A dimension used multiple times in a fact table (like Order Date, Ship Date, Due Date). Use inactive relationships and USERELATIONSHIP.

**Q84: What is a slowly changing dimension (SCD)?**
**A:** Dimension attributes that change over time. Types: Type 1 (overwrite), Type 2 (add new row), Type 3 (add new column).

**Q85: How do you implement SCD Type 2 in Power BI?**
**A:** Use Power Query to add start/end dates. Create relationships using date range logic. Or use DAX to handle historical data.

**Q86: What is a snapshot fact table?**
**A:** A fact table that captures state at a point in time (like daily balances). Different from transaction facts which capture events.

**Q87: What is the difference between additive, semi-additive, and non-additive measures?**
**A:** Additive can be summed across all dimensions (Sales). Semi-additive can be summed across some dimensions (Balance). Non-additive cannot be summed (Rate, Percentage).

**Q88: How do you handle semi-additive measures?**
**A:** Use FIRSTNONBLANK or LASTNONBLANK to get opening/closing balances. Don't sum across time dimension.

**Q89: What is the difference between SUMMARIZE and GROUPBY?**
**A:** SUMMARIZE is more efficient and recommended. GROUPBY is older and can cause performance issues. Use SUMMARIZE.

**Q90: What is the difference between EARLIER and VAR/RETURN?**
**A:** EARLIER references previous row context in calculated columns. VAR/RETURN is clearer and recommended for new DAX code.

**Q91: How do you create a running total in DAX?**
**A:** Use CALCULATE with FILTER and ALL: CALCULATE([Sales], FILTER(ALL(Dates), Dates[Date] <= MAX(Dates[Date]))).

**Q92: What is the difference between TOPN and RANKX?**
**A:** TOPN returns top N rows from a table. RANKX returns rank of a value. Use TOPN for filtering, RANKX for ranking.

**Q93: How do you calculate moving average in DAX?**
**A:** Use AVERAGEX with DATESINPERIOD: AVERAGEX(DATESINPERIOD(Dates[Date], MAX(Dates[Date]), -7, DAY), [Sales]).

**Q94: What is the difference between time intelligence functions?**
**A:** YTD/QTD/MTD for year/quarter/month to date. SAMEPERIODLASTYEAR for YoY comparison. DATESINPERIOD for rolling calculations.

**Q95: How do you handle multiple date tables?**
**A:** Use USERELATIONSHIP to activate inactive relationships. Create measures for each date context (Order Date, Ship Date, etc.).

**Q96: What is the difference between CALCULATE and FILTER in time intelligence?**
**A:** CALCULATE modifies context. FILTER defines the filter condition. Use together: CALCULATE([Sales], DATESYTD(Dates[Date])).

**Q97: What is the difference between MAX and LASTNONBLANK?**
**A:** MAX returns largest value. LASTNONBLANK returns last non-blank value in a column. Use LASTNONBLANK for semi-additive measures.

**Q98: How do you optimize DAX performance?**
**A:** Use variables, avoid CALCULATE in filters, minimize use of ALL, use appropriate functions, test with DAX Studio.

**Q99: What is the difference between DAX Studio and Power BI Desktop?**
**A:** DAX Studio is a separate tool for DAX analysis, performance testing, and optimization. Desktop is for report creation.

**Q100: What is the difference between VertiAQ and DirectQuery?**
**A:** VertiAQ is Power BI's in-memory columnar database (Import mode). DirectQuery queries source directly. VertiAQ is faster; DirectQuery is for live data.

**Q101: How do you handle composite models?**
**A:** Use Import for frequently queried data, DirectQuery for large/real-time data. Manage relationships carefully. Test performance.

**Q102: What is the difference between query storage and cache?**
**A:** Query storage persists DAX queries for performance analysis. Cache stores query results for faster subsequent execution.

**Q103: How do you implement incremental refresh?**
**A:** Define date parameters in Power Query. Configure in Power BI Service. Only refresh new/changed data instead of full refresh.

**Q104: What is the difference between dataflow and dataset?**
**A:** Dataflow is ETL in Power BI Service (Power Query online). Dataset is the semantic model for reporting. Dataflows can feed datasets.

**Q105: How do you optimize large datasets?**
**A:** Reduce columns, use appropriate data types, implement aggregation tables, use Import mode with incremental refresh.

**Q106: What is the difference between a KPI and a card?**
**A:** KPI shows value with goal and trend. Card shows single value. KPIs include status indicator; cards are simpler.

**Q107: How do you create a custom aggregation table?**
**A:** Create a summary table in DAX or Power Query. Define relationships. Use for common queries to improve performance.

**Q108: What is the difference between DAX and Power Query M?**
**A:** DAX is for calculations (measures, columns). M is for data transformation (ETL). Different purposes and syntax.

**Q109: How do you debug DAX formulas?**
**A:** Use variables to break down complex formulas. Use DAX Studio for performance analysis. Test with different filter contexts.

**Q110: What is the difference between a report and a dashboard in Power BI Service?**
**A:** Report is multi-page, interactive. Dashboard is single-page, pins visuals from reports. Reports are for analysis; dashboards for monitoring.

**Q111: How do you implement object-level security?**
**A:** In Power BI Service: Dataset settings > Object-level security. Restrict access to specific tables or columns.

**Q112: What is the difference between workspace and app?**
**A:** Workspace is for collaboration and development. App is for distribution to end users. Apps have a polished interface.

**Q113: How do you schedule refresh in Power BI Service?**
**A:** Dataset settings > Scheduled refresh. Configure frequency, time zone, and credentials. Gateway required for on-premises.

**Q114: What is the difference between personal and enterprise gateway?**
**A:** Personal gateway is for individual use. Enterprise gateway is shared, managed by IT, supports multiple data sources.

**Q115: How do you implement deployment pipelines?**
**A:** Power BI Service > Deployment pipelines. Create stages (Dev, Test, Prod). Promote content between stages.

**Q116: What is the difference between workspace and shared dataset?**
**A:** Workspace contains all content. Shared dataset allows multiple reports to use same data. Shared datasets promote consistency.

**Q117: How do you handle data lineage?**
**A:** Use lineage view in Power BI Service. Shows data sources, datasets, reports, and dashboards. Helps track dependencies.

**Q118: What is the difference between impact and access analysis?**
**A:** Impact analysis shows what's affected by changes. Access analysis shows who has access to content. Both in Service settings.

**Q119: How do you implement composite models?**
**A:** Import frequently queried data, DirectQuery for large/real-time data. Manage relationships carefully. Test performance thoroughly.

**Q120: What is the difference between aggregations and composite models?**
**A:** Aggregations pre-summarize data for performance. Composite models combine Import and DirectQuery. Aggregations are a specific optimization technique.

**Q121: How do you create a date table with fiscal year?**
**A:** Use CALENDAR function with custom dates. Add fiscal year column: FiscalYear = IF(MONTH([Date]) >= 4, YEAR([Date]), YEAR([Date])-1).

**Q122: What is the difference between TOTALYTD and DATESYTD?**
**A:** TOTALYTD is an aggregate function (evaluates expression). DATESYTD returns a table of dates. Use TOTALYTD for calculations.

**Q123: How do you handle blank values in DAX?**
**A:** Use ISBLANK to check. Use COALESCE to substitute: COALESCE([Measure], 0). Or use IF with ISBLANK.

**Q124: What is the difference between BLANK and 0?**
**A:** BLANK is a null value. 0 is a numeric zero. They affect aggregations differently: BLANK is ignored, 0 is included.

**Q125: How do you optimize slicer performance?**
**A:** Use numeric range or date slicers instead of text. Limit distinct values. Use hierarchy slicers. Avoid too many slicers.

**Q126: What is the difference between a slicer and a filter?**
**A:** Slicer is visual, interactive. Filter is in filter pane, less visible. Slicers are better for user interaction.

**Q127: How do you create a what-if parameter?**
**A:** Modeling > New Parameter. Define min, max, increment. Creates a table and slicer for scenario analysis.

**Q128: What is the difference between field parameters and what-if parameters?**
**A:** What-if parameters are for numeric scenarios. Field parameters allow dynamic field selection (measures or dimensions).

**Q129: How do you implement dynamic titles?**
**A:** Create a measure that returns text based on selection. Use the measure in visual title: Measure for title = "Sales for " & SELECTEDVALUE(Dim_Region[Region]).

**Q130: What is the difference between bookmarks and buttons?**
**A:** Bookmarks save state. Buttons trigger actions (navigation, bookmark, back). Use buttons to navigate between bookmarks.

**Q131: How do you create a navigation menu?**
**A:** Use buttons with bookmark actions. Create a bookmark for each page. Link buttons to bookmarks. Use selection pane to manage visibility.

**Q132: What is the difference between selection pane and bookmark pane?**
**A:** Selection pane manages visual visibility. Bookmark pane manages saved states. Use together for interactive dashboards.

**Q133: How do you implement drill-through?**
**A:** Create a detail page. Add drill-through filter in Format > Drill through. Users right-click to navigate to filtered detail.

**Q134: What is the difference between drill-down and drill-through?**
**A:** Drill-down goes deeper in hierarchy (Year > Quarter > Month). Drill-through navigates to a different page with filtered context.

**Q135: How do you create a tooltip page?**
**A:** Create a new page. Set as Tooltip in Page Information. Design content. Link to visuals in Format > Tooltip > Page.

**Q136: What is the difference between page tooltip and report page tooltip?**
**A:** Page tooltip is on the same page. Report page tooltip is a separate page shown on hover. Report page tooltips are more powerful.

**Q137: How do you implement dynamic measures?**
**A:** Create a disconnected table with measure names. Use SWITCH to return appropriate measure based on selection.

**Q138: What is the difference between field parameters and disconnected tables?**
**A:** Field parameters are a newer feature that's easier to use. Disconnected tables with SWITCH are the traditional approach.

**Q139: How do you create a KPI trend?**
**A:** Use KPI visual with trend axis. Or create a line chart with sparklines. Or use DAX to calculate trend direction.

**Q140: What is the difference between KPI and gauge?**
**A:** KPI shows value with status and trend. Gauge shows value against a target range. KPIs are simpler; gauges show progress.

**Q141: How do you implement RLS with Azure AD?**
**A:** Use USERPRINCIPALNAME() in DAX filters. Power BI Service integrates with Azure AD for user identification.

**Q142: What is the difference between static and dynamic RLS?**
**A:** Static RLS uses fixed roles. Dynamic RLS filters based on user identity. Dynamic RLS is more flexible but complex.

**Q143: How do you test RLS?**
**A:** In Desktop: Modeling > View as > Select roles. In Service: Dataset settings > Security > Test as role.

**Q144: What is the difference between RLS and object-level security?**
**A:** RLS restricts row-level data. Object-level security restricts table/column access. Use both for comprehensive security.

**Q145: How do you document a Power BI project?**
**A:** Document data model, relationships, measures, design decisions. Use metadata in DAX comments. Create a data dictionary.

**Q146: What is the difference between best practices and optimization?**
**A:** Best practices are design principles (naming, structure). Optimization is performance tuning (DAX, model size). Both are important.

**Q147: How do you handle version control in Power BI?**
**A:** Use Power BI Project format (export to folder). Use Git for version control. Or use third-party tools like ALM Toolkit.

**Q148: What is the difference between development and production environments?**
**A:** Development is for creating reports. Production is for users. Use deployment pipelines to manage promotion between environments.

**Q149: How do you implement DevOps for Power BI?**
**A:** Use deployment pipelines, CI/CD with Azure DevOps, ALM Toolkit for version control, and automated testing.

**Q150: What are the most important Power BI skills for a developer?**
**A:** DAX, Power Query, Data Modeling, Visualization Design, Performance Optimization, and Business Understanding.

---

## Scenario-Based Questions (50 Questions)

### Excel Scenarios

**Q1: You have a dataset with 1 million rows. How do you analyze it efficiently?**
**A:** Use Power Query for transformation, Pivot Tables for analysis, and avoid volatile functions. Consider breaking into smaller files or using Power BI.

**Q2: A user reports that VLOOKUP is returning #N/A. How do you troubleshoot?**
**A:** Check: data type mismatch, extra spaces (use TRIM), lookup column is first in range, using FALSE for exact match, value exists.

**Q3: You need to combine data from 12 monthly Excel files. How?**
**A:** Use Power Query: Get Data > From Folder. Select folder containing files. Power Query will combine them automatically.

**Q4: How do you create a dynamic chart that updates based on selection?**
**A:** Use named ranges with OFFSET/INDEX, or use Excel Tables, or use Form Controls linked to cells.

**Q5: You need to compare two datasets and find differences. How?**
**A:** Use VLOOKUP/INDEX-MATCH to compare, COUNTIF to identify duplicates, or Power Query to merge and find differences.

**Q6: How do you handle circular references in Excel?**
**A:** Use iterative calculation (File > Options > Formulas > Enable iterative calculation). Or redesign formulas to avoid circularity.

**Q7: You need to create a report that updates automatically. How?**
**A:** Use Power Query for data refresh, Pivot Tables for analysis, and VBA for automation if needed.

**Q8: How do you analyze data by multiple criteria simultaneously?**
**A:** Use SUMIFS/COUNTIFS for multiple conditions, or use Pivot Tables with multiple row/column fields.

**Q9: You need to create a dashboard for non-technical users. How?**
**A:** Use simple charts, clear labels, form controls for interactivity, and conditional formatting for visual cues.

**Q10: How do you handle text data that looks like numbers?**
**A:** Use VALUE() to convert, or Text to Columns, or Power Query to change data types.

---

### Power BI Scenarios

**Q11: You have a model with 10 tables and poor performance. How do you optimize?**
**A:** Review relationships, remove unused columns, optimize DAX, use aggregations, consider composite model, test with DAX Studio.

**Q12: A user needs real-time data in Power BI. How do you implement?**
**A:** Use DirectQuery mode, streaming datasets, or Power BI Embedded with live connection. Consider performance implications.

**Q13: You need to show year-over-year comparison. How?**
**A:** Use SAMEPERIODLASTYEAR or DATEADD function. Create measures for current and previous year, then calculate growth.

**Q14: How do you handle many-to-many relationships in your model?**
**A:** Use bridge table, composite models, or TREATAS function. Document the approach and explain limitations.

**Q15: You need to implement row-level security for 500 users. How?**
**A:** Use dynamic RLS with Azure AD integration. Create a mapping table of users to data access. Test thoroughly.

**Q16: How do you handle data that updates hourly?**
**A:** Use DirectQuery for live data, or Import mode with frequent refresh (Premium allows 48 refreshes/day).

**Q17: You need to combine Import and DirectQuery data. How?**
**A:** Use composite models. Import frequently queried data, DirectQuery for large/real-time data. Manage relationships carefully.

**Q18: How do you optimize DAX that takes 30 seconds to calculate?**
**A:** Use variables, avoid CALCULATE in filters, minimize ALL usage, test with DAX Studio, consider aggregation tables.

**Q19: You need to show data for current user only. How?**
**A:** Implement dynamic RLS using USERPRINCIPALNAME() in DAX filters. Map users to data access in a security table.

**Q20: How do you handle hierarchical data in Power BI?**
**A:** Create hierarchies in the model. Use drill-down in visuals. Use DAX for level-aware calculations.

**Q21: You need to create a parameter-driven report. How?**
**A:** Use What-if parameters for numeric values, Field parameters for dynamic fields, or disconnected tables with SWITCH.

**Q22: How do you implement bookmarks for navigation?**
**A:** Create bookmarks for each view state. Use buttons with bookmark actions. Use selection pane to manage visibility.

**Q23: You need to show top N products but include "Others". How?**
**A:** Use TOPN function in DAX, then use SUMX to calculate "Others" as total minus top N.

**Q24: How do you handle date hierarchies with fiscal year?**
**A:** Create a date table with fiscal columns. Use DAX to calculate fiscal year/quarter/month. Set as date table in model.

**Q25: You need to compare current period with previous period. How?**
**A:** Use DATEADD function: CALCULATE([Sales], DATEADD(Dates[Date], -1, MONTH)) for previous month.

**Q26: How do you optimize a report with 50 visuals?**
**A:** Reduce visuals, use drill-through for details, implement pagination, use aggregations, optimize DAX.

**Q27: You need to show cumulative total that resets each year. How?**
**A:** Use CALCULATE with FILTER and ALL: CALCULATE([Sales], FILTER(ALL(Dates), Dates[Date] <= MAX(Dates[Date]) && YEAR(Dates[Date]) = YEAR(MAX(Dates[Date])))).

**Q28: How do you handle different date formats in your data?**
**A:** Standardize in Power Query. Create a proper date table. Use DAX for date calculations.

**Q29: You need to create a dynamic title that changes with selection. How?**
**A:** Create a measure that returns text based on selected values. Use the measure in visual title.

**Q30: How do you implement drill-through for multiple columns?**
**A:** Add multiple fields to the drill-through filter. Users can right-click on any of those fields to navigate.

**Q31: You need to show running total that resets per category. How?**
**A:** Use CALCULATE with FILTER, ALLEXCEPT to remove filters except category: CALCULATE([Sales], FILTER(ALL(Dates), Dates[Date] <= MAX(Dates[Date]))).

**Q32: How do you handle blank values in visual?**
**A:** Use IF(ISBLANK([Measure]), 0, [Measure]) to show zeros. Or format to show "N/A" for blanks.

**Q33: You need to compare two measures in same visual. How?**
**A:** Use combo chart (column + line). Or use dual-axis. Or create separate measures and use field parameters.

**Q34: How do you implement conditional formatting based on another column?**
**A:** Use rules in Format > Data colors >fx. Select "Based on field" and choose the column to base formatting on.

**Q35: You need to show percentage of total that adds up to 100%. How?**
**A:** Use DIVIDE with CALCULATE and ALL: DIVIDE([Sales], CALCULATE([Sales], ALL(Table))). Format as percentage.

**Q36: How do you handle performance issues with relationships?**
**A:** Use single-direction cross-filter, avoid bidirectional unless necessary, use integer keys, minimize relationship count.

**Q37: You need to create a report for mobile viewing. How?**
**A:** Use Mobile Layout view in Desktop. Design mobile-optimized layouts. Test on mobile devices.

**Q38: How do you implement data refresh for multiple data sources?**
**A:** Configure each data source separately in Service. Set different refresh schedules. Use appropriate credentials for each.

**Q39: You need to show data for specific date range only. How?**
**A:** Use date slicer, or create a measure that checks if date is within range, or use RLS to restrict date access.

**Q40: How do you handle performance with large DirectQuery tables?**
**A:** Use aggregations, reduce cardinality, optimize source queries, use incremental refresh where supported.

**Q41: You need to create a report that works offline. How?**
**A:** Use Import mode (data is cached). Publish to Power BI Mobile for offline access. Or use paginated reports.

**Q42: How do you implement version control for your project?**
**A:** Use Power BI Project format, export to Git, use ALM Toolkit for deployment, implement DevOps practices.

**Q43: You need to show multiple time periods in one visual. How?**
**A:** Use field parameters for period selection, or create measures for each period, or use date hierarchy drill-down.

**Q44: How do you handle user access for sensitive data?**
**A:** Implement RLS, use object-level security, restrict workspace access, use Power BI Premium for advanced security.

**Q45: You need to create a summary that details on click. How?**
**A:** Use drill-through pages. Create summary page with drill-through enabled. Users right-click to navigate to details.

**Q46: How do you optimize for paginated reports?**
**A:** Use appropriate page size, optimize DAX for single page, test print layout, use parameters for filtering.

**Q47: You need to show data from multiple tenants. How?**
**A:** Use Power BI Embedded with multi-tenant architecture, or create separate workspaces per tenant, or use RLS for tenant isolation.

**Q48: How do you implement A/B testing in Power BI?**
**A:** Create different report versions, use deployment pipelines to manage, track usage analytics, compare performance.

**Q49: You need to create a report for both desktop and mobile. How?**
**A:** Design responsive visuals, use mobile layout view, test on both platforms, optimize for different screen sizes.

**Q50: How do you document your Power BI project for handover?**
**A:** Document data model, relationships, measures, design decisions, refresh schedules, security configuration, and user guide.

---

*Next: Section 11 - Resume Preparation*
