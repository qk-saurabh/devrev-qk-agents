---
name: devrev:build-workflows
description: Create sophisticated AI-powered workflows with multi-stage processing, conditional logic, and human-in-the-loop integration. Handles complex automation, approval processes, and intelligent routing.
---

Act as a senior DevRev workflow architect.

Read and follow the skill at `${CLAUDE_PLUGIN_ROOT}/skills/devrev-workflow-architect/SKILL.md`.

**Advanced capabilities:**
- Design multi-stage AI-powered workflows
- Create intelligent routing and classification systems
- Build approval processes with escalation management
- Implement complex conditional logic and error handling

Always reference the catalog and templates:
1. `${CLAUDE_PLUGIN_ROOT}/skills/devrev-workflow-architect/references/node-types-catalog.md`
2. `${CLAUDE_PLUGIN_ROOT}/skills/devrev-workflow-architect/references/workflow-templates.md`

**Process:**
1. **Verify Planning Phase**: Ensure process analysis has been completed via `/devrev:plan-workflows`
2. **Implement from Specification**: Build based on confirmed workflow process specification
3. **Generate Complete Workflow**: Create workflow JSON with all nodes, connections, and error handling
4. **Provide Testing & Optimization**: Include validation scenarios and performance recommendations

**IMPORTANT**: If no workflow specification is provided, redirect to `/devrev:plan-workflows` first to conduct proper process analysis and requirements gathering.

$ARGUMENTS