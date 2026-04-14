# DevRev Workflow Templates

## Template Categories

### 1. AI-Powered Classification Workflows

#### Intelligent Ticket Classifier
**Use Case**: Automatically categorize tickets with high accuracy and human oversight for edge cases.

```json
{
  "description": "AI-powered ticket classification with confidence-based routing and human fallback",
  "serialization_version": "1.0.0",
  "title": "Smart Ticket Classifier",
  "steps": [
    {
      "name": "Ticket Created",
      "operation": {"namespace": "devrev", "slug": "ticket_created"},
      "reference_key": "trigger_1",
      "next_steps": [{"next_step_reference_key": "ai_classifier", "port_name": "output"}],
      "ui_metadata": {"position": {"x": 0, "y": 0}}
    },
    {
      "name": "AI Classification Analysis",
      "operation": {"namespace": "devrev", "slug": "ask_ai"},
      "reference_key": "ai_classifier",
      "input_values": [{
        "port_name": "input",
        "fields": [{
          "name": "ai_input",
          "value": {
            "type": 5,
            "value": "Classify this support ticket into one of these categories:\n\n**Categories:**\n1. Technical Issue - bugs, errors, system failures\n2. Feature Request - new functionality requests\n3. General Support - questions, how-to, guidance\n4. Billing/Account - payment, subscription, account issues\n\n**Ticket Information:**\nTitle: {% expr $get('trigger_1', 'output').title %}\nDescription: {% expr $get('trigger_1', 'output').body %}\nCustomer Tier: {% expr $get('trigger_1', 'output').rev_org.type %}\n\n**Required Response Format:**\nClassification: [Category Name]\nConfidence: [High/Medium/Low]\nReasoning: [1-2 sentence explanation]\nUrgency: [Critical/High/Medium/Low]\nRecommended Team: [Team name]"
          }
        }]
      }],
      "next_steps": [
        {"next_step_reference_key": "confidence_check", "port_name": "output"},
        {"next_step_reference_key": "ai_error_fallback", "port_name": "error"}
      ],
      "ui_metadata": {"position": {"x": 200, "y": 0}}
    },
    {
      "name": "Check AI Confidence",
      "operation": {"namespace": "devrev", "slug": "if_else"},
      "reference_key": "confidence_check",
      "input_values": [{
        "port_name": "input",
        "fields": [{
          "name": "condition",
          "value": {
            "type": 1,
            "value": {
              "conditions": [{
                "operands": [
                  {"type": "jsonata_expression", "value": "$get('ai_classifier', 'output').ai_output"},
                  {"type": "literal", "value": "High"}
                ],
                "operator": "contains"
              }]
            }
          }
        }]
      }],
      "next_steps": [
        {"port_name": "true", "next_step_reference_key": "auto_categorize"},
        {"port_name": "false", "next_step_reference_key": "human_review"}
      ],
      "ui_metadata": {"position": {"x": 400, "y": 0}}
    },
    {
      "name": "Auto-Categorize High Confidence",
      "operation": {"namespace": "devrev", "slug": "update_ticket"},
      "reference_key": "auto_categorize",
      "input_values": [{
        "port_name": "input",
        "fields": [
          {
            "name": "id",
            "value": {"type": 3, "value": "$get('trigger_1', 'output').id"}
          },
          {
            "name": "subtype",
            "value": {"type": 5, "value": "{% if $contains($get('ai_classifier', 'output').ai_output, 'Technical Issue') %}technical_issue{% elif $contains($get('ai_classifier', 'output').ai_output, 'Feature Request') %}feature_request{% else %}general_support{% endif %}"}
          }
        ]
      }],
      "next_steps": [{"next_step_reference_key": "add_ai_comment"}],
      "ui_metadata": {"position": {"x": 300, "y": 150}}
    },
    {
      "name": "Flag for Human Review",
      "operation": {"namespace": "devrev", "slug": "update_ticket"},
      "reference_key": "human_review", 
      "input_values": [{
        "fields": [
          {
            "name": "id",
            "value": {"type": 3, "value": "$get('trigger_1', 'output').id"}
          },
          {
            "name": "stage",
            "value": {"type": 1, "value": "needs_classification"}
          }
        ]
      }],
      "next_steps": [{"next_step_reference_key": "assign_reviewer"}],
      "ui_metadata": {"position": {"x": 500, "y": 150}}
    }
  ]
}
```

---

### 2. Multi-Stage Knowledge Creation Workflows

#### Automated KB Article Generator
**Use Case**: Create comprehensive knowledge base articles from ticket patterns and resolutions.

```json
{
  "description": "Multi-stage AI workflow that analyzes ticket patterns, identifies knowledge gaps, and generates KB articles",
  "title": "Intelligent KB Article Creator", 
  "steps": [
    {
      "name": "Ticket Resolved",
      "operation": {"namespace": "devrev", "slug": "work_updated"},
      "reference_key": "resolved_trigger",
      "input_values": [{
        "fields": [{
          "name": "stage_filter",
          "value": {"type": 1, "value": "resolved"}
        }]
      }],
      "next_steps": [{"next_step_reference_key": "search_similar_tickets"}]
    },
    {
      "name": "Find Similar Historical Tickets",
      "operation": {"namespace": "devrev", "slug": "hybrid_search"},
      "reference_key": "search_similar_tickets",
      "input_values": [{
        "fields": [
          {
            "name": "query",
            "value": {"type": 5, "value": "{% expr $get('resolved_trigger', 'output').title %} {% expr $get('resolved_trigger', 'output').body | truncate(200) %}"}
          },
          {
            "name": "namespace",
            "value": {"type": 1, "value": "ticket"}
          },
          {
            "name": "limit",
            "value": {"type": 2, "value": 20}
          },
          {
            "name": "filters",
            "value": {"type": 6, "value": {"stage": ["resolved", "closed"]}}
          }
        ]
      }],
      "next_steps": [{"next_step_reference_key": "search_existing_kb"}]
    },
    {
      "name": "Search Existing KB Articles",
      "operation": {"namespace": "devrev", "slug": "hybrid_search"},
      "reference_key": "search_existing_kb",
      "input_values": [{
        "fields": [
          {
            "name": "query", 
            "value": {"type": 5, "value": "{% expr $get('resolved_trigger', 'output').title %} solution troubleshooting"}
          },
          {
            "name": "namespace",
            "value": {"type": 1, "value": "article"}
          },
          {
            "name": "limit",
            "value": {"type": 2, "value": 10}
          }
        ]
      }],
      "next_steps": [{"next_step_reference_key": "analyze_patterns"}]
    },
    {
      "name": "AI Pattern Analysis",
      "operation": {"namespace": "devrev", "slug": "ask_ai"},
      "reference_key": "analyze_patterns",
      "input_values": [{
        "fields": [{
          "name": "ai_input",
          "value": {
            "type": 5,
            "value": "Analyze ticket patterns to identify knowledge gaps:\n\n**Current Resolved Ticket:**\nTitle: {% expr $get('resolved_trigger', 'output').title %}\nResolution: {% expr $get('resolved_trigger', 'output').resolution_summary %}\n\n**Similar Historical Tickets:**\n{% expr $get('search_similar_tickets', 'output') %}\n\n**Existing KB Articles:**\n{% expr $get('search_existing_kb', 'output') %}\n\n**Analysis Required:**\n1. Is this a recurring issue? (Count: X similar tickets in last 6 months)\n2. Do existing KB articles adequately cover this issue?\n3. What knowledge gaps exist?\n4. Would a new KB article reduce future tickets?\n\n**Response Format:**\nRecommendation: CREATE_ARTICLE | UPDATE_EXISTING | NO_ACTION_NEEDED\nConfidence: High/Medium/Low  \nGap Summary: [What's missing from current documentation]\nImpact Score: 1-10 (based on ticket frequency and customer impact)"
          }
        }]
      }],
      "next_steps": [{"next_step_reference_key": "kb_decision"}]
    }
  ]
}
```

---

### 3. Approval & Escalation Workflows

#### Multi-Level Approval Process
**Use Case**: Content approval with automatic escalation and deadline management.

```json
{
  "description": "Hierarchical approval workflow with timeout escalation and parallel review capabilities",
  "title": "Smart Approval Pipeline",
  "steps": [
    {
      "name": "Content Submitted for Approval",
      "operation": {"namespace": "devrev", "slug": "work_created"},
      "reference_key": "approval_request",
      "input_values": [{
        "fields": [{
          "name": "work_type_filter",
          "value": {"type": 1, "value": "content_review"}
        }]
      }],
      "next_steps": [{"next_step_reference_key": "determine_approval_level"}]
    },
    {
      "name": "Determine Required Approval Level",
      "operation": {"namespace": "devrev", "slug": "ask_ai"},
      "reference_key": "determine_approval_level",
      "input_values": [{
        "fields": [{
          "name": "ai_input",
          "value": {
            "type": 5,
            "value": "Determine approval requirements for this content:\n\nContent Type: {% expr $get('approval_request', 'output').custom_fields.tnt__content_type %}\nBusiness Impact: {% expr $get('approval_request', 'output').custom_fields.tnt__business_impact %}\nCustomer Facing: {% expr $get('approval_request', 'output').custom_fields.tnt__customer_facing %}\nCompliance Risk: {% expr $get('approval_request', 'output').custom_fields.tnt__compliance_risk %}\n\n**Approval Levels:**\n- STANDARD: Team lead approval only\n- ELEVATED: Team lead + Department head  \n- CRITICAL: Full executive approval chain\n\n**Decision Criteria:**\n- Customer-facing + High business impact = ELEVATED\n- Compliance risk = CRITICAL\n- Internal content = STANDARD\n\nResponse: [STANDARD|ELEVATED|CRITICAL]"
          }
        }]
      }],
      "next_steps": [{"next_step_reference_key": "approval_routing"}]
    },
    {
      "name": "Route Based on Approval Level", 
      "operation": {"namespace": "devrev", "slug": "router"},
      "reference_key": "approval_routing",
      "input_values": [{
        "fields": [{
          "name": "routing_conditions",
          "value": {
            "type": 6,
            "value": {
              "routes": [
                {
                  "condition": {"contains": ["$get('determine_approval_level', 'output').ai_output", "STANDARD"]},
                  "target": "standard_approval"
                },
                {
                  "condition": {"contains": ["$get('determine_approval_level', 'output').ai_output", "ELEVATED"]}, 
                  "target": "elevated_approval"
                },
                {
                  "condition": {"contains": ["$get('determine_approval_level', 'output').ai_output", "CRITICAL"]},
                  "target": "critical_approval"
                }
              ]
            }
          }
        }]
      }]
    }
  ]
}
```

---

### 4. Customer Onboarding Automation

#### Smart Customer Onboarding Journey
**Use Case**: Personalized onboarding based on customer profile and usage patterns.

```json
{
  "description": "Adaptive customer onboarding with personalized content and milestone tracking",
  "title": "Intelligent Customer Onboarding",
  "steps": [
    {
      "name": "New Account Created",
      "operation": {"namespace": "devrev", "slug": "account_created"},
      "reference_key": "new_account",
      "next_steps": [{"next_step_reference_key": "analyze_customer_profile"}]
    },
    {
      "name": "Analyze Customer Profile",
      "operation": {"namespace": "devrev", "slug": "ask_ai"}, 
      "reference_key": "analyze_customer_profile",
      "input_values": [{
        "fields": [{
          "name": "ai_input",
          "value": {
            "type": 5,
            "value": "Create personalized onboarding plan:\n\n**Customer Information:**\nCompany Size: {% expr $get('new_account', 'output').custom_fields.tnt__company_size %}\nIndustry: {% expr $get('new_account', 'output').custom_fields.tnt__industry %}\nUse Case: {% expr $get('new_account', 'output').custom_fields.tnt__primary_use_case %}\nTechnical Maturity: {% expr $get('new_account', 'output').custom_fields.tnt__tech_maturity %}\n\n**Onboarding Paths:**\n1. QUICK_START: Small teams, simple use case\n2. GUIDED_SETUP: Medium complexity, some customization\n3. WHITE_GLOVE: Enterprise, complex requirements\n\n**Deliverables:**\nRecommended Path: [QUICK_START|GUIDED_SETUP|WHITE_GLOVE]\nKey Milestones: [List 3-5 specific goals]\nContent Sequence: [Ordered list of materials]\nCheck-in Schedule: [Timeline for follow-ups]\nSuccess Criteria: [How to measure progress]"
          }
        }]
      }],
      "next_steps": [{"next_step_reference_key": "create_onboarding_plan"}]
    }
  ]
}
```

---

### 5. Custom Object Integration Workflows

#### Campaign Performance Monitoring
**Use Case**: Monitor marketing campaigns and trigger actions based on performance thresholds.

```json
{
  "description": "Automated campaign monitoring with performance-based optimizations and alerts",
  "title": "Campaign Performance Monitor",
  "steps": [
    {
      "name": "Daily Campaign Review",
      "operation": {"namespace": "devrev", "slug": "schedule"},
      "reference_key": "daily_trigger",
      "input_values": [{
        "fields": [{
          "name": "cron_expression", 
          "value": {"type": 1, "value": "0 9 * * *"}
        }]
      }],
      "next_steps": [{"next_step_reference_key": "fetch_active_campaigns"}]
    },
    {
      "name": "Fetch Active Campaigns",
      "operation": {"namespace": "devrev", "slug": "list_custom_objects"},
      "reference_key": "fetch_active_campaigns",
      "input_values": [{
        "fields": [
          {
            "name": "leaf_type",
            "value": {"type": 1, "value": "campaign"}
          },
          {
            "name": "filters",
            "value": {
              "type": 6,
              "value": {
                "tnt__status": "active",
                "tnt__end_date": {"gte": "{% expr $now() | strftime('%Y-%m-%d') %}"}
              }
            }
          }
        ]
      }],
      "next_steps": [{"next_step_reference_key": "analyze_performance"}]
    },
    {
      "name": "AI Performance Analysis",
      "operation": {"namespace": "devrev", "slug": "ask_ai"},
      "reference_key": "analyze_performance", 
      "input_values": [{
        "fields": [{
          "name": "ai_input",
          "value": {
            "type": 5,
            "value": "Analyze campaign performance and recommend actions:\n\n**Active Campaigns:**\n{% for campaign in $get('fetch_active_campaigns', 'output').campaigns %}\nCampaign: {% expr campaign.display_id %}\nBudget Spent: {% expr campaign.custom_fields.tnt__budget_spent %} / {% expr campaign.custom_fields.tnt__total_budget %}\nROI: {% expr campaign.custom_fields.tnt__current_roi %}%\nConversion Rate: {% expr campaign.custom_fields.tnt__conversion_rate %}%\nDays Remaining: {% expr campaign.custom_fields.tnt__days_remaining %}\n{% endfor %}\n\n**Analysis Required:**\n1. Identify underperforming campaigns (ROI < 15%)\n2. Flag budget overruns (>80% spent with <20% time remaining)\n3. Highlight high performers for scaling\n4. Recommend optimizations\n\n**Response Format:**\nUNDERPERFORMING: [List campaign IDs with reasons]\nBUDGET_ALERTS: [List campaigns approaching limits]\nTOP_PERFORMERS: [List successful campaigns]\nACTIONS_REQUIRED: [Specific recommendations]"
          }
        }]
      }],
      "next_steps": [{"next_step_reference_key": "performance_routing"}]
    }
  ]
}
```

---

### 6. Support Escalation Workflows

#### Intelligent Support Escalation
**Use Case**: Smart routing based on customer tier, issue complexity, and team capacity.

```json
{
  "description": "AI-powered support escalation with load balancing and SLA management",
  "title": "Smart Support Escalation Engine",
  "steps": [
    {
      "name": "High Priority Ticket Created",
      "operation": {"namespace": "devrev", "slug": "ticket_created"},
      "reference_key": "priority_ticket",
      "input_values": [{
        "fields": [{
          "name": "severity_filter",
          "value": {"type": 1, "value": "high,blocker"}
        }]
      }],
      "next_steps": [{"next_step_reference_key": "assess_escalation_needs"}]
    },
    {
      "name": "AI Escalation Assessment",
      "operation": {"namespace": "devrev", "slug": "ask_ai"},
      "reference_key": "assess_escalation_needs",
      "input_values": [{
        "fields": [{
          "name": "ai_input",
          "value": {
            "type": 5,
            "value": "Determine appropriate escalation level:\n\n**Ticket Details:**\nSeverity: {% expr $get('priority_ticket', 'output').severity %}\nCustomer: {% expr $get('priority_ticket', 'output').rev_org.display_name %}\nAccount Type: {% expr $get('priority_ticket', 'output').rev_org.tier %}\nIssue: {% expr $get('priority_ticket', 'output').title %}\nDescription: {% expr $get('priority_ticket', 'output').body | truncate(500) %}\n\n**Escalation Matrix:**\n- TIER1: General support issues, standard accounts\n- TIER2: Technical issues, business accounts  \n- TIER3: Complex technical, enterprise accounts\n- EXPERT: Critical system issues, specialized knowledge required\n- EMERGENCY: Production down, revenue impact\n\n**Consider:**\n1. Technical complexity keywords\n2. Customer account value\n3. Business impact indicators\n4. Urgency markers\n\n**Response Format:**\nEscalation Level: [TIER1|TIER2|TIER3|EXPERT|EMERGENCY]\nReasoning: [Why this level is appropriate]\nSLA Target: [Response time requirement]\nSpecialty Required: [If specific expertise needed]"
          }
        }]
      }],
      "next_steps": [{"next_step_reference_key": "escalation_router"}]
    }
  ]
}
```

### 7. AI-Powered Severity Assignment Workflows

#### Intelligent Ticket Severity Classifier
**Use Case**: Automatically set ticket severity based on description analysis using AI, ensuring consistent and instant prioritization.

```json
{
  "description": "AI-powered severity assignment that reads ticket description and sets the appropriate severity level automatically",
  "serialization_version": "1.0.0",
  "title": "Smart Ticket Severity Classifier",
  "steps": [
    {
      "name": "Ticket Created",
      "operation": {"namespace": "devrev", "slug": "ticket_created"},
      "reference_key": "trigger_1",
      "next_steps": [{"next_step_reference_key": "ai_severity_analyzer", "port_name": "output"}],
      "ui_metadata": {"position": {"x": 0, "y": 0}}
    },
    {
      "name": "AI Severity Analysis",
      "operation": {"namespace": "devrev", "slug": "ask_ai"},
      "reference_key": "ai_severity_analyzer",
      "input_values": [{
        "port_name": "input",
        "fields": [{
          "name": "ai_input",
          "value": {
            "type": 5,
            "value": "Analyze this support ticket and determine the appropriate severity level.\n\n**Severity Levels:**\n- blocker: System is completely down, production outage, data loss, no workaround available\n- high: Major functionality broken, significant business impact, workaround is difficult\n- medium: Partial functionality affected, moderate impact, workaround exists\n- low: Minor issue, cosmetic problem, minimal business impact\n\n**Ticket Information:**\nTitle: {% expr $get('trigger_1', 'output').title %}\nDescription: {% expr $get('trigger_1', 'output').body %}\n\n**Required Response Format:**\nSeverity: [blocker|high|medium|low]\nReasoning: [1-2 sentence explanation of why this severity was chosen]"
          }
        }]
      }],
      "next_steps": [
        {"next_step_reference_key": "update_ticket_severity", "port_name": "output"},
        {"next_step_reference_key": "ai_error_fallback", "port_name": "error"}
      ],
      "ui_metadata": {"position": {"x": 200, "y": 0}}
    },
    {
      "name": "Update Ticket Severity",
      "operation": {"namespace": "devrev", "slug": "update_ticket"},
      "reference_key": "update_ticket_severity",
      "input_values": [{
        "port_name": "input",
        "fields": [
          {
            "name": "id",
            "value": {"type": 3, "value": "$get('trigger_1', 'output').id"}
          },
          {
            "name": "severity",
            "value": {
              "type": 5,
              "value": "{% if $contains($get('ai_severity_analyzer', 'output').ai_output, 'blocker') %}blocker{% elif $contains($get('ai_severity_analyzer', 'output').ai_output, 'high') %}high{% elif $contains($get('ai_severity_analyzer', 'output').ai_output, 'medium') %}medium{% else %}low{% endif %}"
            }
          }
        ]
      }],
      "next_steps": [],
      "ui_metadata": {"position": {"x": 400, "y": 0}}
    }
  ]
}
```
### 8. Scheduled Enhancement Report Workflows

#### Weekly Enhancement Report Generator
**Use Case**: Automatically fetch all enhancements every Friday at 6 PM, format them using AI, and send a structured report to a group.

```json
{
  "description": "Weekly scheduled workflow that fetches all enhancements via HTTP, formats them using AI, and sends a report to a group every Friday at 6 PM",
  "serialization_version": "1.0.0",
  "title": "Weekly Enhancement Report",
  "steps": [
    {
      "name": "Every Friday 6 PM",
      "operation": {"namespace": "devrev", "slug": "schedule"},
      "reference_key": "friday_trigger",
      "input_values": [{
        "port_name": "input",
        "fields": [{
          "name": "cron_expression",
          "value": {"type": 1, "value": "0 12 * * 5"}
        }]
      }],
      "next_steps": [{"next_step_reference_key": "fetch_enhancements", "port_name": "output"}],
      "ui_metadata": {"position": {"x": 0, "y": 0}}
    },
    {
      "name": "Fetch All Enhancements via HTTP",
      "operation": {"namespace": "devrev", "slug": "http"},
      "reference_key": "fetch_enhancements",
      "input_values": [{
        "port_name": "input",
        "fields": [
          {
            "name": "url",
            "value": {"type": 1, "value": "https://api.devrev.ai/parts.list"}
          },
          {
            "name": "method",
            "value": {"type": 1, "value": "GET"}
          },
          {
            "name": "headers",
            "value": {
              "type": 6,
              "value": {
                "Authorization": "Bearer <YOUR_API_TOKEN>",
                "Content-Type": "application/json"
              }
            }
          },
          {
            "name": "params",
            "value": {
              "type": 6,
              "value": {
                "type": ["enhancement"]
              }
            }
          }
        ]
      }],
      "next_steps": [
        {"next_step_reference_key": "format_report_ai", "port_name": "output"},
        {"next_step_reference_key": "http_error_fallback", "port_name": "error"}
      ],
      "ui_metadata": {"position": {"x": 200, "y": 0}}
    },
    {
      "name": "AI Format Enhancement Report",
      "operation": {"namespace": "devrev", "slug": "ask_ai"},
      "reference_key": "format_report_ai",
      "input_values": [{
        "port_name": "input",
        "fields": [{
          "name": "ai_input",
          "value": {
            "type": 5,
            "value": "You are given a raw list of enhancements fetched from the DevRev API. Format them into a clean, readable weekly report.\n\n**Raw Enhancement Data:**\n{% expr $get('fetch_enhancements', 'output').body %}\n\n**Report Format Required:**\nFor each enhancement, extract and display:\n- Enhancement ID: [display_id]\n- Title: [title]\n- Description: [description or body]\n- Owner: [owned_by name or email]\n- State: [state]\n\n**Output Format:**\nGenerate a clean report with the heading:\n📋 Weekly Enhancement Report - {% expr $now() | strftime('%d %B %Y') %}\n\nList each enhancement as:\n---\n🔹 Enhancement ID: [ID]\n📌 Title: [Title]\n👤 Owner: [Owner]\n📝 Description: [Description]\n🔖 State: [State]\n---\n\nAt the end, add a summary:\nTotal Enhancements: [count]\nOpen: [count] | In Progress: [count] | Closed: [count]"
          }
        }]
      }],
      "next_steps": [
        {"next_step_reference_key": "send_group_notification", "port_name": "output"},
        {"next_step_reference_key": "ai_error_fallback", "port_name": "error"}
      ],
      "ui_metadata": {"position": {"x": 400, "y": 0}}
    },
    {
      "name": "Send Report to Group",
      "operation": {"namespace": "devrev", "slug": "create_notification"},
      "reference_key": "send_group_notification",
      "input_values": [{
        "port_name": "input",
        "fields": [
          {
            "name": "recipient_group_id",
            "value": {"type": 1, "value": "<YOUR_GROUP_ID>"}
          },
          {
            "name": "message",
            "value": {
              "type": 5,
              "value": "{% expr $get('format_report_ai', 'output').ai_output %}"
            }
          },
          {
            "name": "title",
            "value": {
              "type": 5,
              "value": "📋 Weekly Enhancement Report - {% expr $now() | strftime('%d %B %Y') %}"
            }
          }
        ]
      }],
      "next_steps": [],
      "ui_metadata": {"position": {"x": 600, "y": 0}}
    }
  ]
}
```

---

## Template Usage Guidelines

### 1. Customization Best Practices
- **Replace placeholders**: Update field names, conditions, and logic for your specific use case
- **Adjust AI prompts**: Customize prompts to match your business terminology and requirements
- **Configure routing**: Modify conditional logic to reflect your team structure and processes
- **Set appropriate timeouts**: Adjust delay nodes based on your SLA requirements

### 2. Testing & Validation
- **Start with test data**: Use non-production tickets/objects for initial testing
- **Monitor AI responses**: Review AI outputs for accuracy and adjust prompts as needed
- **Validate routing logic**: Ensure conditional branches work correctly with edge cases
- **Performance testing**: Verify workflow performance under expected load

### 3. Deployment Considerations
- **Phased rollout**: Deploy to limited scope initially, then expand
- **Monitoring setup**: Implement alerts for workflow failures and performance issues
- **Documentation**: Create operational guides for workflow maintenance
- **Feedback loops**: Establish mechanisms for continuous improvement

### 4. Common Customization Patterns
- **Field mapping**: Update custom field references to match your schema
- **Team assignment**: Modify user groups and assignment logic for your organization
- **Notification preferences**: Adjust communication channels and recipients
- **Business rules**: Customize conditional logic for your specific requirements