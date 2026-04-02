# Workflow Process Discovery Questions

Organized question bank for gathering automation and workflow requirements. Ask in focused rounds (3-5 questions each).

---

## Round 1 — Process Context & Goals

1. What manual process or workflow needs automation or improvement?
2. Who are the key stakeholders involved? (process initiators, approvers, executors, end users)
3. What specific business pain points is this automation meant to solve?
4. How do you define success for this automation? (time savings, accuracy, consistency, scale)
5. How frequently does this process currently run? (hourly, daily, weekly, event-triggered)
6. What's the urgency and business impact of implementing this automation?

## Round 2 — Current Process Flow

1. Walk me through the current process step-by-step from initiation to completion
2. What event or trigger typically starts this process?
3. At each step, who does what and how long does it typically take?
4. Where are the decision points that currently require human judgment?
5. What information or data is needed at each stage of the process?
6. Where do delays, bottlenecks, errors, or inconsistencies typically occur?

## Round 3 — Decision Logic & Business Rules

1. What business rules or criteria govern the decisions in this process?
2. When should the process take different paths? (escalation, different approvers, routing)
3. What conditions determine routing, prioritization, or assignment decisions?
4. Are there any complex conditional logic or multi-criteria decisions?
5. Who has the authority to make decisions at each stage of the process?
6. What exceptions or edge cases require special handling or manual intervention?

## Round 4 — Data & Integration Requirements

1. What data sources are needed to make decisions in this workflow?
2. Which DevRev objects will this workflow interact with? (tickets, accounts, custom objects, users)
3. Are there external systems that need to be integrated or synchronized?
4. What notifications, emails, or communications should be automated?
5. What data should be captured, logged, or updated as the workflow progresses?
6. Are there any compliance, audit trail, or regulatory tracking requirements?

## Round 5 — AI & Automation Opportunities

1. Which decisions could potentially be made by AI vs require human judgment?
2. What classification, analysis, or pattern recognition tasks could be automated?
3. Where would intelligent routing, prioritization, or assignment be valuable?
4. What content generation, summarization, or analysis would be helpful?
5. How should the system handle cases where AI confidence is low?
6. Where do you want to maintain human oversight and control?

---

## Process Type-Specific Questions

### Approval & Review Workflows
- What is the approval hierarchy and who can approve what amounts/types?
- How are approval requests escalated if not responded to within a timeframe?
- What information do approvers need to make their decision?
- Should there be different approval paths based on criteria (amount, type, requester)?
- How are approvals tracked and what audit trail is required?
- What happens when an approver is unavailable (vacation, sick, etc.)?

### Routing & Assignment Workflows
- What criteria determine how items should be routed or assigned?
- How do you handle load balancing and capacity management?
- What skills, expertise, or availability factors should be considered?
- How do you handle escalation if initial assignment doesn't work out?
- What happens during peak loads or when normal assignees are unavailable?
- How do you ensure fair distribution and avoid overloading specific people?

### Data Processing Workflows
- What validation rules should be applied to incoming data?
- How should the system handle incomplete or invalid data?
- What data enrichment or enhancement should be performed?
- Where should processed data be stored or forwarded?
- What data quality checks and error handling are needed?
- How do you handle duplicate detection and resolution?

### Monitoring & Alert Workflows
- What conditions or thresholds should trigger the workflow?
- How frequently should monitoring checks be performed?
- What escalation path should be followed if issues are detected?
- Who should be notified and how (email, Slack, in-app notification)?
- What information should be included in alerts and notifications?
- How do you prevent alert fatigue and ensure important alerts aren't ignored?

### Customer Communication Workflows
- What events should trigger customer communications?
- What types of communications should be automated vs require human review?
- How should communications be personalized based on customer data?
- What approval process is needed for customer-facing content?
- How do you handle customer responses and follow-up communications?
- What compliance considerations apply to customer communications?

---

## AI Integration Assessment Questions

### Classification & Analysis Capabilities
- What patterns or categories should AI help identify?
- What historical data is available to train classification models?
- How accurate does classification need to be for your business requirements?
- What should happen when AI classification confidence is below a threshold?
- Who should review and correct AI classification decisions?

### Content Generation & Summarization
- What types of content should AI help generate (responses, summaries, reports)?
- What tone, style, or format requirements apply to generated content?
- What source information should AI use for content generation?
- What approval or review process should apply to AI-generated content?
- How should AI handle cases where source information is incomplete or unclear?

### Intelligent Routing & Prioritization  
- What factors should AI consider when routing items (skills, capacity, priority)?
- How should AI learn from successful vs unsuccessful routing decisions?
- What business rules should always override AI routing decisions?
- How do you want to handle cases where no clear routing decision can be made?
- What feedback mechanisms will help improve AI routing over time?

### Prediction & Forecasting
- What outcomes or trends would be valuable to predict?
- What historical data and patterns are available for analysis?
- How far in advance do predictions need to be made?
- What actions should be triggered based on predictions?
- How should prediction accuracy be monitored and improved?

---

## Technical & Performance Requirements

### Volume & Scale
- What is the current volume of items processed through this workflow?
- What volume growth do you expect over the next 1-2 years?
- What are your performance requirements for workflow execution time?
- Are there peak usage periods that require special consideration?
- What happens if the workflow can't keep up with incoming volume?

### Integration & Dependencies
- What systems, APIs, or services does this workflow depend on?
- How should the workflow handle failures or unavailability of dependencies?
- What authentication, security, or access control requirements apply?
- Are there rate limits or other constraints on external system interactions?
- What backup or fallback mechanisms are needed for critical integrations?

### Monitoring & Observability
- How do you want to monitor workflow performance and health?
- What metrics and KPIs are important to track?
- What alerts or notifications should be set up for workflow issues?
- How should workflow execution history and audit logs be maintained?
- What reporting and analytics capabilities are needed for workflow data?

### Error Handling & Recovery
- What types of errors or failures do you anticipate?
- How should the workflow respond to different types of errors?
- What retry logic and backoff strategies should be implemented?
- When should errors be escalated to human attention?
- What information should be captured when errors occur for debugging?

---

## Change Management & Adoption

### User Training & Support
- Who will need training on the new automated workflow?
- What documentation or training materials will be needed?
- How will users be supported during the transition period?
- What change management process will be followed for rollout?
- How will you measure and ensure user adoption?

### Process Evolution
- How do you expect this workflow to evolve over time?
- What flexibility is needed to modify the workflow as requirements change?
- Who has authority to request workflow changes?
- What testing and validation process will be used for workflow updates?
- How will you handle workflow versioning and rollback if needed?

### Success Measurement
- What baseline metrics will you capture before implementing automation?
- How will you measure the business impact of the automated workflow?
- What KPIs will indicate whether the workflow is successful?
- How frequently will workflow performance be reviewed and optimized?
- What triggers would indicate a need to modify or replace the workflow?

---

## Validation & Confirmation Questions

### Business Value Validation
- How will this workflow automation improve your business operations?
- What cost savings or efficiency gains do you expect?
- How will this enable your team to focus on higher-value activities?
- What risks are mitigated by implementing this automation?

### Stakeholder Alignment
- Do all affected stakeholders understand and support this automation?
- Have you identified any resistance or concerns about the automation?
- How will you address user concerns about job displacement or process changes?
- What communication plan will you follow for workflow implementation?

### Technical Readiness
- Do you have the technical resources to implement and maintain this workflow?
- Are there any technical constraints or limitations we should be aware of?
- What testing and quality assurance processes will be followed?
- How will you handle workflow maintenance and updates over time?