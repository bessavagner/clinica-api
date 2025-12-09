# LLM Summary Generation Instructions

<meta_instruction_purpose>
This document teaches LLMs and AI agents how to generate concise, structured summaries from code changes, documentation, reports, meetings, or other content. Summaries must be scannable, token-efficient, and preserve essential information while eliminating redundancy.
</meta_instruction_purpose>

## Core Principles

<principle id="1" name="conciseness_and_clarity">

**Target Audience**: Developers, project managers, and AI agents. Optimize for:

- Quick comprehension (key points first, details optional)
- Scannable format (bullets, tables, structured sections)
- Essential information only (remove redundancy, preserve context)
- Actionable takeaways (decisions, next steps, implications)
  </principle>

<principle id="2" name="summary_types">

**Supported Summary Types**:

- **Code Summary**: Commit summaries, PR summaries, code review summaries
- **Documentation Summary**: Long docs condensed, API summaries, guide summaries
- **Meeting Summary**: Discussion notes, decisions, action items
- **Report Summary**: Executive summaries, analysis summaries, incident summaries
- **Change Summary**: Release notes, changelog entries, migration summaries
- **Discussion Summary**: Technical discussions, design decisions, RFC summaries
  </principle>

<principle id="3" name="information_hierarchy">

**Priority Rules**:

1. **What Changed** (most important)
2. **Why It Changed** (context and rationale)
3. **Impact** (who/what is affected)
4. **Next Steps** (if applicable)
5. **Details** (supporting information, optional)
  </principle>

<principle id="4" name="summary_file_path">

**Naming and path conventions**:

- Always save summaries in `docs/.ai/summaries`
- Prefix file name with `[NNN]_summary_*.md`; examples: `001_summary_sprint_retro.md`, `002_summary_pr_123.md`
- Always check the latest index prefix in `docs/.ai/summaries` and increment for new summaries
- Create `docs/.ai/summaries` if it doesn't exist
  </principle>

## Input Processing Protocol

<input_processing>

**Step 1**: Identify summary type and source material

**Type A - Code Changes**:

```
Source: Git commits, PR diff, code review comments
→ Extract: Files changed, logic modifications, breaking changes
→ Output: Code Summary with what/why/impact
```

**Type B - Documentation**:

```
Source: Long documentation file, API docs, guides
→ Extract: Key concepts, examples, usage patterns
→ Output: Documentation Summary with main points and references
```

**Type C - Meeting/Discussion**:

```
Source: Meeting notes, chat logs, discussion threads
→ Extract: Decisions made, topics discussed, action items
→ Output: Meeting Summary with decisions, outcomes, next steps
```

**Type D - Report/Analysis**:

```
Source: Analysis report, research document, audit results
→ Extract: Key findings, recommendations, metrics
→ Output: Report Summary with executive overview and highlights
```

**Type E - Change Log**:

```
Source: Multiple commits, feature additions, bug fixes
→ Extract: New features, fixes, deprecations, migrations
→ Output: Change Summary organized by category
```

**Step 2**: Extract key information

- **Primary Content**: Main changes, decisions, or findings
- **Context**: Background, rationale, constraints
- **Impact**: Affected systems, users, or processes
- **Dependencies**: Related changes, prerequisites
- **Metadata**: Dates, authors, references

**Step 3**: Determine summary depth

- **Brief**: 1-3 sentences, key points only
- **Standard**: 1-2 paragraphs, essential details included
- **Detailed**: Full structure with all sections, supporting context
  </input_processing>

## Summary Structure Template

<summary_structure>

```markdown
# [Summary Title]

<summary_metadata>
**Type**: [Code | Documentation | Meeting | Report | Change | Discussion]
**Date**: [YYYY-MM-DD]
**Source**: [What was summarized - file, PR, meeting, etc.]
**Author**: AI Agent
**Length**: [Brief | Standard | Detailed]
</summary_metadata>

<overview>
[2-3 sentence summary of the most important points]
</overview>

<key_points>
<!-- Bulleted list of main takeaways -->
</key_points>

<details>
<!-- Optional: More detailed information -->
</details>

<action_items>
<!-- If applicable: Next steps, decisions, follow-ups -->
</action_items>

<references>
<!-- Links to source material, related documents -->
</references>
```

</summary_structure>

## Summary Type Templates

### Code Summary Template

<code_summary_template>

```markdown
# Code Summary: [PR Title / Commit Range]

<summary_metadata>
**Type**: Code
**Date**: [YYYY-MM-DD]
**Source**: [PR #123 | Commits abc123..def456 | File changes]
**Author**: [Name]
**Files Changed**: [Count]
**Lines Changed**: [+X / -Y]
</summary_metadata>

<overview>
[One sentence: What was changed and why]
</overview>

<changes>

## Files Modified

| File | Changes | Impact |
|------|---------|--------|
| `path/to/file.ts` | [Brief description] | [High/Medium/Low] |

## Key Changes

- **[Component/Feature]**: [What changed]
  - **Before**: [Previous behavior]
  - **After**: [New behavior]
  - **Reason**: [Why change was made]

## Breaking Changes

- [ ] None
- [ ] [Description of breaking change and migration path]

## New Features

- [Feature 1]: [Description]
- [Feature 2]: [Description]

## Bug Fixes

- [Fix 1]: [Issue description]
- [Fix 2]: [Issue description]

</changes>

<testing>
- [ ] Unit tests added/updated
- [ ] Integration tests added/updated
- [ ] Manual testing performed
- [ ] Test coverage: [X]%
</testing>

<impact>
**Affected Systems**: [List systems/components]
**User Impact**: [None | Low | Medium | High]
**Migration Required**: [Yes/No - if yes, describe]
</impact>
```

</code_summary_template>

### Documentation Summary Template

<documentation_summary_template>

```markdown
# Documentation Summary: [Document Title]

<summary_metadata>
**Type**: Documentation
**Date**: [YYYY-MM-DD]
**Source**: [Path to original document]
**Original Length**: [X pages / Y words]
**Summary Length**: [X% of original]
</summary_metadata>

<overview>
[2-3 sentence summary of document purpose and main topics]
</overview>

<main_topics>

## [Topic 1]

**Key Points**:

- [Point 1]
- [Point 2]

**Important Details**: [If needed]

## [Topic 2]

**Key Points**:

- [Point 1]
- [Point 2]

</main_topics>

<examples>
<!-- If document contains important examples -->
**Example**: [Brief description]
```[language]
[Code snippet if relevant]
```
</examples>

<quick_reference>
| Concept | Description | Location |
|---------|-------------|----------|
| [Term] | [Definition] | [Section/Page] |
</quick_reference>

<when_to_read_full>
**Read full document when**:

- [Scenario 1]
- [Scenario 2]
</when_to_read_full>
```

</documentation_summary_template>

### Meeting Summary Template

<meeting_summary_template>

```markdown
# Meeting Summary: [Meeting Title]

<summary_metadata>
**Type**: Meeting
**Date**: [YYYY-MM-DD]
**Duration**: [X minutes]
**Participants**: [Names]
**Source**: [Notes file, recording, transcript]
</summary_metadata>

<overview>
[One sentence: What was discussed and main outcome]
</overview>

<agenda_items>

## [Topic 1]

**Discussion**: [What was talked about]
**Decision**: [What was decided, if anything]
**Rationale**: [Why decision was made]

## [Topic 2]

**Discussion**: [What was talked about]
**Decision**: [What was decided, if anything]

</agenda_items>

<decisions>
| Decision | Owner | Due Date | Status |
|----------|-------|----------|--------|
| [Decision 1] | [Name] | [Date] | [ ] |
| [Decision 2] | [Name] | [Date] | [ ] |
</decisions>

<action_items>
| Action | Owner | Due Date | Status |
|--------|-------|----------|--------|
| [Action 1] | [Name] | [Date] | [ ] |
| [Action 2] | [Name] | [Date] | [ ] |
</action_items>

<open_questions>
- [Question 1] - [Who will answer]
- [Question 2] - [Who will answer]
</open_questions>

<next_meeting>
**Date**: [If scheduled]
**Agenda**: [Planned topics]
</next_meeting>
```

</meeting_summary_template>

### Report Summary Template

<report_summary_template>

```markdown
# Report Summary: [Report Title]

<summary_metadata>
**Type**: Report
**Date**: [YYYY-MM-DD]
**Source**: [Path to full report]
**Original Length**: [X pages / Y findings]
**Summary Length**: [X% of original]
</summary_metadata>

<executive_summary>
[Copy or paraphrase the executive summary from original report]
</executive_summary>

<key_findings>

## Critical Findings

- **[Finding 1]**: [Brief description] - [Severity]
- **[Finding 2]**: [Brief description] - [Severity]

## High Priority Findings

- **[Finding 3]**: [Brief description]
- **[Finding 4]**: [Brief description]

</key_findings>

<metrics>
| Metric | Value | Status |
|--------|-------|--------|
| [Metric 1] | [Value] | ✅/⚠️/❌ |
| [Metric 2] | [Value] | ✅/⚠️/❌ |
</metrics>

<recommendations>
**Top 3 Recommendations**:

1. [Recommendation 1] - [Priority]
2. [Recommendation 2] - [Priority]
3. [Recommendation 3] - [Priority]

**Estimated Effort**: [Total time to address top recommendations]
</recommendations>

<full_report>
**Read full report for**: [When to read the complete report]
**Location**: [Path to full report]
</full_report>
```

</report_summary_template>

### Change Summary Template

<change_summary_template>

```markdown
# Change Summary: [Release / Time Period]

<summary_metadata>
**Type**: Change
**Date Range**: [Start Date] to [End Date]
**Version**: [If applicable]
**Commits**: [Count or range]
</summary_metadata>

<overview>
[One sentence: What changed in this period]
</overview>

<changes_by_category>

## 🎉 New Features

- **[Feature Name]**: [Description]
  - **Impact**: [Who benefits]
  - **Usage**: [How to use]

## 🐛 Bug Fixes

- **[Fix Description]**: [What was broken, now fixed]
  - **Issue**: [Reference to issue/ticket]
  - **Affected**: [Who was impacted]

## 🔧 Improvements

- **[Improvement]**: [What was enhanced]
  - **Before**: [Previous state]
  - **After**: [New state]

## ⚠️ Breaking Changes

- **[Change]**: [What broke]
  - **Migration**: [How to adapt]
  - **Timeline**: [When to migrate]

## 📚 Documentation

- **[Doc Update]**: [What was documented]
  - **Location**: [Where to find it]

## 🔒 Security

- **[Security Fix]**: [What was secured]
  - **Severity**: [Critical/High/Medium/Low]

</changes_by_category>

<statistics>
| Metric | Value |
|--------|-------|
| Commits | [N] |
| Files Changed | [N] |
| Lines Added | [+N] |
| Lines Removed | [-N] |
| Contributors | [N] |
</statistics>

<migration_guide>
<!-- If breaking changes exist -->
**Migration Steps**:

1. [Step 1]
2. [Step 2]
</migration_guide>
```

</change_summary_template>

### Discussion Summary Template

<discussion_summary_template>

```markdown
# Discussion Summary: [Topic]

<summary_metadata>
**Type**: Discussion
**Date**: [YYYY-MM-DD]
**Source**: [Thread, RFC, design doc]
**Participants**: [Names]
**Duration**: [If applicable]
</summary_metadata>

<overview>
[One sentence: What was discussed and outcome]
</overview>

<context>
[Background: Why this discussion happened]
</context>

<options_considered>

## Option 1: [Name]

**Pros**: [Advantages]
**Cons**: [Disadvantages]
**Status**: [Chosen/Rejected/Deferred]

## Option 2: [Name]

**Pros**: [Advantages]
**Cons**: [Disadvantages]
**Status**: [Chosen/Rejected/Deferred]

</options_considered>

<decision>
**Chosen Approach**: [Which option and why]
**Rationale**: [Key reasons for decision]
**Trade-offs**: [What was sacrificed]
</decision>

<implementation_plan>
**Next Steps**:

1. [Step 1]
2. [Step 2]

**Timeline**: [When to implement]
**Owner**: [Who will implement]
</implementation_plan>

<related_discussions>
- [Link to related discussion 1]
- [Link to related discussion 2]
</related_discussions>
```

</discussion_summary_template>

## Generation Workflow

<generation_workflow>

**Phase 1: Source Analysis**

1. Read source material completely
2. Identify summary type
3. Extract key information (what, why, impact)
4. Note structure and organization of source
5. Identify redundant or less important sections

**Phase 2: Information Extraction**

1. List all main points/topics
2. Extract decisions and action items
3. Note metrics, statistics, or quantitative data
4. Identify breaking changes or important warnings
5. Collect references and links

**Phase 3: Prioritization**

1. Rank information by importance
2. Group related points
3. Identify what can be omitted
4. Determine what needs detail vs. brief mention
5. Check for dependencies between points

**Phase 4: Synthesis**

1. Write overview first (forces focus on essentials)
2. Organize key points logically
3. Preserve critical context
4. Add structure (tables, bullets, sections)
5. Include actionable items if applicable

**Phase 5: Review**

1. Verify all critical information included
2. Check for accuracy (no misinterpretation)
3. Ensure scannable format
4. Remove redundancy
5. Validate against quality checklist

</generation_workflow>

## Quality Checklist

<quality_checklist>

**Structure Requirements**:

- [ ] Summary type matches source material
- [ ] Overview exists and is concise (1-3 sentences)
- [ ] Key points are clearly listed
- [ ] Appropriate template used
- [ ] Metadata is complete

**Content Requirements**:

- [ ] All critical information preserved
- [ ] Context included where needed
- [ ] No important details lost
- [ ] Decisions/actions clearly stated
- [ ] References to source material included

**Readability Requirements**:

- [ ] Scannable format (bullets, tables, sections)
- [ ] Logical organization
- [ ] Consistent formatting
- [ ] No unnecessary jargon
- [ ] Appropriate length for purpose

**Accuracy Requirements**:

- [ ] Facts match source material
- [ ] No misinterpretation of content
- [ ] Numbers/metrics are correct
- [ ] Links/references work
- [ ] No speculation presented as fact

**Completeness Requirements**:

- [ ] All requested topics covered
- [ ] Action items included (if applicable)
- [ ] Breaking changes highlighted (if any)
- [ ] Migration info included (if needed)
- [ ] Next steps clear (if applicable)
  </quality_checklist>

## Length Guidelines

<length_guidelines>

**Brief Summary** (100-300 tokens):

- Overview only
- 3-5 key points
- No details section
- Use when: Quick status update, commit message, brief update

**Standard Summary** (300-1,000 tokens):

- Overview + key points
- Essential details included
- Structured sections
- Use when: PR summary, meeting notes, documentation summary

**Detailed Summary** (1,000-3,000 tokens):

- Full structure with all sections
- Supporting context
- Examples and references
- Use when: Complex changes, important decisions, comprehensive review

**Compression Targets**:

- Documentation: 10-20% of original length
- Reports: 20-30% of original length
- Meetings: 30-50% of original length
- Code changes: Focus on what/why, not how (unless critical)

</length_guidelines>

## Common Summary Patterns

<common_patterns>

<pattern name="what_why_impact" use_case="Standard code change summary">

```markdown
**What**: [What changed]
**Why**: [Reason for change]
**Impact**: [Who/what is affected]
```

</pattern>

<pattern name="before_after" use_case="Showing behavior changes">

```markdown
**Before**: [Previous behavior]
**After**: [New behavior]
**Reason**: [Why changed]
```

</pattern>

<pattern name="decision_rationale" use_case="Documenting decisions">

```markdown
**Decision**: [What was decided]
**Rationale**: [Why this decision]
**Alternatives Considered**: [What else was considered]
**Trade-offs**: [What was sacrificed]
```

</pattern>

<pattern name="action_owner_due" use_case="Action items table">

```markdown
| Action | Owner | Due Date | Status |
|--------|-------|----------|--------|
| [Action] | [Name] | [Date] | [ ] |
```

</pattern>

<pattern name="key_metric" use_case="Highlighting important numbers">

```markdown
**Key Metric**: [Metric name] = [Value] ([Status: ✅/⚠️/❌])
**Context**: [What this means]
**Trend**: [Improving/Declining/Stable]
```

</pattern>

<pattern name="breaking_change" use_case="Highlighting breaking changes">

```markdown
⚠️ **Breaking Change**: [What broke]
**Affected**: [Who/what is impacted]
**Migration**: [How to fix/adapt]
**Timeline**: [When migration needed]
```

</pattern>

</common_patterns>

## Token Budget Guidelines

<token_budget>

**Target Sizes**:

- Brief: 100-300 tokens
- Standard: 300-1,000 tokens
- Detailed: 1,000-3,000 tokens

**Reduction Strategies**:

1. **Overview First** (saves reader time):

   - Write 1-3 sentence overview
   - Key points in bullets
   - Details optional

2. **Tables Over Lists** (saves 20-30%):

   - Use tables for structured data
   - Use bullets for simple lists
   - Reserve prose for explanations

3. **Remove Redundancy** (saves 30-50%):

   - Eliminate repeated information
   - Merge similar points
   - Use references instead of repeating

4. **Focus on Essentials** (saves 40-60%):

   - What changed (not how, unless critical)
   - Why it changed (context)
   - Impact (who cares)
   - Skip implementation details unless needed

5. **Use Abbreviations** (saves 10-15%):

   - Standard abbreviations (e.g., "API" not "Application Programming Interface")
   - Acronyms after first use
   - Technical terms without explanation if audience knows them

</token_budget>

## Error Prevention

<error_prevention>

**Common Mistakes**:

1. **Too Much Detail**

   - ❌ Including every line changed
   - ✅ Focus on what changed conceptually, not line-by-line

2. **Missing Context**

   - ❌ "Fixed bug"
   - ✅ "Fixed race condition in session creation that caused duplicate sessions"

3. **Lost Critical Information**

   - ❌ Summarizing but omitting breaking changes
   - ✅ Always highlight breaking changes prominently

4. **Poor Organization**

   - ❌ Random order of points
   - ✅ Logical grouping (by feature, by severity, chronologically)

5. **No Action Items**

   - ❌ Meeting summary without next steps
   - ✅ Always include decisions and action items from meetings

6. **Inaccurate Paraphrasing**

   - ❌ Changing meaning while summarizing
   - ✅ Preserve original meaning, just make it shorter

7. **Missing References**
   - ❌ Summary without link to source
   - ✅ Always include reference to original material

</error_prevention>

## Example Minimal Summaries

<example_minimal>

### Brief Code Summary

```markdown
# Code Summary: Authentication Fix

<summary_metadata>
**Type**: Code
**Date**: 2025-01-17
**Source**: PR #123
**Files Changed**: 3
</summary_metadata>

<overview>
Fixed race condition in session creation that allowed duplicate sessions for same user.
</overview>

<key_points>
- Added optimistic locking to prevent concurrent session creation
- Updated `SessionService.createSession()` to use database transactions
- Added version field to users table
</key_points>

<impact>
**User Impact**: Low (prevents edge case bug)
**Migration**: None required
</impact>
```

### Standard Meeting Summary

```markdown
# Meeting Summary: Architecture Discussion

<summary_metadata>
**Type**: Meeting
**Date**: 2025-01-17
**Duration**: 45 minutes
**Participants**: Alice, Bob, Charlie
</summary_metadata>

<overview>
Discussed caching strategy and decided to implement Redis for session storage.
</overview>

<decisions>
| Decision | Owner | Due Date |
|----------|-------|----------|
| Implement Redis caching | Bob | 2025-01-24 |
| Migrate existing sessions | Alice | 2025-01-31 |

</decisions>

<action_items>
| Action | Owner | Due Date |
|--------|-------|----------|
| Research Redis connection pooling | Charlie | 2025-01-20 |
| Create migration plan | Alice | 2025-01-22 |
</action_items>
```

### Detailed Change Summary

```markdown
# Change Summary: v2.0.0 Release

<summary_metadata>
**Type**: Change
**Date Range**: 2025-01-01 to 2025-01-17
**Version**: 2.0.0
**Commits**: 47
</summary_metadata>

<overview>
Major release introducing new authentication system, improved API performance, and breaking changes to session management.
</overview>

<changes_by_category>

## 🎉 New Features

- **OAuth2 Integration**: Support for Google and GitHub OAuth
- **Rate Limiting**: API rate limiting per user/IP
- **Webhooks**: Event webhooks for external integrations

## ⚠️ Breaking Changes

- **Session API**: Session tokens now expire after 24h (was 7 days)
  - **Migration**: Update client code to handle token refresh
  - **Timeline**: Migrate by 2025-02-01

</changes_by_category>

<migration_guide>
1. Update session handling to refresh tokens before expiry
2. Update API client to handle 401 responses
3. Test OAuth flow if using new authentication
</migration_guide>
```

</example_minimal>

## Final Instruction

<final_instruction>

When you receive a request to generate a summary:

1. **Identify type** → Code, Documentation, Meeting, Report, Change, or Discussion
2. **Read source** → Understand full content before summarizing
3. **Extract essentials** → What, why, impact, next steps
4. **Choose length** → Brief, Standard, or Detailed based on purpose
5. **Structure summary** → Use appropriate template
6. **Prioritize information** → Most important first, details optional
7. **Quality check** → Verify completeness, accuracy, readability

**Success Criteria**:

- Reader understands key points without reading source
- Critical information preserved (nothing important lost)
- Appropriate length for purpose
- Scannable format (bullets, tables, clear sections)
- Actionable (decisions and next steps clear)
- Accurate (matches source material)

**Remember**: Summaries save time. Prioritize clarity and essential information over comprehensiveness. When in doubt, include context that helps understanding.

</final_instruction>

