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
  ]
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
  ]
}
```

### 3. Custom Object (Entirely new object type)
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