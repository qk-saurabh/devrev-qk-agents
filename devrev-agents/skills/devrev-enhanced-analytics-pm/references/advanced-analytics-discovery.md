# Advanced Analytics Discovery Questions

Enhanced question bank for sophisticated analytics and business intelligence requirements. Ask in focused rounds (3-5 questions each).

---

## Round 1 — Strategic Context & Business Intelligence Goals

1. What strategic business objectives will this analytics solution directly support?
2. Who are the executive stakeholders and what specific decisions will they make from this data?
3. How does this analytics initiative fit into your broader business intelligence and data strategy?
4. What competitive advantages or unique insights are you seeking to unlock?
5. How will success be measured at both operational and strategic levels?
6. What's the expected ROI or business value from this advanced analytics investment?

## Round 2 — Data Architecture & Multi-Source Integration

1. What custom objects will be central to this analytics solution and how do they relate?
2. What external data sources need integration? (CRM, marketing automation, financial systems, etc.)
3. What is the required data refresh frequency? (real-time streaming, hourly batch, daily updates)
4. Are there data quality, governance, or compliance requirements that must be addressed?
5. What historical data depth is needed and what are the performance implications?
6. How do you currently handle data consistency and validation across these sources?

## Round 3 — Advanced Analytics & Intelligence Requirements

1. What predictive analytics capabilities would provide the most business value?
2. Are there specific trends, patterns, or correlations you need to identify automatically?
3. What benchmark comparisons or goal tracking mechanisms are essential?
4. Should the system provide alerting or threshold monitoring with automated responses?
5. What level of drill-down, filtering, and ad-hoc exploration do users need?
6. Are there any AI or machine learning capabilities you'd like to incorporate?

## Round 4 — Advanced Visualization & User Experience

1. What sophisticated visualization types are needed? (heatmaps, network diagrams, geographic mapping)
2. How should dashboards adapt to different user roles, permissions, and information needs?
3. What mobile, tablet, or responsive design requirements exist for executive access?
4. Are there specific branding, styling, or white-label presentation requirements?
5. How will users navigate between related dashboards, reports, and data exploration tools?
6. What collaborative features are needed? (sharing, commenting, annotation)

## Round 5 — Performance, Scale & Integration Architecture

1. What are your performance requirements for large datasets and concurrent user access?
2. What integration patterns are preferred? (real-time APIs, webhooks, batch processing)
3. Are there specific caching, optimization, or pre-computation strategies to consider?
4. How will data security, access controls, and comprehensive audit trails be managed?
5. What disaster recovery, backup, and business continuity requirements apply?
6. What's your expected growth in data volume and user base over the next 2-3 years?

---

## Executive Dashboard Specific Questions

### Strategic KPI Design
- What are the 5-7 most critical KPIs that executives need to monitor?
- How should period-over-period comparisons be displayed? (MoM, QoQ, YoY)
- What goal targets or benchmarks should be visualized alongside actual performance?
- Are there industry-specific metrics or regulatory reporting requirements?
- How do you want to handle data that's not yet available or has quality issues?

### Executive User Experience
- How frequently will executives access these dashboards? (daily, weekly, monthly)
- What level of detail do executives want vs operational managers?
- Should there be executive summary narratives or automated insights?
- What's the preferred balance between high-level trends and actionable details?
- Are there specific presentation or meeting contexts where this data will be used?

### Decision Support Requirements
- What specific business decisions will be informed by this dashboard data?
- Are there scenario analysis or "what-if" modeling capabilities needed?
- Should the dashboard highlight anomalies, outliers, or areas requiring attention?
- What contextual information helps executives interpret the metrics correctly?
- How should the dashboard guide executives toward the most important insights?

---

## Real-Time Analytics Specific Questions

### Streaming Data Requirements
- Which metrics need real-time updates vs can tolerate batch refresh?
- What's the acceptable latency for real-time data? (seconds, minutes)
- Are there specific events or triggers that should update dashboards immediately?
- How should the system handle temporary data source outages or delays?
- What volume of real-time events do you expect? (per second, minute, hour)

### Alerting & Monitoring
- What thresholds or conditions should trigger automatic alerts?
- Who should receive different types of alerts and through what channels?
- Should alerts include recommended actions or escalation procedures?
- How do you want to handle alert fatigue and ensure important notifications aren't ignored?
- Are there different alert priorities or severity levels needed?

### Operational Response Integration
- Should dashboard alerts automatically trigger workflows or tickets?
- What integration is needed with incident management or response systems?
- How should real-time data influence automated decision-making processes?
- Are there compliance or regulatory requirements for real-time monitoring?
- What audit trail is needed for real-time alerts and responses?

---

## Custom Object Analytics Questions

### Data Model Integration  
- How do your custom objects relate to standard DevRev objects?
- Are there complex many-to-many relationships that need special handling?
- What calculated fields or derived metrics should be computed from custom object data?
- How should historical changes in custom objects be tracked for trend analysis?
- Are there data validation rules that affect analytics calculations?

### Business Logic & Calculations
- What business rules govern how custom object data should be aggregated?
- Are there industry-specific calculations or formulas that need implementation?
- How should missing, null, or invalid data in custom objects be handled?
- Are there seasonal adjustments or normalization factors to apply?
- What level of data granularity is needed for different types of analysis?

### Performance & Optimization
- What's the expected volume of custom object records?
- Are there specific queries or calculations that need optimization?
- How frequently do custom object schemas change and how should analytics adapt?
- Are there archival or data retention policies that affect analytics?
- What indexing or caching strategies will optimize custom object queries?

---

## Multi-Source Integration Questions

### Data Synchronization
- How do you currently ensure data consistency across different systems?
- What happens when the same entity exists in multiple systems with different data?
- How should conflicts or discrepancies between data sources be resolved?
- Are there master data management practices or golden record concepts to follow?
- What data lineage and provenance tracking is needed for audit purposes?

### Cross-System Analysis
- What cross-system correlations or relationships need to be established?
- How should attribution work when data comes from multiple sources?
- Are there timing or sequencing considerations for multi-source analysis?
- What common identifiers or keys link records across different systems?
- How should the analytics handle when external systems are unavailable?

### Integration Maintenance  
- Who is responsible for maintaining different data source integrations?
- How will you detect and handle changes in external system APIs or schemas?
- What testing and validation processes ensure integration quality over time?
- Are there service level agreements with external data providers?
- How should the system degrade gracefully when some data sources are unavailable?

---

## Advanced Visualization Questions

### Complex Chart Requirements
- Are there specific industry-standard chart types or visualizations needed?
- What geographic or spatial data visualization capabilities are required?
- Are network diagrams, relationship mapping, or hierarchical visualizations needed?
- What interactive capabilities are essential? (drill-down, cross-filtering, brushing)
- Are there accessibility requirements for visualization design?

### User Customization
- What level of dashboard customization should different user roles have?
- Should users be able to create their own views, filters, or calculated metrics?
- Are there governance controls needed on user-created content?
- How should personal customizations be shared or promoted to organization-wide use?
- What training or support will users need for advanced visualization features?

### Mobile & Responsive Design
- What specific mobile use cases or scenarios need to be supported?
- Are there offline or limited connectivity scenarios to consider?
- What's the minimum screen size or device capability that must be supported?
- Are there touch interface or gesture-based interaction requirements?
- How should complex desktop visualizations be adapted for mobile consumption?

---

## Performance & Scalability Questions

### Current & Projected Scale
- What's your current data volume across all sources? (records, storage size)
- How many concurrent dashboard users do you expect during peak usage?
- What's your projected growth rate for data volume and user base?
- Are there seasonal or cyclical patterns in usage or data volume?
- What geographic distribution of users needs to be supported?

### Performance Requirements
- What are acceptable dashboard loading times for different user scenarios?
- Are there specific query response time requirements for interactive features?
- What's the maximum acceptable latency for real-time data updates?
- Are there bandwidth or network connectivity constraints to consider?
- What performance degradation is acceptable during peak usage periods?

### Infrastructure & Resources
- What existing infrastructure or cloud platforms should be leveraged?
- Are there specific technology stack preferences or organizational standards?
- What monitoring and observability capabilities need to be included?
- How should the system handle capacity planning and auto-scaling?
- What disaster recovery and business continuity requirements apply?

---

## Governance & Compliance Questions

### Data Governance
- What data classification, sensitivity, or privacy levels apply?
- Are there specific data retention or deletion requirements?
- What audit logging and compliance reporting capabilities are needed?
- How should data access be controlled and monitored?
- Are there data residency or geographic restrictions to consider?

### User Access & Permissions
- What role-based access control model should be implemented?
- Are there row-level security requirements based on user attributes?
- How should administrative privileges and system configuration be controlled?
- What approval processes are needed for granting or changing access?
- Are there external user or partner access requirements?

### Change Management
- What approval processes are needed for dashboard or analytics changes?
- How should version control and rollback capabilities be handled?
- What testing and validation processes must be followed for changes?
- Who has authority to modify calculations, KPIs, or business logic?
- How should users be notified of changes that affect their dashboards?