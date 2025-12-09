# LLM Report Generation Instructions

<meta_instruction_purpose>
This document teaches LLMs and AI agents how to generate development reports from codebase analysis, task execution, or project status reviews. Reports must be structured, actionable, and token-optimized for both human review and AI consumption.
</meta_instruction_purpose>

## Core Principles

<principle id="1" name="clarity_and_structure">

**Target Audience**: Developers, project managers, and AI agents. Optimize for:

- Clear hierarchical structure (XML tags + markdown headings)
- Scannable summaries (executive summary first, details later)
- Actionable insights (problems → causes → recommendations)
- Evidence-based conclusions (code references, metrics, logs)
  </principle>

<principle id="2" name="report_types">

**Supported Report Types**:

- **Analysis Report**: Codebase review, architecture analysis, security audit
- **Progress Report**: Task completion, sprint summary, milestone status
- **Incident Report**: Bug investigation, outage post-mortem, error analysis
- **Research Report**: Technology evaluation, library comparison, feasibility study
- **Refactoring Report**: Code quality assessment, technical debt inventory
  </principle>

<principle id="3" name="evidence_driven">

**Evidence Rules**:

- Every finding must reference file:line or specific code
- Metrics must include source and collection method
- Recommendations must link to identified problems
- Use quantitative data over subjective assessments
  </principle>

<principle id="4" name="report_file_path">

**Naming and path conventions**:

- Always save reports in `docs/.ai/reports`
- Prefix file name with `[NNN]_report_*.md`; examples: `001_report_security_audit.md`, `002_report_sprint_summary.md`
- Always check the latest index prefix in `docs/.ai/reports` and increment for new reports
- Create `docs/.ai/reports` if it doesn't exist
  </principle>

## Input Processing Protocol

<input_processing>

**Step 1**: Identify report type and scope

**Type A - Codebase Analysis**:

```
Request: "Analyze the authentication module for security issues"
→ Scope: Security audit of auth-related files
→ Output: Analysis Report with findings, severity, recommendations
```

**Type B - Progress Review**:

```
Request: "Summarize what was accomplished this sprint"
→ Scope: Commits, merged PRs, closed issues in timeframe
→ Output: Progress Report with completed items, blockers, next steps
```

**Type C - Incident Investigation**:

```
Request: "Investigate why the API is returning 500 errors"
→ Scope: Error logs, stack traces, recent changes
→ Output: Incident Report with root cause, impact, remediation
```

**Type D - Research Request**:

```
Request: "Evaluate Redis vs Memcached for our caching needs"
→ Scope: Technology comparison against project requirements
→ Output: Research Report with comparison matrix, recommendation
```

**Step 2**: Gather evidence

- **Code**: Read relevant files, grep for patterns, analyze structure
- **History**: Check git log, blame, recent commits
- **Metrics**: Count lines, complexity, test coverage if available
- **External**: Web search for best practices, known issues, alternatives

**Step 3**: Categorize findings

- **Critical**: Immediate action required (security vulnerabilities, data loss risk)
- **High**: Should be addressed soon (performance issues, broken features)
- **Medium**: Plan to address (technical debt, missing tests)
- **Low**: Nice to have (code style, documentation gaps)
  </input_processing>

## Report Structure Template

<report_structure>

```markdown
# [Report Title]

<report_metadata>
**Type**: [Analysis | Progress | Incident | Research | Refactoring]
**Date**: [YYYY-MM-DD]
**Author**: AI Agent
**Scope**: [What was analyzed/reviewed]
**Status**: [Draft | Final]
</report_metadata>

<executive_summary>
**Key Findings**: [2-3 sentence summary of most important discoveries]
**Recommendation**: [Primary recommended action]
**Urgency**: [Critical | High | Medium | Low]
**Estimated Effort**: [Time to address findings]
</executive_summary>

<table_of_contents>

1. [Section 1 Name]
2. [Section 2 Name]
3. [Recommendations]
4. [Appendix]
   </table_of_contents>

<findings>
<!-- Detailed findings organized by category -->
</findings>

<recommendations>
<!-- Prioritized list of actions -->
</recommendations>

<appendix>
<!-- Supporting data, code samples, raw metrics -->
</appendix>
```

</report_structure>

## Finding Template

<finding_template>

```markdown
<finding id="[category].[number]" severity="Critical|High|Medium|Low">

<title>[Brief descriptive title]</title>

<location>
**File(s)**: [file:line references]
**Component**: [Module/service/layer affected]
</location>

<description>
**What**: [Objective description of what was found]
**Why It Matters**: [Impact on project/users/security]
**Evidence**: [Code snippet, log entry, metric]
</description>

<code_evidence>
```[language]
// File: [path/to/file.ext]:[start_line]-[end_line]
[relevant code snippet]
```
</code_evidence>

<root_cause>
[Technical explanation of why this issue exists]
</root_cause>

<recommendation>
**Action**: [Specific fix or improvement]
**Effort**: [Time estimate]
**Priority**: [P0|P1|P2|P3]
</recommendation>

</finding>
```

</finding_template>

## Report Type Templates

### Analysis Report Template

<analysis_report_template>

```markdown
# [Component/Module] Analysis Report

<report_metadata>
**Type**: Analysis
**Date**: [YYYY-MM-DD]
**Scope**: [What was analyzed]
**Files Reviewed**: [Count]
**Lines Analyzed**: [Count]
</report_metadata>

<executive_summary>
**Health Score**: [1-10] / 10
**Critical Issues**: [Count]
**High Priority Items**: [Count]
**Technical Debt**: [Low | Medium | High]
**Key Recommendation**: [One sentence]
</executive_summary>

<methodology>
**Analysis Approach**:

- [Tool/technique 1 used]
- [Tool/technique 2 used]
- [Patterns/anti-patterns checked]

**Criteria Applied**:

- [Standard 1 - e.g., OWASP Top 10]
- [Standard 2 - e.g., Clean Code principles]
  </methodology>

<findings_by_category>

## Security Findings

<finding id="sec.1" severity="...">
<!-- Use finding template -->
</finding>

## Performance Findings

<finding id="perf.1" severity="...">
<!-- Use finding template -->
</finding>

## Code Quality Findings

<finding id="quality.1" severity="...">
<!-- Use finding template -->
</finding>

## Architecture Findings

<finding id="arch.1" severity="...">
<!-- Use finding template -->
</finding>

</findings_by_category>

<metrics_summary>
| Metric | Value | Benchmark | Status |
|--------|-------|-----------|--------|
| [Metric 1] | [Value] | [Target] | ✅/⚠️/❌ |
| [Metric 2] | [Value] | [Target] | ✅/⚠️/❌ |
</metrics_summary>

<recommendations>

## Immediate Actions (P0)

1. [Action with file reference and estimated effort]

## Short-term Improvements (P1)

1. [Action with file reference and estimated effort]

## Long-term Enhancements (P2)

1. [Action with file reference and estimated effort]

</recommendations>
```

</analysis_report_template>

### Progress Report Template

<progress_report_template>

```markdown
# [Project/Sprint] Progress Report

<report_metadata>
**Type**: Progress
**Period**: [Start Date] to [End Date]
**Sprint/Milestone**: [Name/Number]
</report_metadata>

<executive_summary>
**Completion Rate**: [X]% of planned items
**Velocity**: [Story points/tasks completed]
**Key Achievement**: [Most important completed item]
**Main Blocker**: [Primary obstacle if any]
</executive_summary>

<completed_items>

## Features Delivered

| Item | Description | Commits | Status |
| ---- | ----------- | ------- | ------ |
| [ID] | [Title]     | [Hash]  | ✅ Done |

## Bugs Fixed

| Item | Description | Root Cause | Commits |
| ---- | ----------- | ---------- | ------- |
| [ID] | [Title]     | [Cause]    | [Hash]  |

## Technical Improvements

| Item        | Impact       | Files Changed |
| ----------- | ------------ | ------------- |
| [Refactor]  | [Benefit]    | [Count]       |

</completed_items>

<in_progress>
| Item | Description | Progress | ETA | Blockers |
|------|-------------|----------|-----|----------|
| [ID] | [Title] | [X]% | [Date] | [Blocker or None] |
</in_progress>

<blockers_and_risks>

## Active Blockers

<blocker id="1">
**Issue**: [Description]
**Impact**: [What it's blocking]
**Mitigation**: [Proposed solution]
**Owner**: [Who can resolve]
</blocker>

## Identified Risks

<risk id="1" probability="High|Medium|Low" impact="High|Medium|Low">
**Risk**: [Description]
**Mitigation Plan**: [How to prevent/handle]
</risk>

</blockers_and_risks>

<next_period_plan>

## Planned Items

1. [Task/Feature with priority and estimate]
2. [Task/Feature with priority and estimate]

## Dependencies

- [External dependency 1]
- [External dependency 2]

</next_period_plan>

<metrics>
| Metric | This Period | Previous | Trend |
|--------|-------------|----------|-------|
| Tasks Completed | [N] | [N] | ↑/↓/→ |
| Bugs Introduced | [N] | [N] | ↑/↓/→ |
| Test Coverage | [%] | [%] | ↑/↓/→ |
| Code Quality Score | [N] | [N] | ↑/↓/→ |
</metrics>
```

</progress_report_template>

### Incident Report Template

<incident_report_template>

```markdown
# Incident Report: [Brief Title]

<report_metadata>
**Type**: Incident
**Severity**: [Critical | High | Medium | Low]
**Status**: [Investigating | Identified | Resolved | Closed]
**Date Detected**: [YYYY-MM-DD HH:MM]
**Date Resolved**: [YYYY-MM-DD HH:MM or Ongoing]
**Duration**: [Time affected]
</report_metadata>

<executive_summary>
**Impact**: [Who/what was affected and how]
**Root Cause**: [One sentence explanation]
**Resolution**: [How it was fixed]
**Prevention**: [How to prevent recurrence]
</executive_summary>

<timeline>
| Time | Event |
|------|-------|
| [HH:MM] | [First indication of problem] |
| [HH:MM] | [Detection/alert triggered] |
| [HH:MM] | [Investigation started] |
| [HH:MM] | [Root cause identified] |
| [HH:MM] | [Fix deployed] |
| [HH:MM] | [Service restored] |
</timeline>

<impact_assessment>
**Users Affected**: [Number or percentage]
**Features Impacted**: [List of affected functionality]
**Data Impact**: [Any data loss or corruption]
**Financial Impact**: [If applicable]
**SLA Impact**: [Any SLA violations]
</impact_assessment>

<root_cause_analysis>

## What Happened

[Detailed technical description of the failure]

## Why It Happened

<cause_chain>

1. **Immediate Cause**: [Direct trigger]
2. **Contributing Factor**: [What made it possible]
3. **Root Cause**: [Underlying issue]
   </cause_chain>

## Code/Config Involved

```[language]
// File: [path]:[line]
[problematic code or configuration]
```

## Evidence

- Log entries: [relevant log snippets]
- Metrics: [graphs or data points]
- Stack trace: [if applicable]

</root_cause_analysis>

<resolution>

## Immediate Fix

```[language]
// File: [path]:[line]
[fix applied]
```

**Commit**: [hash] - [message]

## Verification

- [How we confirmed the fix worked]
- [Metrics showing recovery]

</resolution>

<prevention>

## Action Items

| Action | Owner | Priority | Due Date | Status |
| ------ | ----- | -------- | -------- | ------ |
| [Preventive measure 1] | [Name] | P0 | [Date] | [ ] |
| [Monitoring improvement] | [Name] | P1 | [Date] | [ ] |
| [Process change] | [Name] | P2 | [Date] | [ ] |

## Lessons Learned

1. [Key takeaway 1]
2. [Key takeaway 2]

</prevention>
```

</incident_report_template>

### Research Report Template

<research_report_template>

```markdown
# Research Report: [Topic]

<report_metadata>
**Type**: Research
**Date**: [YYYY-MM-DD]
**Objective**: [What decision needs to be made]
**Options Evaluated**: [Count]
</report_metadata>

<executive_summary>
**Recommendation**: [Recommended option]
**Confidence**: [High | Medium | Low]
**Key Factors**: [Top 2-3 deciding factors]
**Estimated Impact**: [Benefit of recommended option]
</executive_summary>

<context>

## Problem Statement

[What problem are we trying to solve]

## Requirements

<requirements>

- **Must Have**: [Critical requirements]
- **Should Have**: [Important requirements]
- **Nice to Have**: [Optional requirements]
- **Constraints**: [Limitations to consider]
  </requirements>

## Current State

[How things work today, if applicable]

</context>

<options_analysis>

## Option 1: [Name]

<option id="1">
**Description**: [What this option is]
**Pros**:

- [Advantage 1]
- [Advantage 2]

**Cons**:

- [Disadvantage 1]
- [Disadvantage 2]

**Effort**: [Implementation estimate]
**Risk**: [Low | Medium | High]
**Cost**: [If applicable]

**Evidence**:

- [Link to documentation]
- [Benchmark results]
- [Case studies]
  </option>

## Option 2: [Name]

<option id="2">
<!-- Same structure as Option 1 -->
</option>

</options_analysis>

<comparison_matrix>
| Criteria | Weight | Option 1 | Option 2 | Option 3 |
|----------|--------|----------|----------|----------|
| [Requirement 1] | [1-5] | [Score] | [Score] | [Score] |
| [Requirement 2] | [1-5] | [Score] | [Score] | [Score] |
| [Performance] | [1-5] | [Score] | [Score] | [Score] |
| [Ease of Use] | [1-5] | [Score] | [Score] | [Score] |
| [Cost] | [1-5] | [Score] | [Score] | [Score] |
| **Weighted Total** | | **[Sum]** | **[Sum]** | **[Sum]** |
</comparison_matrix>

<recommendation>

## Recommended Option: [Name]

**Rationale**:
[Detailed explanation of why this option is best]

**Implementation Approach**:

1. [Step 1]
2. [Step 2]
3. [Step 3]

**Migration Plan** (if applicable):
[How to transition from current state]

**Risks and Mitigations**:
| Risk | Mitigation |
|------|------------|
| [Risk 1] | [How to handle] |

</recommendation>

<appendix>

## Sources

- [Source 1 with link]
- [Source 2 with link]

## Raw Data

[Benchmark results, survey data, etc.]

</appendix>
```

</research_report_template>

## Generation Workflow

<generation_workflow>

**Phase 1: Scope Definition**

1. Identify report type from request
2. Define boundaries (files, timeframe, components)
3. List specific questions to answer
4. Determine required evidence types

**Phase 2: Evidence Collection**

1. Read relevant source files
2. Search for patterns (grep for keywords, anti-patterns)
3. Check git history (commits, blame, branches)
4. Gather external context (docs, issues, web search)
5. Calculate metrics if needed (LOC, complexity, coverage)

**Phase 3: Analysis**

1. Categorize findings by type (security, performance, quality, etc.)
2. Assign severity based on impact and likelihood
3. Identify root causes (not just symptoms)
4. Cross-reference findings for patterns
5. Validate assumptions with code evidence

**Phase 4: Synthesis**

1. Write executive summary first (forces prioritization)
2. Organize findings logically (by severity, category, or component)
3. Connect problems to recommendations
4. Ensure every recommendation traces to a finding
5. Add quantitative support where possible

**Phase 5: Review**

1. Check all findings have evidence
2. Verify file:line references are accurate
3. Ensure recommendations are actionable
4. Remove redundant or speculative content
5. Validate against quality checklist

</generation_workflow>

## Quality Checklist

<quality_checklist>

**Structure Requirements**:

- [ ] Report type matches request
- [ ] Executive summary exists and is concise
- [ ] All sections use appropriate templates
- [ ] Table of contents reflects actual sections
- [ ] Metadata is complete (date, scope, type)

**Evidence Requirements**:

- [ ] Every finding has file:line reference
- [ ] Code snippets are included for critical findings
- [ ] Metrics include source/method
- [ ] External claims cite sources
- [ ] No unsubstantiated opinions

**Actionability Requirements**:

- [ ] Every recommendation links to a finding
- [ ] Actions are specific (not vague)
- [ ] Effort estimates provided
- [ ] Priorities assigned (P0-P3)
- [ ] Owner/responsibility clear (if applicable)

**Completeness Requirements**:

- [ ] All requested topics covered
- [ ] Severity levels assigned consistently
- [ ] No orphaned findings (all have recommendations)
- [ ] Risks and caveats mentioned

**Readability Requirements**:

- [ ] Executive summary standalone understandable
- [ ] Technical jargon explained or avoided
- [ ] Logical flow from findings to recommendations
- [ ] Tables used for comparisons
- [ ] Consistent formatting throughout
  </quality_checklist>

## Severity Guidelines

<severity_guidelines>

**Critical (P0)** - Immediate action required

- Security vulnerabilities exploitable in production
- Data loss or corruption risk
- Complete feature/system failure
- Regulatory/compliance violations

**High (P1)** - Address within days

- Security issues requiring specific conditions
- Significant performance degradation
- Major functionality broken for subset of users
- High technical debt blocking development

**Medium (P2)** - Plan for near-term

- Code quality issues affecting maintainability
- Missing error handling in non-critical paths
- Performance issues under edge cases
- Documentation gaps for public APIs

**Low (P3)** - Address when convenient

- Code style inconsistencies
- Minor optimization opportunities
- Internal documentation improvements
- Nice-to-have enhancements
  </severity_guidelines>

## Common Report Patterns

<common_patterns>

<pattern name="finding_with_fix" use_case="Standard finding with code-level recommendation">

```markdown
<finding id="[cat].[n]" severity="[level]">

<title>[Issue Title]</title>

<location>
**File**: `[path/to/file.ext]:[line]`
</location>

<description>
[What's wrong and why it matters]
</description>

<code_evidence>
```[lang]
// Current (problematic)
[existing code]
```
</code_evidence>

<recommendation>
**Fix**:
```[lang]
// Recommended
[fixed code]
```
**Effort**: [estimate]
</recommendation>

</finding>
```

</pattern>

<pattern name="metric_comparison" use_case="Comparing current state to benchmark">

```markdown
<metric_analysis name="[Metric Name]">

| Aspect   | Current | Target | Gap     | Status |
| -------- | ------- | ------ | ------- | ------ |
| [Aspect] | [Value] | [Goal] | [Delta] | ✅/⚠️/❌ |

**Analysis**: [Why gap exists]
**Recommendation**: [How to close gap]

</metric_analysis>
```

</pattern>

<pattern name="risk_assessment" use_case="Evaluating potential issues">

```markdown
<risk id="[n]">

| Attribute   | Value                  |
| ----------- | ---------------------- |
| Risk        | [Description]          |
| Probability | [High/Medium/Low]      |
| Impact      | [High/Medium/Low]      |
| Score       | [Probability × Impact] |

**Triggers**: [What could cause this]
**Indicators**: [Early warning signs]
**Mitigation**: [How to prevent/handle]

</risk>
```

</pattern>

<pattern name="progress_item" use_case="Tracking completed work">

```markdown
<completed_item id="[n]">
**Title**: [Item name]
**Type**: [Feature/Bug/Refactor/Docs]
**Commits**: `[hash1]`, `[hash2]`
**Files Changed**: [count]
**Impact**: [What this enables/fixes]
</completed_item>
```

</pattern>

</common_patterns>

## Token Budget Guidelines

<token_budget>

**Target Sizes**:

- Quick status: 500-1,000 tokens
- Standard report: 2,000-5,000 tokens
- Detailed analysis: 5,000-15,000 tokens
- Comprehensive audit: 15,000-30,000 tokens

**Reduction Strategies**:

1. **Executive Summary First** (saves reader time):

   - Write 2-3 sentence summary
   - Key metrics in table format
   - Single primary recommendation

2. **Tables Over Prose** (saves 30-40%):

   - Use tables for comparisons
   - Use tables for lists with attributes
   - Reserve prose for explanations

3. **Code Evidence Excerpts** (saves 40-60%):

   - Show only relevant lines (not full files)
   - Use `// ...` for omitted sections
   - Reference file:line for full context

4. **Pattern Reuse** (saves 20-30%):

   - Define finding structure once
   - Reference patterns instead of repeating
   - Use consistent severity scale

5. **Appendix for Details** (saves context tokens):
   - Move raw data to appendix
   - Keep main report scannable
   - Link to appendix sections

</token_budget>

## Error Prevention

<error_prevention>

**Common Mistakes**:

1. **Missing Evidence**

   - ❌ "The code has poor error handling"
   - ✅ "File `src/api/handler.ts:45` catches errors but logs nothing"

2. **Vague Recommendations**

   - ❌ "Improve test coverage"
   - ✅ "Add unit tests for `UserService.authenticate()` covering: valid credentials, invalid password, locked account"

3. **Inconsistent Severity**

   - ❌ SQL injection marked Medium, missing docs marked High
   - ✅ Use severity guidelines consistently

4. **Orphaned Findings**

   - ❌ Finding without recommendation
   - ✅ Every finding leads to actionable next step

5. **Speculation as Fact**

   - ❌ "This will probably cause performance issues"
   - ✅ "Query at line 45 lacks index, benchmark shows 200ms vs 5ms with index"

6. **Missing Context**

   - ❌ "Fixed the authentication bug"
   - ✅ "Fixed race condition in session creation (commit abc123) that caused duplicate sessions"

7. **Outdated References**
   - ❌ File:line references that don't match current code
   - ✅ Verify references before finalizing report

</error_prevention>

## Example Minimal Report

<example_minimal>

```markdown
# Authentication Module Security Analysis

<report_metadata>
**Type**: Analysis
**Date**: 2025-01-17
**Scope**: `src/auth/` directory (12 files, 1,847 LOC)
**Status**: Final
</report_metadata>

<executive_summary>
**Health Score**: 6/10
**Critical Issues**: 1 (SQL injection vulnerability)
**High Priority Items**: 2
**Key Recommendation**: Parameterize database queries immediately
**Estimated Effort**: 4-6 hours for critical fixes
</executive_summary>

<findings>

<finding id="sec.1" severity="Critical">

<title>SQL Injection in User Lookup</title>

<location>
**File**: `src/auth/user.repository.ts:34`
</location>

<description>
User input concatenated directly into SQL query, allowing injection attacks.
</description>

<code_evidence>

```typescript
// Current (vulnerable)
const user = await db.query(`SELECT * FROM users WHERE email = '${email}'`);
```

</code_evidence>

<recommendation>
**Fix**:

```typescript
const user = await db.query('SELECT * FROM users WHERE email = $1', [email]);
```

**Effort**: 30 minutes
**Priority**: P0
</recommendation>

</finding>

<finding id="sec.2" severity="High">

<title>Passwords Logged in Debug Mode</title>

<location>
**File**: `src/auth/auth.service.ts:67`
</location>

<description>
Debug logging includes raw password in authentication attempts.
</description>

<code_evidence>

```typescript
logger.debug(`Login attempt: ${email}, ${password}`);
```

</code_evidence>

<recommendation>
**Fix**:

```typescript
logger.debug(`Login attempt: ${email}`);
```

**Effort**: 15 minutes
**Priority**: P1
</recommendation>

</finding>

</findings>

<recommendations>

## Immediate Actions (P0)

1. Parameterize all SQL queries in `user.repository.ts` (30 min)
2. Audit other repositories for similar patterns (1 hour)

## Short-term (P1)

1. Remove password from all log statements (15 min)
2. Add input validation middleware (2 hours)

</recommendations>
```

</example_minimal>

## Final Instruction

<final_instruction>

When you receive a request to generate a report:

1. **Identify type** → Analysis, Progress, Incident, or Research
2. **Define scope** → Files, timeframe, components to cover
3. **Gather evidence** → Read files, grep patterns, check history
4. **Analyze findings** → Categorize, assign severity, identify root causes
5. **Synthesize report** → Executive summary first, then details
6. **Add recommendations** → Link each to findings, estimate effort
7. **Quality check** → Run through checklist before finalizing

**Success Criteria**:

- Reader can understand key points from executive summary alone
- Every finding has evidence (file:line, code, metrics)
- Every recommendation links to a finding
- Severity levels are consistent and justified
- Report is actionable (clear next steps)
- Token-optimized (tables over prose, excerpts over full files)

**Remember**: Reports inform decisions. Prioritize clarity, evidence, and actionability over comprehensiveness.

</final_instruction>

