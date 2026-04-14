# DevRev Custom Object Schema Patterns

## Field Type Reference

### Basic Field Types

| Type | Use Case | Example | Notes |
|------|----------|---------|-------|
| `tokens` | Searchable text, names | `"name": "campaign_name"` | Indexed for search |
| `text` | Non-searchable text | `"description": "campaign_desc"` | Free-form text |
| `rich_text` | Formatted content | `"rca": "root_cause_analysis"` | Supports markdown/HTML |
| `enum` | Categorical values | `"priority": ["High", "Medium", "Low"]` | Fixed set of options |
| `int` | Whole numbers | `"budget": 50000` | Integer values |
| `double` | Decimal numbers | `"roi": 15.75` | Floating point |
| `bool` | True/false flags | `"auto_renew": true` | Boolean values |
| `date` | Date only | `"start_date": "2024-01-15"` | YYYY-MM-DD format |
| `timestamp` | Date and time | `"created_at": "2024-01-15T10:30:00Z"` | ISO 8601 format |
| `id` | Object references | `"owner_id": "don:..."` | DevRev object IDs |

### Complex Field Types

#### Array Fields
```json
{
  "name": "affected_environments",
  "field_type": "array",
  "base_type": "enum",
  "allowed_values": ["Development", "Staging", "Production"],
  "is_filterable": true
}
```

#### ID Reference Fields
```json
{
  "name": "assigned_team",
  "field_type": "id",
  "id_type": ["group"],
  "is_required": true
}
```

#### Multi-ID Reference Fields
```json
{
  "name": "related_campaigns",
  "field_type": "array",
  "base_type": "id",
  "id_type": ["custom_object.campaign"]
}
```

---

## Schema Types

### 1. Tenant Fragment (Organization-wide)
```json
{
  "type": "tenant_fragment",
  "description": "Fields applied to all objects of this type in the organization",
  "leaf_type": "issue",
  "fields": [
    {
      "name": "release_notes",
      "field_type": "rich_text",
      "ui": {"display_name": "Release Notes"}
    }
  ],
  "stock_field_overrides": [],
  "conditions": []
}
```

### 2. Custom Type Fragment (Subtype-specific)
```json
{
  "type": "custom_type_fragment",
  "description": "Fields specific to this subtype",
  "leaf_type": "issue",
  "subtype": "bug",
  "subtype_display_name": "Bug Report",
  "fields": [
    {
      "name": "severity_level",
      "field_type": "enum",
      "allowed_values": ["Critical", "High", "Medium", "Low"],
      "is_required": true
    }
  ],
  "conditions": []
}
```

### 3. App Fragment (App-scoped customization)

Use `app_fragment` only when customization should exist only in the context of a specific app experience (app-scoped configuration).

```json
{
  "type": "app_fragment",
  "description": "App-scoped ticket UI customization",
  "leaf_type": "ticket",
  "fields": [],
  "conditions": []
}
```

### 3. Custom Object (Entirely new object type)

> Note: For stock object customization workshops, prefer stock `leaf_type` values like `ticket` and `issue`.  
> Use a non-stock leaf type (for example `campaign`) only when your org explicitly supports creating a brand-new custom leaf type with `is_custom_leaf_type: true`.

```json
{
  "type": "tenant_fragment",
  "description": "Campaign tracking for marketing initiatives",
  "leaf_type": "campaign",
  "leaf_type_display_name": "Marketing Campaign",
  "is_custom_leaf_type": true,
  "id_prefix": "CAMP",
  "fields": [
    {
      "name": "budget",
      "field_type": "double",
      "is_required": true,
      "ui": {
        "display_name": "Budget (USD)",
        "unit": "currency"
      }
    }
  ]
}
```

### 4. Stock Leaf Type Customization (Paytm-style default)

Use this pattern when extending standard DevRev work objects (most workshop scenarios):

```json
{
  "type": "tenant_fragment",
  "description": "Ticket-level tenant customization",
  "leaf_type": "ticket",
  "fields": [
    {
      "name": "country",
      "field_type": "enum",
      "allowed_values": ["India", "Canada", "Mexico"],
      "ui": { "display_name": "Country" }
    }
  ],
  "conditions": [],
  "stock_field_overrides": []
}
```

Subtype-specific stock customization:

```json
{
  "type": "custom_type_fragment",
  "description": "Subtype-specific ticket fields",
  "leaf_type": "ticket",
  "subtype": "ocl_cst",
  "subtype_display_name": "OCL CST",
  "fields": [],
  "conditions": []
}
```

---

## Dependent Fields (Conditions + Effects)

### Simple allowed-values dependency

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

### Show/hide pattern (explicit positive + negative)

```json
{
  "conditions": [
    {
      "expression": "custom_fields.country == 'Canada'",
      "effects": [
        { "fields": ["custom_fields.state", "custom_fields.city"], "show": false }
      ]
    },
    {
      "expression": "custom_fields.country != 'Canada'",
      "effects": [
        { "fields": ["custom_fields.state", "custom_fields.city"], "show": true }
      ]
    }
  ]
}
```

### Stage-based conditional required fields

```json
{
  "conditions": [
    {
      "expression": "stage == 'don:core:dvrv-REGION:devo/ORG:custom_stage/STAGE_ID'",
      "effects": [
        {
          "fields": ["custom_fields.resolution_summary", "custom_fields.root_cause"],
          "show": true,
          "require": true
        }
      ]
    }
  ]
}
```

### Part-based allowed values

```json
{
  "conditions": [
    {
      "expression": "applies_to_part == 'don:core:dvrv-REGION:devo/ORG:product/PART_ID'",
      "effects": [
        {
          "fields": ["custom_fields.issue_category"],
          "show": true,
          "allowed_values": ["Payment Failure", "Refund Issue", "Settlement Delay"]
        }
      ]
    }
  ]
}
```

### Group-based conditional required

```json
{
  "conditions": [
    {
      "expression": "group == 'don:identity:dvrv-REGION:devo/ORG:group/GROUP_ID'",
      "effects": [
        { "fields": ["custom_fields.current_status"], "require": true, "show": true }
      ]
    }
  ]
}
```

### Complex multi-condition example (AND/OR)

```json
{
  "conditions": [
    {
      "expression": \"(custom_fields.department == 'Engineering' && custom_fields.severity == 'Critical') || (custom_fields.customer_tier == 'Enterprise')\",
      "effects": [
        { "fields": ["custom_fields.escalation_manager"], "require": true, "show": true }
      ]
    }
  ]
}
```

---

## Industry-Specific Patterns

### Sales & Marketing

#### Campaign Management
```json
{
  "leaf_type": "campaign",
  "fields": [
    {
      "name": "campaign_type",
      "field_type": "enum",
      "allowed_values": ["Email", "Social Media", "Content", "Event", "Paid Ads"],
      "is_filterable": true
    },
    {
      "name": "target_demographics",
      "field_type": "array",
      "base_type": "enum",
      "allowed_values": ["Gen Z", "Millennials", "Gen X", "Boomers"]
    },
    {
      "name": "conversion_rate",
      "field_type": "double",
      "ui": {
        "display_name": "Conversion Rate (%)",
        "unit": "percentage"
      }
    }
  ]
}
```

#### Lead Management
```json
{
  "leaf_type": "lead",
  "fields": [
    {
      "name": "lead_source",
      "field_type": "enum",
      "allowed_values": ["Website", "Social", "Referral", "Cold Outreach", "Event"],
      "is_filterable": true
    },
    {
      "name": "lead_score",
      "field_type": "int",
      "validation": {"min": 0, "max": 100}
    },
    {
      "name": "qualification_notes",
      "field_type": "rich_text"
    }
  ]
}
```

### Operations & Inventory

#### Asset Management
```json
{
  "leaf_type": "asset",
  "fields": [
    {
      "name": "asset_tag",
      "field_type": "tokens",
      "is_required": true,
      "ui": {"display_name": "Asset Tag"}
    },
    {
      "name": "purchase_date",
      "field_type": "date"
    },
    {
      "name": "depreciation_method",
      "field_type": "enum",
      "allowed_values": ["Straight Line", "Accelerated", "Units of Production"]
    },
    {
      "name": "current_location",
      "field_type": "id",
      "id_type": ["custom_object.location"]
    }
  ]
}
```

#### Inventory Tracking
```json
{
  "leaf_type": "inventory_item",
  "fields": [
    {
      "name": "sku",
      "field_type": "tokens",
      "is_required": true,
      "validation": {"pattern": "^[A-Z0-9-]+$"}
    },
    {
      "name": "stock_level",
      "field_type": "int",
      "validation": {"min": 0}
    },
    {
      "name": "reorder_point",
      "field_type": "int"
    },
    {
      "name": "supplier",
      "field_type": "id",
      "id_type": ["account"]
    }
  ]
}
```

### Financial & Contracts

#### Contract Management
```json
{
  "leaf_type": "contract",
  "fields": [
    {
      "name": "contract_value",
      "field_type": "double",
      "is_required": true,
      "ui": {
        "display_name": "Contract Value",
        "unit": "currency"
      }
    },
    {
      "name": "payment_schedule",
      "field_type": "enum",
      "allowed_values": ["Monthly", "Quarterly", "Annually", "One-time"]
    },
    {
      "name": "auto_renewal",
      "field_type": "bool",
      "ui": {"display_name": "Auto-Renewal Enabled"}
    },
    {
      "name": "renewal_notice_days",
      "field_type": "int",
      "validation": {"min": 30, "max": 365}
    }
  ]
}
```

---

## Relationship Patterns

### One-to-Many References
```json
{
  "name": "assigned_campaigns",
  "field_type": "array",
  "base_type": "id",
  "id_type": ["custom_object.campaign"],
  "ui": {"display_name": "Assigned Campaigns"}
}
```

### Many-to-Many via Junction Objects
```json
{
  "leaf_type": "campaign_account_assignment",
  "fields": [
    {
      "name": "campaign",
      "field_type": "id",
      "id_type": ["custom_object.campaign"],
      "is_required": true
    },
    {
      "name": "account",
      "field_type": "id",
      "id_type": ["account"],
      "is_required": true
    },
    {
      "name": "role",
      "field_type": "enum",
      "allowed_values": ["Primary", "Secondary", "Observer"]
    }
  ]
}
```

### Hierarchical Relationships
```json
{
  "name": "parent_department",
  "field_type": "id",
  "id_type": ["custom_object.department"],
  "ui": {"display_name": "Parent Department"}
}
```

---

## UI Configuration Patterns

### Basic UI Settings
```json
{
  "ui": {
    "display_name": "User-friendly Label",
    "placeholder": "Enter value...",
    "tooltip": "Helpful description for users",
    "unit": "currency", // "currency", "percentage", etc.
    "precision": 2, // decimal places
    "is_required_in_ui": true
  }
}
```

### Advanced UI Settings
```json
{
  "ui": {
    "display_name": "Priority Level",
    "is_filterable": true,
    "is_sortable": true,
    "is_bulk_action_enabled": true,
    "is_groupable": true,
    "is_hidden_during_create": false,
    "group_name": "Classification"
  }
}
```

### Field ordering (UI reorder)

Use `ui.order` to reorder custom/tenant fields.

```json
{
  "name": "country",
  "field_type": "enum",
  "allowed_values": ["India", "Canada", "Mexico"],
  "ui": { "display_name": "Country", "order": 10 }
}
```

For stock fields, use `stock_field_overrides[].ui.order` in the tenant fragment:

```json
{
  "stock_field_overrides": [
    { "name": "stage", "ui": { "order": 1, "placeholder": "Add" } }
  ]
}
```

---

## Validation Patterns

### String Validation
```json
{
  "field_type": "tokens",
  "validation": {
    "min_len": 3,
    "max_len": 50,
    "pattern": "^[A-Z][A-Z0-9-]*$"
  }
}
```

### Numeric Validation
```json
{
  "field_type": "int",
  "validation": {
    "min": 0,
    "max": 100
  }
}
```

### Date Validation
```json
{
  "field_type": "date",
  "validation": {
    "min_date": "2024-01-01",
    "max_date": "2030-12-31"
  }
}
```

---

## Migration & Evolution Patterns

### Adding Fields (Safe)
```json
{
  "name": "new_optional_field",
  "field_type": "text",
  "is_required": false, // Always false for new fields
  "default_value": null
}
```

### Field Type Changes (Requires Migration)
```json
// From enum to array of enum
// Old:
{"field_type": "enum", "allowed_values": ["A", "B"]}
// New:
{"field_type": "array", "base_type": "enum", "allowed_values": ["A", "B", "C"]}
```

### Deprecating Fields
```json
{
  "name": "legacy_field",
  "field_type": "text",
  "ui": {
    "is_hidden": true,
    "is_deprecated": true
  }
}
```

### Enum Canonicalization (Live Tenant Safe)

Use this when legacy subtype fragments have duplicates, typo variants, or inconsistent labels.

```json
{
  "normalization_plan": {
    "field": "custom_fields.sub_category",
    "canonical_values": [
      "Attendance Related",
      "Attendance Updation",
      "Regularization Issue",
      "Shift Updation",
      "Unable to Punch In/Out"
    ],
    "aliases": {
      "Leave/Attedance": "Leave/Attendance",
      "Customer Reply count": "Customer Reply Count"
    },
    "dedupe": true,
    "trim_and_case_normalize": true
  }
}
```

### Subtype Family Delta Pattern

Avoid copying a full condition tree into every subtype when only a few values differ.

```json
{
  "base_mapping": {
    "Attendance": ["Attendance Related", "Attendance Updation"],
    "Payroll": ["Form 16", "Salary Slip Request"]
  },
  "subtype_delta": {
    "subtype": "payroll_paytm",
    "add": {
      "Payroll": ["VPF Related"]
    },
    "remove": {
      "Payroll": ["Form 16"]
    }
  }
}
```

### Stock Field Override Ordering (Conflict-Free)

Ensure each stock field has a unique `ui.order` value in a fragment.

```json
{
  "stock_field_overrides": [
    { "name": "created_date", "ui": { "order": 1, "is_shown_in_summary": true } },
    { "name": "reported_by_id", "ui": { "order": 2, "is_shown_in_summary": true } },
    { "name": "severity_v2", "ui": { "order": 3, "is_shown_in_summary": true } },
    { "name": "stage", "ui": { "order": 4, "is_shown_in_summary": true } }
  ]
}
```

### Fragment Selection Rule (Versioned Histories)

When multiple records exist for the same tuple (`type + leaf_type + subtype/app`):

- pick newest active fragment by `modified_date`
- ignore `old_fragment_ref` except for audit lineage
- do not merge from deprecated snapshots unless explicitly requested