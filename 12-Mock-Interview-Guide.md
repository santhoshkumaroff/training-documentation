# SECTION 12: MOCK INTERVIEW GUIDE

## Complete Interview Preparation Guide

---

## 12.1 HR Interview Questions

### Common HR Questions with Answers

**Q1: Tell me about yourself.**
**A:** "I'm a data analyst with a passion for turning raw data into actionable insights. I recently completed my [degree/certification] where I developed strong skills in Excel, Power BI, and SQL. In my [project/internship], I created dashboards that helped reduce reporting time by 40%. I'm excited about this role because it aligns with my goal of using data to drive business decisions."

**Q2: Why do you want to work here?**
**A:** "I've followed [Company] and admire your commitment to data-driven decision making. Your recent [initiative/product] shows you value analytics. I want to contribute my skills in a company where data is central to strategy, and I believe my Excel and Power BI expertise can help your team deliver better insights faster."

**Q3: What are your strengths?**
**A:** "My greatest strength is attention to detail. When working with data, I ensure accuracy through systematic validation. I'm also strong at translating technical findings into business language that stakeholders can act on. Additionally, I'm a quick learner who stays current with new tools and techniques."

**Q4: What are your weaknesses?**
**A:** "I sometimes spend too much time perfecting reports. I've learned to set time limits and focus on what's 'good enough' for the audience. I also actively seek feedback to ensure my work meets expectations without over-engineering."

**Q5: Where do you see yourself in 5 years?**
**A:** "In 5 years, I see myself as a senior data analyst or BI developer, leading analytics projects and mentoring junior team members. I want to deepen my expertise in advanced analytics and machine learning while contributing to strategic business decisions."

**Q6: Why should we hire you?**
**A:** "You should hire me because I bring a combination of technical skills and business understanding. I can not only build dashboards but also explain what the data means for the business. My projects demonstrate I can deliver results, and I'm eager to bring that same dedication to your team."

**Q7: What is your greatest achievement?**
**A:** "My greatest achievement was creating an automated reporting system that saved the team 15 hours per week. I identified manual processes, designed a Power BI solution with automated refresh, and trained the team on using it. This allowed them to focus on analysis instead of data collection."

**Q8: How do you handle pressure?**
**A:** "I handle pressure by prioritizing tasks and breaking large projects into manageable steps. When facing tight deadlines, I focus on delivering the most critical elements first and communicate proactively about progress. I've found that staying organized and maintaining clear communication helps manage expectations."

**Q9: What are your salary expectations?**
**A:** "Based on my research of similar roles in this area and my skills in Excel, Power BI, and data analysis, I'm looking for a range of [research market rate]. I'm open to discussion and more interested in finding the right fit than a specific number."

**Q10: Do you have any questions for us?**
**A:** Yes, ask about:
- Team structure and how the role fits
- Tools and technologies used
- Opportunities for growth and learning
- Current challenges the team is facing
- Success metrics for the role

---

## 12.2 Technical Interview Questions

### Excel Technical Questions

**Q1: Walk me through how you would build a sales dashboard in Excel.**
**A:** "I'd start by importing data using Power Query and cleaning it. Then I'd create a data model with relationships. I'd build Pivot Tables for analysis, create charts for visualization, add slicers for interactivity, and format everything professionally. I'd include KPI cards, trend charts, and detailed tables."

**Q2: How would you handle a dataset with 1 million rows in Excel?**
**A:** "I'd use Power Query for transformation, avoid volatile functions, use Pivot Tables instead of formulas where possible, and consider breaking data into summary sheets. If performance is critical, I'd recommend Power BI for larger datasets."

**Q3: Explain the difference between SUMIF and SUMIFS with an example.**
**A:** "SUMIF checks one condition: =SUMIF(Region,"North",Sales). SUMIFS checks multiple: =SUMIFS(Sales,Region,"North",Category,"Electronics"). SUMIFS is more versatile and works with multiple criteria ranges."

**Q4: How would you create a dynamic dashboard that updates based on user selection?**
**A:** "I'd use Form Controls linked to cells, create formulas that reference those cells, use Pivot Tables with Slicers, and build charts that update automatically. Data Validation dropdowns can also drive dynamic calculations."

**Q5: Explain INDEX-MATCH and why it's better than VLOOKUP.**
**A:** "INDEX-MATCH: =INDEX(ReturnColumn,MATCH(LookupValue,LookupColumn,0)). It's better because it can look in any direction (left/right), has dynamic column references, and better performance with large datasets."

---

### Power BI Technical Questions

**Q6: Explain your approach to data modeling in Power BI.**
**A:** "I follow star schema design: central fact table with dimension tables. I identify grain, define relationships (prefer 1:many), use integer keys, create a date table, and document everything. I optimize for query performance while maintaining usability."

**Q7: How would you calculate year-over-year growth in DAX?**
**A:** "I'd create: Sales SPLY = CALCULATE([Total Sales], SAMEPERIODLASTYEAR(Dates[Date])), then YoY Growth = DIVIDE([Total Sales] - [Sales SPLY], [Sales SPLY], 0). I'd format as percentage and handle edge cases."

**Q8: What is the difference between CALCULATE and FILTER?**
**A:** "CALCULATE modifies filter context for an expression. FILTER returns a table with rows meeting a condition. CALCULATE is used to apply filters; FILTER defines what those filters are. They often work together."

**Q9: How do you optimize a slow Power BI report?**
**A:** "I'd check: model size, remove unused columns, optimize DAX (use variables, avoid CALCULATE in filters), use aggregations, reduce visuals, test with DAX Studio, and consider composite models for large datasets."

**Q10: Explain row-level security and when you'd use it.**
**A:** "RLS restricts data access based on user identity. I'd use it when different users should see different data subsets (e.g., regional managers see only their region). I'd implement dynamic RLS using USERPRINCIPALNAME() and test thoroughly."

---

## 12.3 Scenario-Based Questions

**Scenario 1: You receive data with errors. What do you do?**
**A:** "First, I'd identify the types of errors (missing values, duplicates, format issues). Then I'd document them, assess impact, and decide on approach: remove, impute, or flag. I'd use Power Query for systematic cleaning and document all steps for reproducibility."

**Scenario 2: A stakeholder wants a dashboard but can't define requirements.**
**A:** "I'd start with discovery questions: What decisions will this support? Who's the audience? What metrics matter most? Then I'd create a wireframe, get feedback, build incrementally, and iterate based on usage."

**Scenario 3: Your dashboard shows different numbers than the source system.**
**A:** "I'd verify data types, check for filters, validate calculations, trace data lineage, and compare at each step. I'd document findings and implement validation checks to prevent future discrepancies."

**Scenario 4: You're asked to build a report with conflicting requirements.**
**A:** "I'd document both requirements, identify the conflicts, discuss with stakeholders to understand priorities, propose a solution that addresses core needs, and get agreement before proceeding."

**Scenario 5: A user says the report is too slow.**
**A:** "I'd identify the bottleneck (DAX, data model, visuals), check refresh times, optimize DAX with variables, reduce model size, use aggregations, and test improvements with the user."

---

## 12.4 Interview Day Tips

### Before the Interview

- Research the company and role
- Review your resume and projects
- Prepare questions to ask
- Test your technology (if virtual)
- Bring copies of your resume

### During the Interview

- Listen carefully to questions
- Take a moment to think before answering
- Use the STAR method (Situation, Task, Action, Result)
- Be honest about what you don't know
- Show enthusiasm for learning

### After the Interview

- Send a thank-you email within 24 hours
- Follow up if you haven't heard back
- Reflect on areas for improvement
- Continue learning and practicing

---

*Next: Section 13 - Industry Best Practices*
