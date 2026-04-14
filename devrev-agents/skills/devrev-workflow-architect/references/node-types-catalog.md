# DevRev Workflow Node Types Catalog

## Trigger Nodes

### Object Lifecycle Triggers

#### Ticket Created
```json
{
  "name": "Ticket Created",
  "operation": {"namespace": "devrev", "slug": "ticket_created"},
  "output_schema": {
    "id": "ticket_id",
    "title": "ticket_title", 
    "body": "ticket_description",
    "severity": "blocker|high|medium|low",
    "owned_by": "user_array",
    "rev_org": "workspace_info",
    "custom_fields": "object"
  }
}
```

#### Custom Object Created
```json
{
  "name": "Custom Object Created",
  "operation": {"namespace": "devrev", "slug": "custom_object_created"},
  "input_values": [{
    "port_name": "input",
    "fields": [{
      "name": "leaf_type",
      "value": {"type": 1, "value": "campaign"}
    }]
  }],
  "output_schema": {
    "id": "object_id",
    "leaf_type": "object_type",
    "custom_fields": "all_custom_field_data",
    "created_date": "timestamp"
  }
}
```

#### Work Updated
```json
{
  "name": "Work Item Updated", 
  "operation": {"namespace": "devrev", "slug": "work_updated"},
  "filter_conditions": {
    "stage_changes": true,
    "assignment_changes": true,
    "custom_field_changes": ["specific_field_name"]
  }
}
```

### Time-Based Triggers

#### Scheduled Trigger
```json
{
  "name": "Daily Report Generation",
  "operation": {"namespace": "devrev", "slug": "schedule"},
  "input_values": [{
    "fields": [{
      "name": "cron_expression",
      "value": {"type": 1, "value": "0 9 * * MON-FRI"}
    }]
  }]
}
```

#### Webhook Trigger
```json
{
  "name": "External System Event",
  "operation": {"namespace": "devrev", "slug": "webhook"},
  "input_values": [{
    "fields": [{
      "name": "webhook_url",
      "value": {"type": 1, "value": "/webhooks/external-system"}
    }]
  }]
}
```

---

## AI Nodes

### Ask AI (General Purpose)
```json
{
  "name": "AI Analysis",
  "operation": {"namespace": "devrev", "slug": "ask_ai"},
  "input_values": [{
    "port_name": "input",
    "fields": [{
      "name": "ai_input",
      "value": {
        "type": 5,
        "value": "Analyze the following ticket and provide classification:\n\nTitle: {% expr $get('ticket_created', 'output').title %}\nDescription: {% expr $get('ticket_created', 'output').body %}\n\nClassify as: Technical Issue, Feature Request, or General Support\nProvide confidence level: High, Medium, or Low\nExplain reasoning in 1-2 sentences."
      }
    }]
  }],
  "output_schema": {
    "ai_output": "string_response"
  },
  "best_practices": [
    "Be specific about expected output format",
    "Include relevant context from previous steps", 
    "Use structured prompts for consistent results",
    "Handle edge cases in prompt design"
  ]
}
```

### Sentiment Evaluator
```json
{
  "name": "Customer Sentiment Analysis",
  "operation": {"namespace": "devrev", "slug": "sentiment_evaluator"},
  "input_values": [{
    "fields": [{
      "name": "ticket_id",
      "value": {"type": 3, "value": "$get('ticket_created', 'output').id"}
    }]
  }],
  "output_schema": {
    "sentiment": "Delighted|Happy|Neutral|Frustrated|Unhappy|Unknown",
    "justification": "reasoning_text",
    "confidence": "numeric_score"
  }
}
```

### Suggest Part
```json
{
  "name": "AI Part Suggestion",
  "operation": {"namespace": "devrev", "slug": "suggest_part"},
  "input_values": [{
    "fields": [{
      "name": "work_id", 
      "value": {"type": 3, "value": "$get('ticket_created', 'output').id"}
    }]
  }],
  "output_schema": {
    "suggested_part": "part_object",
    "confidence": "numeric_score",
    "reasoning": "explanation_text"
  }
}
```

### Spam Checker  
```json
{
  "name": "AI Spam Detection",
  "operation": {"namespace": "devrev", "slug": "spam_checker"},
  "input_values": [{
    "fields": [{
      "name": "object_id",
      "value": {"type": 3, "value": "$get('ticket_created', 'output').id"}
    }]
  }],
  "output_schema": {
    "is_spam": "boolean",
    "spam_confidence": "numeric_score", 
    "spam_indicators": "array_of_reasons"
  }
}
```

---

## Action Nodes

### Object Manipulation

#### Create Ticket
```json
{
  "name": "Create Follow-up Ticket",
  "operation": {"namespace": "devrev", "slug": "create_ticket"},
  "input_values": [{
    "fields": [
      {
        "name": "title",
        "value": {"type": 5, "value": "Follow-up: {% expr $get('ticket_created', 'output').title %}"}
      },
      {
        "name": "body", 
        "value": {"type": 5, "value": "This ticket was created based on analysis of {% expr $get('ticket_created', 'output').display_id %}"}
      },
      {
        "name": "owned_by",
        "value": {"type": 3, "value": "$get('pick_user', 'output').user_id"}
      }
    ]
  }]
}
```

#### Update Ticket
```json
{
  "name": "Update Ticket Classification",
  "operation": {"namespace": "devrev", "slug": "update_ticket"},
  "input_values": [{
    "fields": [
      {
        "name": "id",
        "value": {"type": 3, "value": "$get('ticket_created', 'output').id"}
      },
      {
        "name": "subtype", 
        "value": {"type": 1, "value": "feature_request"}
      },
      {
        "name": "severity",
        "value": {"type": 1, "value": "medium"}
      }
    ]
  }]
}
```

#### Create Custom Object
```json
{
  "name": "Create Campaign Object",
  "operation": {"namespace": "devrev", "slug": "create_custom_object"},
  "input_values": [{
    "fields": [
      {
        "name": "leaf_type",
        "value": {"type": 1, "value": "campaign"}
      },
      {
        "name": "custom_fields",
        "value": {
          "type": 6,
          "value": {
            "tnt__campaign_type": "{% expr $get('ai_analysis', 'output').recommended_type %}",
            "tnt__budget": "{% expr $get('budget_calculation', 'output').amount %}",
            "tnt__start_date": "{% expr $now() | strftime('%Y-%m-%d') %}"
          }
        }
      }
    ]
  }]
}
```

### Communication Actions

#### Add Comment
```json
{
  "name": "Add AI Analysis Comment",
  "operation": {"namespace": "devrev", "slug": "add_comment"},
  "input_values": [{
    "fields": [
      {
        "name": "object",
        "value": {"type": 3, "value": "$get('ticket_created', 'output').id"}
      },
      {
        "name": "body",
        "value": {"type": 5, "value": "AI Analysis Results:\n\n{% expr $get('ai_classifier', 'output').ai_output %}"}
      },
      {
        "name": "visibility",
        "value": {"type": 1, "value": "internal"}
      }
    ]
  }]
}
```

#### Send Email
```json
{
  "name": "Notification Email",
  "operation": {"namespace": "devrev", "slug": "send_email"},
  "input_values": [{
    "fields": [
      {
        "name": "to",
        "value": {"type": 3, "value": "$get('ticket_created', 'output').owned_by[0].email"}
      },
      {
        "name": "subject", 
        "value": {"type": 5, "value": "High Priority Ticket Assigned: {% expr $get('ticket_created', 'output').display_id %}"}
      },
      {
        "name": "body",
        "value": {"type": 5, "value": "A high priority ticket has been assigned to you:\n\nTitle: {% expr $get('ticket_created', 'output').title %}\nCustomer: {% expr $get('ticket_created', 'output').rev_org.display_name %}\n\nPlease review immediately."}
      }
    ]
  }]
}
```

---

## Control Nodes

### Conditional Logic (If/Else)
```json
{
  "name": "Check Priority Level",
  "operation": {"namespace": "devrev", "slug": "if_else"},
  "input_values": [{
    "port_name": "input",
    "fields": [{
      "name": "condition",
      "value": {
        "type": 1,
        "value": {
          "conditions": [{
            "conditions": [{
              "operands": [
                {"type": "jsonata_expression", "value": "$get('ticket_created', 'output').severity"},
                {"type": "literal", "value": "high"}
              ],
              "operator": "eq",
              "type": "rule"
            }],
            "logical_operator": "and",
            "type": "group"
          }],
          "logical_operator": "and",
          "type": "group"
        }
      }
    }]
  }],
  "next_steps": [
    {"port_name": "true", "next_step_reference_key": "escalate_immediately"},
    {"port_name": "false", "next_step_reference_key": "normal_routing"}
  ]
}
```

### Complex Conditions
```json
{
  "name": "Multi-Condition Check",
  "operation": {"namespace": "devrev", "slug": "if_else"},
  "input_values": [{
    "fields": [{
      "name": "condition",
      "value": {
        "conditions": [
          {
            "conditions": [
              {
                "operands": [
                  {"type": "jsonata_expression", "value": "$get('ticket_created', 'output').severity"},
                  {"type": "literal", "value": "blocker"}
                ],
                "operator": "eq"
              },
              {
                "operands": [
                  {"type": "jsonata_expression", "value": "$get('ticket_created', 'output').rev_org.type"},
                  {"type": "literal", "value": "enterprise"}
                ],
                "operator": "eq"
              }
            ],
            "logical_operator": "and"
          },
          {
            "conditions": [{
              "operands": [
                {"type": "jsonata_expression", "value": "$contains($get('ticket_created', 'output').title, 'urgent')"},
                {"type": "literal", "value": true}
              ],
              "operator": "eq"
            }],
            "logical_operator": "and"
          }
        ],
        "logical_operator": "or"
      }
    }]
  }]
}
```

### Router Node
```json
{
  "name": "Multi-Path Router",
  "operation": {"namespace": "devrev", "slug": "router"},
  "input_values": [{
    "fields": [{
      "name": "routing_logic",
      "value": {
        "routes": [
          {
            "condition": {"field": "severity", "operator": "eq", "value": "blocker"},
            "target": "emergency_response"
          },
          {
            "condition": {"field": "category", "operator": "eq", "value": "billing"}, 
            "target": "billing_team"
          },
          {
            "condition": {"field": "default", "value": true},
            "target": "general_support"
          }
        ]
      }
    }]
  }]
}
```

---

## Utility Nodes

### Delay/Wait
```json
{
  "name": "Wait for Review Period",
  "operation": {"namespace": "devrev", "slug": "delay"},
  "input_values": [{
    "fields": [
      {
        "name": "duration",
        "value": {"type": 1, "value": "2d"}
      },
      {
        "name": "description",
        "value": {"type": 1, "value": "Waiting for review completion"}
      }
    ]
  }]
}
```

### User Assignment
```json
{
  "name": "Load Balanced Assignment",
  "operation": {"namespace": "devrev", "slug": "pick_user"},
  "input_values": [{
    "fields": [
      {
        "name": "load_balance", 
        "value": {"type": 4, "value": true}
      },
      {
        "name": "user_group",
        "value": {"type": 1, "value": "support_tier1"}
      },
      {
        "name": "availability_check",
        "value": {"type": 4, "value": true}
      }
    ]
  }]
}
```

### Data Retrieval
```json
{
  "name": "Get Updated Object State",
  "operation": {"namespace": "devrev", "slug": "get_work"},
  "input_values": [{
    "fields": [{
      "name": "id",
      "value": {"type": 3, "value": "$get('ticket_created', 'output').id"}
    }]
  }],
  "output_schema": {
    "current_stage": "stage_info",
    "updated_fields": "field_changes",
    "last_modified": "timestamp"
  }
}
```

---

## Search & Knowledge Nodes

### Hybrid Search
```json
{
  "name": "Search Similar Issues",
  "operation": {"namespace": "devrev", "slug": "hybrid_search"},
  "input_values": [{
    "fields": [
      {
        "name": "query", 
        "value": {"type": 5, "value": "{% expr $get('ticket_created', 'output').title %} {% expr $get('ticket_created', 'output').body | truncate(100) %}"}
      },
      {
        "name": "namespace",
        "value": {"type": 1, "value": "ticket"}
      },
      {
        "name": "limit",
        "value": {"type": 2, "value": 10}
      },
      {
        "name": "filters",
        "value": {
          "type": 6, 
          "value": {
            "severity": ["high", "blocker"],
            "state": ["resolved", "closed"]
          }
        }
      }
    ]
  }],
  "output_schema": {
    "results": "array_of_matching_objects",
    "total_count": "number",
    "search_metadata": "relevance_scores"
  }
}
```

### Knowledge Base Search
```json
{
  "name": "Search KB Articles",
  "operation": {"namespace": "devrev", "slug": "hybrid_search"},
  "input_values": [{
    "fields": [
      {
        "name": "query",
        "value": {"type": 5, "value": "{% expr $get('ticket_created', 'output').title %} troubleshooting solution"}
      },
      {
        "name": "namespace", 
        "value": {"type": 1, "value": "article"}
      },
      {
        "name": "include_content",
        "value": {"type": 4, "value": true}
      }
    ]
  }]
}
```

---

## Integration Nodes

### Webhook Calls
```json
{
  "name": "External System Sync",
  "operation": {"namespace": "devrev", "slug": "webhook"},
  "input_values": [{
    "fields": [
      {
        "name": "url",
        "value": {"type": 1, "value": "https://external-system.com/api/tickets"}
      },
      {
        "name": "method",
        "value": {"type": 1, "value": "POST"}
      },
      {
        "name": "headers",
        "value": {
          "type": 6,
          "value": {
            "Content-Type": "application/json",
            "Authorization": "Bearer ${EXTERNAL_API_TOKEN}"
          }
        }
      },
      {
        "name": "body",
        "value": {
          "type": 5,
          "value": "{\n  \"ticket_id\": \"{% expr $get('ticket_created', 'output').display_id %}\",\n  \"title\": \"{% expr $get('ticket_created', 'output').title %}\",\n  \"customer\": \"{% expr $get('ticket_created', 'output').rev_org.display_name %}\"\n}"
        }
      }
    ]
  }]
}
```

### Code Execution
```json
{
  "name": "Custom Logic Processor",
  "operation": {"namespace": "devrev", "slug": "code"},
  "input_values": [{
    "fields": [{
      "name": "code",
      "value": {
        "type": 5,
        "value": "// Custom JavaScript logic\nconst ticketData = context.get('ticket_created', 'output');\nconst priority = calculatePriority(ticketData.severity, ticketData.rev_org.type);\n\nfunction calculatePriority(severity, accountType) {\n  const weights = {\n    enterprise: 3,\n    business: 2, \n    basic: 1\n  };\n  \n  const severityScores = {\n    blocker: 10,\n    high: 7,\n    medium: 4,\n    low: 1\n  };\n  \n  return severityScores[severity] * weights[accountType];\n}\n\ncontext.set('priority_score', priority);"
      }
    }]
  }]
}
```

---

## Error Handling Patterns

### Try-Catch Wrapper
```json
{
  "error_handling": {
    "on_error": {
      "action": "continue_to_fallback",
      "fallback_step": "human_escalation"
    },
    "retry_policy": {
      "max_attempts": 3,
      "backoff_strategy": "exponential",
      "retry_conditions": ["timeout", "rate_limit"]
    }
  }
}
```

### Error Notification
```json
{
  "name": "Error Handler",
  "operation": {"namespace": "devrev", "slug": "add_comment"},
  "input_values": [{
    "fields": [
      {
        "name": "object",
        "value": {"type": 3, "value": "$get('ticket_created', 'output').id"}
      },
      {
        "name": "body",
        "value": {"type": 5, "value": "⚠️ Automated processing encountered an error. Manual review required.\n\nError: {% expr $get('failed_step', 'error').message %}\nTimestamp: {% expr $now() %}"}
      },
      {
        "name": "visibility",
        "value": {"type": 1, "value": "internal"}
      }
    ]
  }]
}
```
