# DevRev Custom Objects API Reference

## Schema Management APIs

### Create/Update Schema
**Endpoint**: `POST https://api.devrev.ai/schemas.custom.set`

#### Headers
```http
Content-Type: application/json
Authorization: Bearer <TOKEN>
```

#### Request Body Structure
```json
{
  "type": "tenant_fragment" | "custom_type_fragment",
  "description": "Schema description",
  "leaf_type": "target_object_type",
  "subtype": "custom_subtype", // only for custom_type_fragment
  "subtype_display_name": "Display Name", // only for custom_type_fragment
  "is_custom_leaf_type": true, // only for new custom objects
  "id_prefix": "PREF", // only for new custom objects
  "leaf_type_display_name": "Display Name", // only for new custom objects
  "fields": [
    {
      "name": "field_name",
      "field_type": "enum|tokens|text|int|double|bool|date|timestamp|id|array|rich_text",
      "is_required": false,
      "is_filterable": false,
      "description": "Field purpose",
      "allowed_values": [], // for enum fields
      "base_type": "enum", // for array fields
      "id_type": ["object_type"], // for id fields
      "validation": {}, // optional validation rules
      "default_value": null,
      "ui": {
        "display_name": "User Label",
        "placeholder": "Helper text",
        "tooltip": "Description",
        "unit": "currency|percentage",
        "precision": 2,
        "is_hidden": false,
        "is_sortable": true,
        "is_groupable": true,
        "is_bulk_action_enabled": true
      }
    }
  ],
  "stock_field_overrides": [],
  "conditions": []
}
```

#### Dependent fields: conditions/effects

Use `conditions` to implement show/hide, conditional required, and dynamic allowed values.

```json
{
  "conditions": [
    {
      "expression": "custom_fields.country == 'India'",
      "effects": [
        {
          "fields": ["custom_fields.state"],
          "show": true,
          "allowed_values": ["Delhi", "Tamil Nadu", "Telangana", "UP"]
        }
      ]
    }
  ]
}
```

Supported expression variables (commonly used):

- `stage`
- `applies_to_part`
- `group`
- `subtype`
- `owned_by`
- `custom_fields.<field_name>`

#### Stock field overrides (stock leaf types)

Use `stock_field_overrides` (typically in a `tenant_fragment` for a stock leaf type like `ticket`) to reorder or enforce requirements on stock fields.

```json
{
  "stock_field_overrides": [
    { "name": "stage", "ui": { "order": 1, "placeholder": "Add" } },
    { "name": "tags", "is_required": true, "ui": { "is_read_only": true, "order": 2 } },
    { "name": "subtype", "is_required": true }
  ]
}
```

#### Example: Campaign Schema
```json
{
  "type": "tenant_fragment",
  "description": "Marketing campaign tracking with budget and ROI metrics",
  "leaf_type": "campaign",
  "leaf_type_display_name": "Marketing Campaign",
  "is_custom_leaf_type": true,
  "id_prefix": "CAMP",
  "fields": [
    {
      "name": "campaign_type",
      "field_type": "enum",
      "allowed_values": ["Email", "Social Media", "Content Marketing", "Paid Advertising"],
      "is_filterable": true,
      "is_required": true,
      "ui": {
        "display_name": "Campaign Type",
        "placeholder": "Select campaign type"
      }
    },
    {
      "name": "budget",
      "field_type": "double",
      "is_required": true,
      "validation": {
        "min": 0
      },
      "ui": {
        "display_name": "Budget",
        "unit": "currency",
        "precision": 2
      }
    },
    {
      "name": "target_audience",
      "field_type": "array",
      "base_type": "enum",
      "allowed_values": ["Gen Z", "Millennials", "Gen X", "Baby Boomers"],
      "is_filterable": true,
      "ui": {
        "display_name": "Target Audience"
      }
    },
    {
      "name": "start_date",
      "field_type": "date",
      "is_required": true,
      "ui": {
        "display_name": "Campaign Start Date"
      }
    },
    {
      "name": "end_date",
      "field_type": "date",
      "ui": {
        "display_name": "Campaign End Date"
      }
    },
    {
      "name": "roi",
      "field_type": "double",
      "ui": {
        "display_name": "ROI",
        "unit": "percentage",
        "precision": 1
      }
    }
  ]
}
```
### Example: Create a `custom_type_fragment` schema with conditional sub-category values

Endpoint:
`POST https://api.devrev.ai/schemas.custom.set`

Headers:
- `Content-Type: application/json`
- `Authorization: Bearer <TOKEN>`

Request body:

```json
{
  "type": "custom_type_fragment",
  "description": "Ticket schema",
  "leaf_type": "ticket",
  "subtype": "mhril",
  "subtype_display_name": "MHRIL",
  "stage_diagram": "don:core:dvrv-in-1:devo/2EripvHSSS:stage_diagram/24",
  "deprecated": false,
  "is_custom_leaf_type": false,
  "is_deprecated": false,
  "deleted_fields": ["employee_code"],
  "stock_field_overrides": [
    {
      "name": "stage",
      "ui": {
        "is_shown_in_summary": true,
        "order": 6,
        "placeholder": "Add"
      }
    },
    {
      "name": "created_date",
      "ui": {
        "is_shown_in_summary": true,
        "order": 1,
        "placeholder": "Add"
      }
    }
  ],
  "conditions": [
    {
      "expression": "custom_fields.category == 'Attendance'",
      "effects": [
        {
          "fields": ["custom_fields.sub_category"],
          "show": true,
          "allowed_values": [
            "Attendance Related",
            "Attendance Updation",
            "Regularization Issue",
            "Shift Updation",
            "Unable to Punch In/Out"
          ]
        }
      ]
    },
    {
      "expression": "custom_fields.category == 'Bank Account Updation'",
      "effects": [
        {
          "fields": ["custom_fields.sub_category"],
          "show": true,
          "allowed_values": [
            "Bank Account Updation",
            "Bank Related Issues"
          ]
        }
      ]
    }
  ],
  "fields": [
    {
      "field_type": "enum",
      "name": "category",
      "is_required": true,
      "is_filterable": true,
      "allowed_values": [
        "Attendance",
        "Bank Account Updation",
        "CTC Reimbursements",
        "Card",
        "ELC",
        "Employee Data Updation",
        "Ex-Employment Verification",
        "Exit",
        "HR Policy",
        "IT Related",
        "Induction",
        "Internship",
        "Investment Declaration",
        "Leave",
        "Letter Generation",
        "Medical Health Insurance",
        "Non CTC Reimbursements",
        "Onboarding",
        "Other Queries",
        "PF",
        "Payroll",
        "Portal Related",
        "Statutory Compliances",
        "Taxation"
      ],
      "ui": {
        "display_name": "Category",
        "placeholder": "Add Category",
        "order": 12
      }
    },
    {
      "field_type": "enum",
      "name": "sub_category",
      "is_required": true,
      "is_filterable": true,
      "allowed_values": [
        "Attendance Related",
        "Attendance Updation",
        "Regularization Issue",
        "Shift Updation",
        "Unable to Punch In/Out",
        "Bank Account Updation",
        "Bank Related Issues",
        "Fuel Reimbursement",
        "LTA Reimbursement Related"
      ],
      "ui": {
        "display_name": "Sub-Category",
        "placeholder": "Add Sub-Category",
        "order": 13
      }
    }
  ]
}
```

Notes:
- `conditions` drives dynamic enum values for `custom_fields.sub_category` based on `custom_fields.category`.
- `deleted_fields` removes legacy fields such as `employee_code`.
- `stock_field_overrides` patches UI metadata for built-in stock fields without redefining them.
- `subtype` and `subtype_display_name` are required for `custom_type_fragment` schema fragments.




Use this as the exact reference shape when building the agent skill examples.
---

## Custom Object CRUD Operations

### Create Custom Object
**Endpoint**: `POST https://api.devrev.ai/custom-objects.create`

```json
{
  "leaf_type": "campaign",
  "custom_schema_spec": {
    "tenant_fragment": true,
    "subtype": "social_media" // optional, for subtypes
  },
  "unique_key": "CAMP-2024-001", // optional, for idempotency
  "custom_fields": {
    "tnt__campaign_type": "Social Media",
    "tnt__budget": 25000.00,
    "tnt__target_audience": ["Millennials", "Gen Z"],
    "tnt__start_date": "2024-03-01",
    "tnt__end_date": "2024-03-31",
    "tnt__roi": 15.7
  }
}
```

#### Response
```json
{
  "custom_object": {
    "id": "don:core:dvrv-us-1:devo/demo:custom_object/campaign/1",
    "display_id": "C-CAMP-1",
    "leaf_type": "campaign",
    "created_date": "2024-01-15T10:30:00Z",
    "custom_fields": {
      "tnt__campaign_type": "Social Media",
      "tnt__budget": 25000.00,
      "tnt__target_audience": ["Millennials", "Gen Z"],
      "tnt__start_date": "2024-03-01",
      "tnt__end_date": "2024-03-31",
      "tnt__roi": 15.7
    }
  }
}
```

### Get Custom Object
**Endpoint**: `POST https://api.devrev.ai/custom-objects.get`

```json
{
  "id": "don:core:dvrv-us-1:devo/demo:custom_object/campaign/1"
}
```

### List Custom Objects
**Endpoint**: `POST https://api.devrev.ai/custom-objects.list`

```json
{
  "leaf_type": "campaign",
  "limit": 50,
  "cursor": "next_page_token",
  "filter": [
    "and",
    ["eq", "$custom_fields.tnt__campaign_type", "Social Media"],
    ["gte", "$custom_fields.tnt__budget", 10000]
  ]
}
```

#### Advanced Filtering Examples
```json
// Filter by date range
{
  "filter": [
    "and",
    ["gte", "$custom_fields.tnt__start_date", "2024-01-01"],
    ["lte", "$custom_fields.tnt__end_date", "2024-12-31"]
  ]
}

// Filter by array contains
{
  "filter": [
    "contains",
    "$custom_fields.tnt__target_audience",
    "Millennials"
  ]
}

// Complex nested filters
{
  "filter": [
    "or",
    [
      "and",
      ["eq", "$custom_fields.tnt__campaign_type", "Email"],
      ["gte", "$custom_fields.tnt__roi", 20.0]
    ],
    [
      "and", 
      ["eq", "$custom_fields.tnt__campaign_type", "Social Media"],
      ["gte", "$custom_fields.tnt__budget", 15000]
    ]
  ]
}
```

### Update Custom Object
**Endpoint**: `POST https://api.devrev.ai/custom-objects.update`

```json
{
  "id": "don:core:dvrv-us-1:devo/demo:custom_object/campaign/1",
  "custom_fields": {
    "tnt__roi": 18.5,
    "tnt__budget": 30000.00
  }
}
```

### Delete Custom Object
**Endpoint**: `POST https://api.devrev.ai/custom-objects.delete`

```json
{
  "id": "don:core:dvrv-us-1:devo/demo:custom_object/campaign/1"
}
```

---

## Integration Patterns

### Referencing Custom Objects in Standard Objects

#### Add Custom Object Reference to Account
```json
{
  "type": "tenant_fragment",
  "leaf_type": "account",
  "fields": [
    {
      "name": "assigned_campaigns",
      "field_type": "array",
      "base_type": "id",
      "id_type": ["custom_object.campaign"],
      "ui": {
        "display_name": "Assigned Campaigns"
      }
    }
  ]
}
```

#### Update Account with Campaign References
```json
{
  "id": "account_id",
  "custom_fields": {
    "tnt__assigned_campaigns": [
      "don:core:dvrv-us-1:devo/demo:custom_object/campaign/1",
      "don:core:dvrv-us-1:devo/demo:custom_object/campaign/2"
    ]
  }
}
```

### Using Custom Objects in Workflows

#### Workflow Trigger on Custom Object Creation
```json
{
  "trigger": "custom_object_created",
  "filter": {
    "leaf_type": "campaign",
    "custom_fields.tnt__budget": {
      "gte": 50000
    }
  }
}
```

### Custom Objects in Analytics

#### SQL Query for Dashboard
```sql
SELECT 
  co.id,
  co.display_id,
  co.created_date,
  co.custom_fields->>'tnt__campaign_type' as campaign_type,
  (co.custom_fields->>'tnt__budget')::double as budget,
  (co.custom_fields->>'tnt__roi')::double as roi,
  co.custom_fields->>'tnt__target_audience' as target_audience
FROM system.custom_objects co
WHERE co.leaf_type = 'campaign'
  AND co.created_date >= '2024-01-01'
  AND (co.custom_fields->>'tnt__budget')::double > 10000
```

---

## Error Handling

### Common Error Responses

#### Schema Validation Error
```json
{
  "error": {
    "type": "bad_request",
    "message": "Schema validation failed: field 'budget' must have validation.min >= 0 for currency fields",
    "details": {
      "field": "budget",
      "constraint": "currency_validation"
    }
  }
}
```

#### Field Type Mismatch
```json
{
  "error": {
    "type": "bad_request", 
    "message": "Field 'tnt__budget' expects type 'double', got 'string'",
    "details": {
      "field": "tnt__budget",
      "expected_type": "double",
      "actual_type": "string"
    }
  }
}
```

#### Missing Required Field
```json
{
  "error": {
    "type": "bad_request",
    "message": "Required field 'tnt__campaign_type' is missing",
    "details": {
      "missing_fields": ["tnt__campaign_type"]
    }
  }
}
```

### Validation Rules

#### Field Naming Conventions
- Tenant fragment fields: `tnt__field_name`
- Custom type fragment fields: `ctype__field_name`
- Field names: lowercase with underscores
- No special characters except underscore

#### Required Field Constraints
- Cannot add required fields to existing schemas (breaking change)
- New required fields must have default values
- Use `is_required_in_ui` for UI-only requirements

---

## Best Practices

### Performance Optimization
```sql
-- Index custom fields for better query performance
CREATE INDEX idx_campaign_type 
ON system.custom_objects 
USING GIN ((custom_fields->>'tnt__campaign_type'));

-- Use proper casting for numeric comparisons
WHERE (custom_fields->>'tnt__budget')::double > 10000
-- NOT: WHERE custom_fields->>'tnt__budget' > '10000'
```

### Data Integrity
```json
{
  "validation": {
    "custom_validator": {
      "expression": "$tnt__end_date > $tnt__start_date",
      "message": "End date must be after start date"
    }
  }
}
```

### Bulk Operations
```json
{
  "operations": [
    {
      "type": "create",
      "leaf_type": "campaign",
      "custom_fields": {...}
    },
    {
      "type": "update", 
      "id": "existing_id",
      "custom_fields": {...}
    }
  ]
}
```

### API Rate Limits
- Schema operations: 10 requests/minute
- Object CRUD: 1000 requests/minute
- List operations: 100 requests/minute
- Use cursor-based pagination for large datasets

---

## Safe Rollout Playbook (Live Tenant)

Use this sequence when fragments have long version history and high condition complexity.

### 1) Baseline and Select Target Fragment

- Call `schemas.custom.list` and filter by tuple:
  - `type`
  - `leaf_type`
  - `subtype` (for `custom_type_fragment`) or `app` (for `app_fragment`)
- Select the newest active candidate by `modified_date`.
- Treat `old_fragment_ref` as lineage only; do not copy stale payloads forward.

### 2) Pre-flight Diff Checklist

Before posting `schemas.custom.set`, compute and review:

- enum duplicates/typos/synonyms (`allowed_values`)
- `conditions` overlaps and contradictory effects
- stock field `ui.order` collisions
- required-ness drift for shared fields (`category`, `sub_category`, `ticket_type`)

### 3) Two-Phase Update Strategy

For risky taxonomy cleanups:

1. **Phase A (compatibility)**: keep old + canonical labels, add deterministic conditions, no new hard requirements.
2. **Phase B (tightening)**: remove legacy aliases after data cleanup and validation pass.

### 4) Example Dry-Run Guardrail Payload Shape

```json
{
  "change_plan": {
    "fragment_selector": {
      "type": "custom_type_fragment",
      "leaf_type": "ticket",
      "subtype": "mhril"
    },
    "checks": {
      "enum_dedupe": true,
      "condition_conflicts": true,
      "stock_order_uniqueness": true,
      "required_field_breaking_change": true
    },
    "rollout_mode": "two_phase"
  }
}
```

### 5) Post-Update Validation

- Re-run `schemas.custom.list` and verify:
  - `object_version` increments for target fragment
  - no unintended field drops
  - condition references point to existing fields
  - stock override ordering is unique and deterministic

---

## Lookup APIs for expressions (parts / groups / stages)

When writing `conditions[].expression`, do NOT guess ids. Fetch them.

### List groups
**Endpoint**: `POST https://api.devrev.ai/internal/groups.list`

```http
Accept: application/json
Authorization: Bearer <TOKEN>
```

### List parts (products/features)
**Endpoint**: `POST https://api.devrev.ai/internal/parts.list`

```http
Accept: application/json
Authorization: Bearer <TOKEN>
```

### List custom stages
**Endpoint**: `POST https://api.devrev.ai/internal/stages.custom.list`

```http
Accept: application/json
Authorization: Bearer <TOKEN>
```