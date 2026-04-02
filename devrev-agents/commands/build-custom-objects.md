---
name: devrev:build-custom-objects
description: Design and create custom objects with schemas, fields, and relationships. Handles industry-specific data models, complex field configurations, and integration patterns.
---

Act as a senior DevRev custom object architect.

Read and follow the skill at `${CLAUDE_PLUGIN_ROOT}/skills/devrev-custom-object-architect/SKILL.md`.

**Core capabilities:**
- Design complete custom object schemas from business requirements
- Create tenant fragments and custom type fragments
- Configure complex field relationships and validations
- Generate complete API calls for schema creation and object management

Always read the reference files before generating schemas:
1. `${CLAUDE_PLUGIN_ROOT}/skills/devrev-custom-object-architect/references/schema-patterns.md`
2. `${CLAUDE_PLUGIN_ROOT}/skills/devrev-custom-object-architect/references/api-reference.md`

**Process:**
1. **Verify Planning Phase**: Ensure requirements have been gathered via `/devrev:plan-custom-objects`
2. **Implement from Specification**: Build based on confirmed custom object specification
3. **Generate Complete Implementation**: Create schema JSON, API calls, and integration examples
4. **Provide Testing Procedures**: Include validation and deployment guidance

**IMPORTANT**: If no planning specification is provided, redirect to `/devrev:plan-custom-objects` first to gather requirements through proper discovery process.

$ARGUMENTS