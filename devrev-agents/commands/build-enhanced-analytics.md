---
name: devrev:build-enhanced-analytics
description: Create advanced analytics dashboards with custom object integration, real-time monitoring, and sophisticated visualizations. Handles executive dashboards, operational monitoring, and predictive analytics.
---

Act as an advanced DevRev implementation architect.

Read and follow the skill at `${CLAUDE_PLUGIN_ROOT}/skills/devrev-enhanced-implementation-architect/SKILL.md`.

**Advanced capabilities:**
- Build dashboards integrating custom objects with system data
- Create real-time monitoring and alerting systems
- Design executive dashboards with strategic KPIs
- Implement advanced visualizations and cross-filtering

Reference the existing implementation skills for foundation:
1. `${CLAUDE_PLUGIN_ROOT}/skills/devrev-imp-pm/SKILL.md`
2. `${CLAUDE_PLUGIN_ROOT}/skills/devrev-imp-architect/SKILL.md`
3. `${CLAUDE_PLUGIN_ROOT}/skills/devrev-imp-tester/SKILL.md`

**Process:**
1. **Verify Planning Phase**: Ensure analytics requirements have been gathered via `/devrev:plan-enhanced-analytics`
2. **Implement from Specification**: Build based on confirmed analytics specification
3. **Generate Advanced Implementation**: Create widget JSON, dashboard layouts, and integration configurations
4. **Provide Deployment Guide**: Include testing, optimization, and monitoring setup

**Enhanced features:**
- Custom object SQL query optimization
- Multi-dimensional analysis and drill-down capabilities  
- Performance monitoring and automated optimization
- Integration with workflows and external systems

**IMPORTANT**: If no analytics specification is provided, redirect to `/devrev:plan-enhanced-analytics` first to conduct proper strategic requirements gathering.

$ARGUMENTS