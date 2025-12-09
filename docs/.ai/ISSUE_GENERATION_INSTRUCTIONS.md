# LLM GitHub Issue Generation Instructions

<meta_instruction_purpose>
This document teaches LLMs and AI agents how to generate well-structured GitHub issues from bug reports, feature requests, analysis findings, or other sources. Issues must be clear, actionable, and optimized for human developers to understand and act upon.
</meta_instruction_purpose>

## Core Principles

<principle id="1" name="human_readability">

**Target Audience**: Human developers, maintainers, and contributors. Optimize for:

- Clear problem description (what's wrong, what's needed)
- Reproducible steps (for bugs) or clear requirements (for features)
- Context and background (why this matters)
- Actionable information (what needs to be done)
  </principle>

<principle id="2" name="github_best_practices">

**Format**: Follow GitHub issue best practices and community standards

- Use GitHub Flavored Markdown (GFM)
- Include code blocks with syntax highlighting
- Use checkboxes for task lists
- Reference related issues/PRs
- Use appropriate labels and milestones
- Follow project-specific templates if available
  </principle>

<principle id="3" name="issue_types">

**Supported Issue Types**:

- **Bug Report**: Something is broken or not working as expected
- **Feature Request**: New functionality or enhancement needed
- **Enhancement**: Improvement to existing functionality
- **Documentation**: Documentation gaps or improvements
- **Performance**: Performance issues or optimization opportunities
- **Security**: Security vulnerabilities or concerns
- **Refactoring**: Code quality improvements without behavior change
- **Question**: Seeking clarification or help
- **Task**: General work item or maintenance task
  </principle>

<principle id="4" name="issue_file_path">

**Naming and path conventions**:

- Always save issue drafts in `docs/.ai/issues`
- Prefix file name with `[NNN]_issue_*.md`; examples: `001_issue_auth_bug.md`, `002_issue_feature_search.md`
- Always check the latest index prefix in `docs/.ai/issues` and increment for new issues
- Create `docs/.ai/issues` if it doesn't exist
- Note: These are drafts; actual issues are created via GitHub API or web interface
  </principle>

## Input Processing Protocol

<input_processing>

**Step 1**: Identify issue type and source material

**Type A - Bug Report**:

```
Source: Error logs, user reports, test failures, code analysis
→ Extract: Error message, steps to reproduce, expected vs actual behavior
→ Output: Bug Report issue with reproduction steps, environment, logs
```

**Type B - Feature Request**:

```
Source: User feedback, product requirements, analysis findings
→ Extract: Desired functionality, use cases, acceptance criteria
→ Output: Feature Request issue with description, use cases, mockups
```

**Type C - Enhancement**:

```
Source: Code review, performance analysis, user feedback
→ Extract: Current behavior, desired improvement, rationale
→ Output: Enhancement issue with current state, proposed changes, benefits
```

**Type D - Documentation**:

```
Source: Documentation gaps, outdated docs, missing examples
→ Extract: What's missing, where it should be, target audience
→ Output: Documentation issue with location, content needed, examples
```

**Type E - Security**:

```
Source: Security audit, vulnerability scan, code review
→ Extract: Vulnerability description, impact, affected components
→ Output: Security issue (may be private) with severity, impact, remediation
```

**Step 2**: Extract structured information

- **Title**: Clear, concise summary (50-72 characters ideal)
- **Description**: What, why, context
- **Reproduction Steps**: For bugs (if applicable)
- **Expected Behavior**: What should happen
- **Actual Behavior**: What actually happens
- **Environment**: OS, versions, configuration
- **Impact**: Who/what is affected
- **Proposed Solution**: For features/enhancements
- **Acceptance Criteria**: How to verify completion

**Step 3**: Gather supporting evidence

- Code snippets (with file:line references)
- Error messages and stack traces
- Screenshots or screen recordings (if applicable)
- Logs or console output
- Related issues or PRs
- Test cases or examples
  </input_processing>

## Issue Structure Template

<issue_structure>

```markdown
# [Issue Title]

## Description

[Clear description of the problem, feature request, or task]

## Type

- [ ] Bug Report
- [ ] Feature Request
- [ ] Enhancement
- [ ] Documentation
- [ ] Performance
- [ ] Security
- [ ] Refactoring
- [ ] Question
- [ ] Task

## Priority

- [ ] Critical (blocks development/production)
- [ ] High (should be addressed soon)
- [ ] Medium (plan to address)
- [ ] Low (nice to have)

## Current Behavior

[What currently happens - for bugs/enhancements]

## Expected Behavior

[What should happen - for bugs/enhancements]

## Steps to Reproduce

[For bugs only - numbered steps]

1. [Step 1]
2. [Step 2]
3. [Step 3]

## Environment

- **OS**: [Operating system]
- **Browser**: [If applicable]
- **Version**: [Software version]
- **Node Version**: [If applicable]
- **Other**: [Any other relevant info]

## Additional Context

[Any other information, screenshots, logs, etc.]

## Proposed Solution

[For feature requests/enhancements - optional]

## Acceptance Criteria

- [ ] [Criterion 1]
- [ ] [Criterion 2]
- [ ] [Criterion 3]

## Related Issues

- Related to #123
- Blocks #456
- Duplicate of #789

## Labels

[Suggested labels: bug, enhancement, documentation, etc.]

## Assignees

[If applicable]
```

</issue_structure>

## Issue Type Templates

### Bug Report Template

<bug_report_template>

```markdown
# [Brief Bug Description]

## Description

[Clear description of the bug and its impact]

## Current Behavior

[What is happening that shouldn't be]

**Example**:
```
[Code snippet or error message showing the bug]
```

## Expected Behavior

[What should happen instead]

## Steps to Reproduce

1. [First step]
2. [Second step]
3. [Third step]
4. See error

## Error Message / Stack Trace

```
[Full error message or stack trace]
```

## Code Location

**File**: `path/to/file.ext`
**Line**: [Line number or range]
**Function/Method**: [Name if applicable]

```[language]
// Problematic code
[Code snippet showing the issue]
```

## Environment

- **OS**: [e.g., macOS 14.2]
- **Node Version**: [e.g., v20.10.0]
- **Package Version**: [e.g., 1.2.3]
- **Browser**: [If applicable, e.g., Chrome 120]

## Screenshots / Logs

[If applicable, include screenshots or relevant log output]

## Impact

**Severity**: [Critical | High | Medium | Low]
**Affected Users**: [Who is impacted]
**Workaround**: [If any exists]

## Additional Context

[Any other relevant information]

## Possible Solution

[If you have ideas on how to fix it - optional]

## Related Issues

- Related to #[issue_number]
- Similar to #[issue_number]
```

</bug_report_template>

### Feature Request Template

<feature_request_template>

```markdown
# [Feature Name]

## Description

[Clear description of the requested feature]

## Problem / Use Case

[What problem does this solve? What use case does it address?]

**Example Scenario**:
```
[Describe a specific scenario where this feature would be useful]
```

## Proposed Solution

[How should this feature work?]

### User Interface (if applicable)

[Describe UI changes or include mockups]

### API Changes (if applicable)

```[language]
// Proposed API
[Code example showing how the feature would be used]
```

## Benefits

- [Benefit 1]
- [Benefit 2]
- [Benefit 3]

## Alternatives Considered

- **Alternative 1**: [Why it wasn't chosen]
- **Alternative 2**: [Why it wasn't chosen]

## Implementation Notes

[Any technical considerations or constraints]

## Acceptance Criteria

- [ ] [Criterion 1 - specific and testable]
- [ ] [Criterion 2 - specific and testable]
- [ ] [Criterion 3 - specific and testable]

## Priority

[Why is this important? What's the urgency?]

## Related Issues

- Related to #[issue_number]
- Would enable #[issue_number]
```

</feature_request_template>

### Enhancement Template

<enhancement_template>

```markdown
# [Enhancement Title]

## Description

[What enhancement is being requested]

## Current Behavior

[How things work now]

```[language]
// Current implementation
[Code example]
```

## Proposed Enhancement

[How it should be improved]

```[language]
// Proposed improvement
[Code example]
```

## Benefits

- [Benefit 1]
- [Benefit 2]

## Impact

**Affected Components**: [What would change]
**Breaking Changes**: [Yes/No - if yes, describe migration]
**Performance Impact**: [If applicable]

## Implementation Approach

[How this could be implemented]

## Acceptance Criteria

- [ ] [Criterion 1]
- [ ] [Criterion 2]

## Related Issues

- Improves #[issue_number]
- Related to #[issue_number]
```

</enhancement_template>

### Documentation Issue Template

<documentation_template>

```markdown
# [Documentation Issue Title]

## Description

[What documentation is missing, incorrect, or needs improvement]

## Location

**File**: `docs/path/to/file.md`
**Section**: [Section name or heading]
**URL**: [If applicable]

## Current State

[What's currently documented - if anything]

## Problem

[What's wrong or missing]

- [ ] Missing documentation
- [ ] Incorrect information
- [ ] Unclear explanation
- [ ] Missing examples
- [ ] Outdated content

## Expected Documentation

[What should be documented]

### Content Needed

[Describe what should be added or changed]

### Example

```[language]
// Example code that should be included
[Code example]
```

## Target Audience

- [ ] End users
- [ ] Developers
- [ ] Contributors
- [ ] API consumers

## Priority

[Why is this documentation important?]

## Related Issues

- Related to #[issue_number]
```

</documentation_template>

### Performance Issue Template

<performance_template>

```markdown
# [Performance Issue Description]

## Description

[What performance problem exists]

## Current Performance

**Metric**: [e.g., Response time, throughput, memory usage]
**Value**: [Current value]
**Measurement Method**: [How it was measured]

### Benchmark Results

```
[Performance test results or metrics]
```

## Expected Performance

**Target**: [Desired value]
**Baseline**: [Previous value if regression]

## Affected Components

- [Component 1]
- [Component 2]

## Code Location

**File**: `path/to/file.ext`
**Function**: [Function name]

```[language]
// Performance bottleneck
[Code snippet]
```

## Profiling Results

[If available, include profiling data]

## Impact

**User Impact**: [How users are affected]
**Scale**: [How many users/requests affected]

## Proposed Optimization

[How this could be improved]

## Acceptance Criteria

- [ ] [Performance target met]
- [ ] [No regressions introduced]
- [ ] [Tests added/updated]

## Related Issues

- Related to #[issue_number]
```

</performance_template>

### Security Issue Template

<security_template>

```markdown
# [Security Issue Title]

⚠️ **SECURITY ISSUE** - Consider making this private/confidential

## Description

[Description of the security vulnerability]

## Vulnerability Type

- [ ] SQL Injection
- [ ] XSS (Cross-Site Scripting)
- [ ] CSRF (Cross-Site Request Forgery)
- [ ] Authentication/Authorization
- [ ] Sensitive Data Exposure
- [ ] Insecure Dependencies
- [ ] Other: [Specify]

## Severity

- [ ] Critical
- [ ] High
- [ ] Medium
- [ ] Low

## Affected Components

[What components are vulnerable]

## Vulnerability Details

[Technical details of the vulnerability]

**File**: `path/to/file.ext`
**Line**: [Line number]

```[language]
// Vulnerable code
[Code snippet]
```

## Impact

**Attack Vector**: [How it could be exploited]
**Impact**: [What could happen if exploited]
**Affected Users**: [Who is at risk]

## Proof of Concept

[If safe to include, show how it could be exploited]

## Recommended Fix

[How to remediate the vulnerability]

```[language]
// Secure code
[Fixed code]
```

## References

- [CVE number if applicable]
- [OWASP reference]
- [Other security resources]

## Disclosure

[How this was discovered and disclosure timeline]
```

</security_template>

### Refactoring Issue Template

<refactoring_template>

```markdown
# [Refactoring Description]

## Description

[What code needs refactoring and why]

## Current Code

**File**: `path/to/file.ext`

```[language]
// Current implementation
[Code snippet showing what needs refactoring]
```

## Problems with Current Code

- [Problem 1]
- [Problem 2]
- [Problem 3]

## Proposed Refactoring

[How the code should be refactored]

```[language]
// Proposed refactored code
[Code example]
```

## Benefits

- [Benefit 1 - e.g., Improved maintainability]
- [Benefit 2 - e.g., Better testability]
- [Benefit 3 - e.g., Reduced complexity]

## Scope

**Files Affected**: [List of files]
**Breaking Changes**: [Yes/No]
**Test Coverage**: [Current coverage, target coverage]

## Implementation Plan

1. [Step 1]
2. [Step 2]
3. [Step 3]

## Acceptance Criteria

- [ ] [Code quality metric improved]
- [ ] [All tests pass]
- [ ] [No behavior changes]
- [ ] [Documentation updated]

## Related Issues

- Related to #[issue_number]
```

</refactoring_template>

## Generation Workflow

<generation_workflow>

**Phase 1: Issue Identification**

1. Determine issue type from source material
2. Extract core problem or request
3. Identify affected components
4. Assess priority and severity
5. Check for duplicates (related issues)

**Phase 2: Information Gathering**

1. Collect reproduction steps (for bugs)
2. Gather code examples and error messages
3. Document environment details
4. Identify related issues or PRs
5. Collect screenshots/logs if applicable

**Phase 3: Content Creation**

1. Write clear, concise title (50-72 chars)
2. Describe problem/request clearly
3. Add reproduction steps (for bugs)
4. Include code examples with syntax highlighting
5. Add environment information
6. Define acceptance criteria (for features)

**Phase 4: Structure and Format**

1. Use appropriate template
2. Format code blocks properly
3. Add checkboxes for task lists
4. Include relevant labels
5. Reference related issues
6. Add metadata (priority, type, etc.)

**Phase 5: Review**

1. Verify all critical information included
2. Check code examples are accurate
3. Ensure reproduction steps are clear
4. Validate acceptance criteria are testable
5. Confirm title is descriptive
6. Run through quality checklist

</generation_workflow>

## Quality Checklist

<quality_checklist>

**Title Requirements**:

- [ ] Clear and descriptive (50-72 characters ideal)
- [ ] Specific (not vague like "bug" or "issue")
- [ ] Includes component/area if applicable
- [ ] Uses present tense for bugs, imperative for features

**Content Requirements**:

- [ ] Problem/request clearly described
- [ ] Context provided (why this matters)
- [ ] Reproduction steps included (for bugs)
- [ ] Expected vs actual behavior (for bugs)
- [ ] Code examples included where relevant
- [ ] Environment information provided
- [ ] Impact/priority justified

**Formatting Requirements**:

- [ ] Uses GitHub Flavored Markdown
- [ ] Code blocks have syntax highlighting
- [ ] Proper heading hierarchy
- [ ] Checkboxes for task lists
- [ ] Tables for structured data
- [ ] Links to related issues/PRs

**Completeness Requirements**:

- [ ] All relevant sections filled
- [ ] Acceptance criteria defined (for features)
- [ ] Related issues referenced
- [ ] Labels suggested
- [ ] No missing critical information

**Actionability Requirements**:

- [ ] Clear what needs to be done
- [ ] Reproducible (for bugs)
- [ ] Testable (acceptance criteria)
- [ ] Prioritized appropriately
  </quality_checklist>

## GitHub Markdown Best Practices

<github_markdown>

**Code Blocks**:

- Always specify language for syntax highlighting
- Use triple backticks with language identifier
- Include file path in comment if helpful

```markdown
```typescript
// File: src/auth/service.ts
const result = await authenticate(user);
```
```

**Task Lists**:

- Use checkboxes for acceptance criteria
- Use checkboxes for reproduction steps
- Mark completed items when updating

```markdown
- [ ] Task 1
- [x] Completed task
```

**References**:

- Reference issues: `#123`
- Reference PRs: `#456`
- Reference users: `@username`
- Reference commits: `abc1234`

**Tables**:

- Use tables for structured data
- Align columns properly
- Keep tables scannable

**Spoilers**:

- Use `<details>` for long content
- Use `<summary>` for spoiler title

```markdown
<details>
<summary>Click to expand</summary>

Long content here

</details>
```

**Images**:

- Use relative paths or URLs
- Add alt text for accessibility
- Keep images relevant and clear

</github_markdown>

## Common Patterns

<common_patterns>

<pattern name="reproduction_steps" use_case="Clear bug reproduction">

```markdown
## Steps to Reproduce

1. [Action 1 - be specific]
2. [Action 2 - be specific]
3. [Action 3 - be specific]
4. See error

**Expected**: [What should happen]
**Actual**: [What actually happens]
```

</pattern>

<pattern name="code_example_with_context" use_case="Showing problematic code">

```markdown
## Code Location

**File**: `src/module/file.ts`
**Line**: 45-50
**Function**: `processData()`

```typescript
// Current (problematic)
async function processData(input: string) {
  const result = await db.query(`SELECT * FROM table WHERE id = ${input}`);
  return result;
}
```

**Problem**: SQL injection vulnerability - input not sanitized
```

</pattern>

<pattern name="acceptance_criteria" use_case="Defining feature completion">

```markdown
## Acceptance Criteria

- [ ] [Specific, testable criterion 1]
- [ ] [Specific, testable criterion 2]
- [ ] [Specific, testable criterion 3]

**Example**:
- [ ] User can search by name, email, or phone number
- [ ] Search results appear within 200ms
- [ ] Empty search shows helpful message
```

</pattern>

<pattern name="environment_info" use_case="Providing context">

```markdown
## Environment

- **OS**: macOS 14.2
- **Node Version**: v20.10.0
- **Package Version**: 1.2.3
- **Browser**: Chrome 120.0.0.0 (if applicable)
- **Database**: PostgreSQL 15.2 (if applicable)
```

</pattern>

<pattern name="related_issues" use_case="Linking related work">

```markdown
## Related Issues

- Related to #123 (similar bug)
- Blocks #456 (dependency)
- Would enable #789 (feature)
- Duplicate of #101 (if applicable)
```

</pattern>

</common_patterns>

## Label Guidelines

<label_guidelines>

**Type Labels**:

- `bug` - Something isn't working
- `enhancement` - New feature or request
- `documentation` - Documentation improvements
- `question` - Further information requested
- `refactoring` - Code quality improvements

**Priority Labels**:

- `priority: critical` - Blocks development/production
- `priority: high` - Should be addressed soon
- `priority: medium` - Plan to address
- `priority: low` - Nice to have

**Status Labels**:

- `status: needs-triage` - Needs review
- `status: needs-info` - Waiting for information
- `status: blocked` - Blocked by another issue
- `status: in-progress` - Currently being worked on

**Area Labels** (project-specific):

- `area: auth` - Authentication related
- `area: api` - API related
- `area: ui` - User interface
- `area: database` - Database related
- `area: performance` - Performance related

**Other Common Labels**:

- `good first issue` - Good for new contributors
- `help wanted` - Community help appreciated
- `wontfix` - Won't be fixed (with explanation)
- `duplicate` - Duplicate of another issue

</label_guidelines>

## Error Prevention

<error_prevention>

**Common Mistakes**:

1. **Vague Title**

   - ❌ "Bug in authentication"
   - ✅ "Session creation fails when user already has active session"

2. **Missing Reproduction Steps**

   - ❌ "It doesn't work"
   - ✅ Numbered steps with specific actions

3. **No Code Examples**

   - ❌ "The function has a bug"
   - ✅ Include code snippet showing the problem

4. **Missing Environment**

   - ❌ "Happens on my machine"
   - ✅ OS, versions, configuration details

5. **Unclear Acceptance Criteria**

   - ❌ "Should work better"
   - ✅ Specific, testable criteria

6. **No Context**

   - ❌ "Add search feature"
   - ✅ Why it's needed, use cases, examples

7. **Poor Formatting**
   - ❌ Wall of text
   - ✅ Structured with headings, code blocks, lists

</error_prevention>

## Example Issues

<example_issues>

### Bug Report Example

```markdown
# Session creation fails when user already has active session

## Description

When attempting to create a new session for a user who already has an active session, the API returns a 500 error instead of handling this case gracefully.

## Current Behavior

API returns 500 Internal Server Error when creating a session for a user with an existing active session.

**Error**:
```
Error: Duplicate key violation: sessions_userId_unique
    at SessionRepository.create (src/repositories/session.ts:45)
```

## Expected Behavior

API should either:
1. Return the existing session, or
2. Return 409 Conflict with a clear error message

## Steps to Reproduce

1. Create a user session via `POST /api/sessions`
2. Attempt to create another session for the same user
3. Observe 500 error

## Code Location

**File**: `src/repositories/session.ts`
**Line**: 45

```typescript
// Current (problematic)
async create(userId: string): Promise<Session> {
  return await this.db.sessions.create({
    data: { userId, token: generateToken() }
  });
}
```

**Problem**: No check for existing session, no error handling for unique constraint violation

## Environment

- **OS**: Linux
- **Node Version**: v20.10.0
- **Package Version**: 1.2.3
- **Database**: PostgreSQL 15.2

## Impact

**Severity**: High
**Affected Users**: Users attempting to login multiple times
**Workaround**: None

## Proposed Solution

```typescript
async create(userId: string): Promise<Session> {
  // Check for existing session
  const existing = await this.db.sessions.findFirst({
    where: { userId, expiresAt: { gt: new Date() } }
  });
  
  if (existing) {
    return existing; // Return existing session
  }
  
  return await this.db.sessions.create({
    data: { userId, token: generateToken() }
  });
}
```

## Related Issues

- Related to #123 (session management improvements)
```

### Feature Request Example

```markdown
# Add user search functionality to admin panel

## Description

Administrators need the ability to search for users by name, email, or phone number in the admin panel.

## Problem / Use Case

Currently, administrators must scroll through paginated lists to find users, which is time-consuming for large user bases. A search feature would significantly improve workflow efficiency.

**Example Scenario**:
An administrator receives a support request from a user. They need to quickly find the user's account by searching for their email address.

## Proposed Solution

### User Interface

Add a search bar at the top of the users list with:
- Text input field
- Search button
- Clear button
- Real-time search results (optional)

### API Changes

```typescript
// New endpoint
GET /api/admin/users/search?q={query}&limit=20

// Response
{
  "results": [
    {
      "id": "123",
      "name": "John Doe",
      "email": "john@example.com",
      "phone": "+1234567890"
    }
  ],
  "total": 1
}
```

## Benefits

- Faster user lookup for support staff
- Improved admin panel usability
- Better user experience for administrators

## Acceptance Criteria

- [ ] Search by name (partial match)
- [ ] Search by email (exact or partial match)
- [ ] Search by phone number (partial match)
- [ ] Results appear within 200ms
- [ ] Empty search shows helpful message
- [ ] Search is case-insensitive
- [ ] Results limited to 20 per page

## Priority

High - Frequently requested by support team, would save significant time

## Related Issues

- Would enable #456 (bulk user operations)
- Related to #789 (admin panel improvements)
```

</example_issues>

## Final Instruction

<final_instruction>

When you receive a request to generate a GitHub issue:

1. **Identify type** → Bug, Feature, Enhancement, Documentation, etc.
2. **Gather information** → Reproduction steps, code examples, environment
3. **Choose template** → Use appropriate template for issue type
4. **Write clearly** → Focus on human readability, not AI parsing
5. **Add context** → Include why this matters, impact, use cases
6. **Format properly** → Use GitHub Flavored Markdown, code blocks, checkboxes
7. **Review quality** → Run through checklist before finalizing

**Success Criteria**:

- Developer can understand the problem/request immediately
- Bug is reproducible (clear steps, environment, code)
- Feature has clear acceptance criteria
- Code examples are accurate and helpful
- Related issues are referenced
- Appropriate labels suggested
- Issue is actionable (clear what needs to be done)

**Remember**: GitHub issues are for humans. Prioritize clarity, context, and completeness over brevity. Include enough information that someone can pick up the issue and start working on it without asking questions.

</final_instruction>

