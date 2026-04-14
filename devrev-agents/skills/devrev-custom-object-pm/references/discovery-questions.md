# Custom Object Discovery Questions

Organized question bank for gathering custom object requirements. Ask in focused rounds (3-5 questions each).

---

## Round 1 — Business Context & Purpose

1. What business process or entity needs to be tracked with custom objects?
2. Who are the primary users who will create, update, and view these objects?
3. How does this fit into your current DevRev workflow and processes?
4. What business decisions or insights do you need from this data?
5. What's the expected scale? (dozens, hundreds, thousands of records)
6. What's driving the need for custom objects vs using existing DevRev objects?

## Round 2 — Core Data & Fields

1. What are the 5-10 most essential fields that must be captured?
2. Which fields are absolutely required vs nice-to-have?
3. What types of information need storage? (text, numbers, dates, categories, files)
4. Are there any calculated or derived fields that should auto-populate?
5. What validation rules or business constraints need to be enforced?
6. Are there any fields that should be standardized across your organization?

## Round 3 — Relationships & Integration

1. How should these objects connect to existing DevRev objects? (accounts, tickets, users, conversations)
2. Are there parent/child or hierarchical relationships within the custom objects?
3. Do you need many-to-many relationships between different object types?
4. What external systems need to sync data with these objects?
5. Should creating/updating these objects trigger workflows or notifications?
6. Are there any compliance, audit, or regulatory tracking requirements?

## Round 4 — User Experience & Workflows

1. How will users typically create these objects? (manual forms, bulk import, API integration)
2. What search, filter, and sorting capabilities are most important?
3. Do different user roles need different views or permissions on the data?
4. What notifications or alerts should be sent when objects are created/updated?
5. How will this data be used in reports, dashboards, or analytics?
6. Are there any approval workflows needed for creating or modifying objects?

## Round 5 — Technical Requirements & Constraints

1. Are there performance requirements given your expected data volume?
2. What integrations with external systems are planned or required?
3. What security, privacy, or access control requirements apply?
4. What's your timeline for implementation and user rollout?
5. Do you need to migrate existing data from other systems?
6. Are there any technical constraints or compatibility requirements?

---

## Industry-Specific Follow-up Questions

### Sales & CRM Objects
- Which sales process stages need to be tracked in the pipeline?
- How do you handle lead qualification and scoring?
- What territory or quota management features are needed?
- How do you track competitor information and win/loss analysis?
- What commission or incentive calculations need to be supported?

### Marketing Objects
- What types of campaigns do you run? (email, social, events, content)
- How do you track campaign attribution and ROI?
- What lead generation and nurturing processes need support?
- How do you manage marketing budgets and spend tracking?
- What audience segmentation and targeting capabilities are needed?

### Operations & Project Management
- What approval workflows and sign-off processes are required?
- How do you track project phases, milestones, and deliverables?
- What resource allocation and capacity planning features are needed?
- How do you handle change requests and scope modifications?
- What reporting and status communication is required?

### Customer Success Objects
- How do you define and track customer health scores?
- What renewal and expansion opportunity processes need support?
- How do you manage onboarding and implementation milestones?
- What customer feedback and satisfaction tracking is needed?
- How do you coordinate across multiple customer success team members?

### Finance & Contracts
- What approval hierarchies and authorization levels are required?
- How do you track contract terms, renewals, and amendments?
- What revenue recognition and billing processes need support?
- How do you handle multiple currencies and pricing models?
- What audit trails and compliance documentation is required?

### HR & Employee Management
- What employee lifecycle stages need to be tracked?
- How do you manage skills, certifications, and training records?
- What performance review and goal tracking processes are needed?
- How do you handle organizational changes and reporting structures?
- What compensation and benefits tracking is required?

---

## Common Data Model Patterns

### Master Data Objects
- **Purpose**: Reference data used across the organization
- **Examples**: Products, locations, categories, vendors
- **Key Questions**:
  - Who is responsible for maintaining this master data?
  - How often does this reference data change?
  - What happens when reference data is retired or archived?
  - How do you ensure data consistency across systems?

### Transactional Objects
- **Purpose**: Records of business transactions and activities
- **Examples**: Orders, invoices, campaigns, projects
- **Key Questions**:
  - What is the complete lifecycle from creation to completion?
  - What approval or workflow stages are required?
  - How are amendments and changes handled?
  - What historical tracking and audit trail is needed?

### Relationship Objects
- **Purpose**: Connect and manage relationships between entities
- **Examples**: Account contacts, product bundles, team assignments
- **Key Questions**:
  - What is the nature of the relationship? (one-to-many, many-to-many)
  - Are there attributes specific to the relationship itself?
  - How do you handle relationship lifecycle? (active, inactive, expired)
  - What happens when one side of the relationship is deleted?

### Configuration Objects
- **Purpose**: Settings and configurations that control behavior
- **Examples**: Pricing rules, workflow definitions, system settings
- **Key Questions**:
  - Who has permission to modify these configurations?
  - How do configuration changes get tested and approved?
  - What's the impact of configuration changes on existing data?
  - How do you track configuration change history?

---

## Validation & Confirmation Questions

### Business Value Validation
- How will you measure the success of implementing these custom objects?
- What business process improvements do you expect to see?
- How will this reduce manual work or improve efficiency?
- What decisions will be easier to make with this data?

### User Adoption Planning  
- How will you train users on the new custom objects?
- What change management process will you follow?
- How will you encourage adoption and proper usage?
- What support will be available for users during rollout?

### Technical Feasibility Check
- Do you have the technical resources to implement and maintain this?
- Are there any integration challenges we should be aware of?
- How will you handle data quality and consistency?
- What backup and disaster recovery considerations apply?

### Future Evolution Planning
- How do you expect these objects to evolve over the next 1-2 years?
- What additional features or capabilities might be needed later?
- How will you handle schema changes and data migration in the future?
- What other systems or processes might need to integrate later?