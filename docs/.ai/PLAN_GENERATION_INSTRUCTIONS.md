# LLM Development Plan Generation Instructions

<meta_instruction_purpose>
This document teaches LLMs and AI agents how to generate development plans from external user instructions (text, files, or file groups). Plans must be AI-agent-executable, token-optimized, and follow 2025 industry standards.
</meta_instruction_purpose>

## Core Principles

<principle id="1" name="machine_readability">

**Target Audience**: AI coding agents, not humans. Optimize for:

- LLM parsing efficiency (XML tags > nested markdown)
- Token reduction (code patterns > repeated examples)
- Atomic actionability (FIND/REPLACE > descriptions)
- Verification automation (checklists > prose)
  </principle>

<principle id="2" name="industry_standard">

**Format**: follow AGENTS.md, CLAUDE.md or .cursor/rules standards

- AGENTS.md: https://agents.md/
- CLAUDE.md: https://www.anthropic.com/engineering/claude-code-best-practices
- .cursor/rules: https://cursor.com/docs/context/rules
- When in doubt, use .cursor/rules standards
- Used by 20,000+ GitHub projects (2025 standard)
- Plan-Act-Reflect workflow pattern
- XML-tagged sections for LLM comprehension
- Step-by-step atomic instructions
  </principle>

<principle id="3" name="token_optimization">

**Efficiency Rules**:

- Markdown > JSON/XML for content (30% fewer tokens)
- Reusable code patterns (define once, reference many)
- Clear section boundaries (XML tags as delimiters)
- Explicit file operations (create vs edit with FIND/REPLACE)
  </principle>

<principle id="4" name="plan_file_path">

**Naming and path conventions**:

- Always save plan in docs/.ai/plans
- Always prefix files name with `[NNN]_plan_*.md`; examples: `001_plan_fix_class.md`, `002_plan_CRUD.md`
- Always check the latest index prefix in docs/.ai/plans and add one to the new plan
- create docs/.ai/plans if not existed
  </principle>

## Input Processing Protocol

<input_processing>
**Step 1**: Analyze user instruction type

**Type A - Text Instruction**:

```
User: "Fix race conditions in scoring system"
→ Extract: Problem domain, expected outcome, constraints
```

**Type B - Single File**:

```
User: "@ANALYSIS_REPORT.md - create plan to address issues"
→ Read file, extract: Problems, proposed solutions, priorities
```

**Type C - Multiple Files**:

```
User: "@REPORT1.md @REPORT2.md @PLAN.md - consolidate into one plan"
→ Read all files, merge: Deduplicate tasks, resolve conflicts, prioritize
```

**Step 2**: Extract structured information

- **Problems**: What needs fixing/building (with file:line references)
- **Context**: Technology stack, existing codebase patterns
- **Constraints**: Time, dependencies, prerequisites
- **Success Criteria**: Measurable outcomes, test requirements

**Step 3**: Research requirements (when needed)

- Web search for stack-specific best practices
- Check framework documentation (MCP servers if available)
- Review existing codebase patterns (Grep/Read tools)
  </input_processing>

## Plan Structure Template

<plan_structure>

```markdown
# [Project Name] Development Plan

<agent_identity>
You are an Autonomous AI Coding Agent executing this plan.
**Workflow**: Plan → Act → Reflect
**Tech Stack**: [List all technologies, frameworks, languages used]
**Project Type**: [web app | mobile app | CLI tool | library | API service | etc.]
**Prerequisites**: [Development environment setup, dependencies installed, services running]
</agent_identity>

<execution_rules>
<rule id="atomic_commits">

- Create one commit per step. Format: `<type>(scope): description`
- description: [what it does]; [why it was necessary]
- Types: feat|fix|refactor|test|docs|perf|chore
  </rule>

<rule id="error_handling">
If any step fails:
1. Read error output completely
2. Check verification criteria
3. Attempt fix (max 2 retries)
4. If unresolved → halt and report
</rule>

<rule id="verification_mandatory">
Complete ALL verification checks before next step.
Do not skip or batch verifications.
</rule>
</execution_rules>

<phases>
<phase id="1" name="[Phase Name]" duration="[timeframe]">
<overview>
Brief description of phase goal and deliverables.
</overview>

<tasks>
<!-- Repeat task template below for each task -->
</tasks>
</phase>
</phases>

<code_patterns>

<!-- Reusable patterns referenced by tasks -->

</code_patterns>

<testing_strategy>

<!-- Cross-task testing requirements -->

</testing_strategy>

<deployment_plan>

<!-- How to safely deploy changes -->

</deployment_plan>
```

</plan_structure>

## Task Template

<task_template>

```markdown
<task id="[phase].[number]" priority="P0|P1|P2" estimated_effort="[time]">

<problem>
**Current State**: What's broken/missing (with file:line references)
**Impact**: User-facing consequences or technical debt
**Root Cause**: Why this happens (architectural, missing validation, etc.)
</problem>

<solution>
**Approach**: High-level strategy (e.g., "Use Convex OCC + async jobs")
**Why This Works**: Technical justification
**Alternatives Considered**: What we're NOT doing and why
</solution>

<implementation_steps>

**Step 1**: [Action description]
<action type="create|edit" file="[absolute/path/to/file]">

<!-- For type="create" -->

[Full file content]

<!-- For type="edit" -->

// FIND:
[Exact code to find - must be unique in file]

// REPLACE WITH:
[Exact new code - preserve indentation]
</action>

<verification>
- [ ] Run: `[exact command]`
- [ ] Output contains: "[expected string]"
- [ ] No errors in console
- [ ] Commit: `[type](scope): description`
</verification>

**Step 2**: [Next action]
<action type="edit" file="[path]">
// FIND:
[Code to find]

// REPLACE WITH:
[New code]
</action>

<verification>
- [ ] [Check 1]
- [ ] [Check 2]
- [ ] Commit: `[message]`
</verification>

<!-- Repeat for all atomic steps -->

</implementation_steps>

<pattern_reference>
Uses: @[pattern_name] (see Code Patterns section)
</pattern_reference>

<acceptance_criteria>

- [ ] Functional: [Specific feature works as expected]
- [ ] Performance: [Metric < threshold]
- [ ] Testing: [Coverage > X%, specific scenarios pass]
- [ ] Documentation: [Updated if public API changed]
      </acceptance_criteria>

<dependencies>
**Blocked By**: Task IDs that must complete first
**Blocks**: Task IDs waiting on this
</dependencies>

</task>
```

</task_template>

## Code Pattern Template

<code_pattern_template>

````markdown
<code_patterns>

<pattern name="[descriptive_name]" use_case="[when to use]">
```[language]
// Pattern description
[Reusable code template with placeholders]
````

**Placeholder Guide**:

- `[PLACEHOLDER_NAME]`: Description of what to replace
- `[ANOTHER_PLACEHOLDER]`: Another description

**Example Usage**:

```[language]
[Concrete example with real values]
```

**Common Mistakes**:

- ❌ [What not to do]
- ✅ [Correct approach]
  </pattern>

<!-- Repeat for each reusable pattern -->

</code_patterns>

````
</code_pattern_template>

## Generation Workflow

<generation_workflow>

**Phase 1: Analysis**
1. Read all input files/text completely
2. Extract problems with file:line references
3. Identify technology stack from imports/schema
4. List existing patterns (query naming, error handling)
5. Web search for stack-specific best practices if unfamiliar

**Phase 2: Planning**
1. Group related problems into phases (by layer: schema → mutations → UI)
2. Order tasks by dependency (blocking tasks first)
3. Assign priorities (P0=critical, P1=important, P2=nice-to-have)
4. Estimate effort (hours/days, not story points)
5. Identify reusable code patterns (3+ uses = pattern)

**Phase 3: Task Creation**
For each problem:
1. Write `<problem>` with file:line references
2. Research `<solution>` (check docs, existing codebase)
3. Break into atomic `<implementation_steps>` (1 file change = 1 step)
4. Add `<verification>` checklist per step (run command, check output, commit)
5. Define `<acceptance_criteria>` (measurable, testable)
6. Link `<dependencies>` (task IDs)

**Phase 4: Pattern Extraction**
1. Scan all tasks for repeated code structures
2. Extract to `<code_patterns>` section
3. Replace in tasks with `@[pattern_name]` reference
4. Add placeholder guide and example

**Phase 5: Meta Sections**
1. Write `<agent_identity>` (tech stack, workflow, prerequisites)
2. Define `<execution_rules>` (commits, errors, verification)
3. Create `<testing_strategy>` (cross-task test requirements)
4. Add `<deployment_plan>` (safe rollout steps)

**Phase 6: Token Optimization**
1. Remove redundant explanations (code is documentation)
2. Use XML tags instead of markdown headers for structure
3. Reference patterns instead of repeating code
4. Ensure FIND/REPLACE blocks are exact (no prose)

</generation_workflow>

## Quality Checklist

<quality_checklist>
Before finalizing plan, verify:

**Structural Requirements**:
- [ ] Uses XML tags for all major sections
- [ ] Tasks have unique IDs (phase.number format)
- [ ] Every task has priority and effort estimate
- [ ] All code patterns are referenced (not duplicated)

**Actionability Requirements**:
- [ ] Every `<action>` specifies type (create|edit)
- [ ] Every `<action>` has absolute file path
- [ ] FIND blocks are exact (will match uniquely)
- [ ] REPLACE blocks preserve indentation
- [ ] Every step has `<verification>` checklist
- [ ] Verification includes commit message

**Completeness Requirements**:
- [ ] All problems from input files addressed
- [ ] Dependencies mapped between tasks
- [ ] Acceptance criteria are measurable
- [ ] Error handling rules defined
- [ ] Testing strategy covers integration points

**Token Efficiency Requirements**:
- [ ] Repeated code → extracted to patterns
- [ ] XML tags used for structure (not nested markdown)
- [ ] No unnecessary prose in action blocks
- [ ] Pattern placeholders clearly documented

**LLM Parsing Requirements**:
- [ ] Clear section boundaries (XML tags)
- [ ] Consistent formatting throughout
- [ ] No ambiguous references ("the file" → "convex/schema.ts")
- [ ] Explicit rather than implicit instructions
</quality_checklist>

## Common Patterns Library

<common_patterns>

**Note**: These are example patterns. Extract actual patterns from the codebase you're working with.

<pattern name="optimistic_locking" use_case="Prevent race conditions in concurrent updates">
```[language]
// Read with version
const document = await [READ_OPERATION](id);
const currentVersion = document.version || 0;

// Update with version check
const updated = await [UPDATE_OPERATION]({
  id: id,
  version: currentVersion,
  newVersion: currentVersion + 1,
  [field]: [newValue],
});

if (!updated) {
  // Version conflict - retry or fail
  throw new Error('Concurrent modification detected');
}
````

**Placeholders**:

- `[language]`: Programming language (typescript, python, java, etc.)
- `[READ_OPERATION]`: Database read function
- `[UPDATE_OPERATION]`: Conditional update function
- `[field]`: Field being updated
- `[newValue]`: New value for field

**Database Schema Requirement**:

- Add `version` field (integer/number type) to table
  </pattern>

<pattern name="async_queue_processing" use_case="Offload slow operations from synchronous handlers">
```[language]
// Synchronous handler (fast path)
async function [HANDLER_NAME](request) {
  // Minimal critical work
  const taskId = await [CREATE_TASK]({ status: 'pending', data: request });

// Queue for background processing
await [QUEUE_FUNCTION]({ taskId: taskId, data: request });

return { taskId: taskId, status: 'queued' };
}

// Background worker (slow path)
async function [WORKER_NAME](taskId, data) {
try {
const result = await [HEAVY_OPERATION](data);
await [UPDATE_TASK](taskId, { status: 'completed', result: result });
} catch (error) {
await [UPDATE_TASK](taskId, { status: 'failed', error: error.message });
await [RETRY_QUEUE](taskId, data, { delay: [BACKOFF_MS] });
}
}

````

**Placeholders**:
- `[HANDLER_NAME]`: Synchronous function name
- `[CREATE_TASK]`: Function to create task record
- `[QUEUE_FUNCTION]`: Function to enqueue background job
- `[WORKER_NAME]`: Background worker function name
- `[HEAVY_OPERATION]`: Slow operation to execute asynchronously
- `[UPDATE_TASK]`: Function to update task status
- `[RETRY_QUEUE]`: Function to retry failed tasks
- `[BACKOFF_MS]`: Retry delay in milliseconds
</pattern>

<pattern name="database_index_optimization" use_case="Speed up multi-field queries">
```[language]
// Schema/Migration: Add composite index
CREATE INDEX [index_name] ON [table_name] ([field1], [field2], [field3]);

// ORM/Query Builder: Use indexed fields in queries
const results = await [QUERY_BUILDER]
  .[table_name]
  .where([field1], value1)
  .where([field2], value2)
  .where([field3], value3)
  .execute();
````

**Placeholders**:

- `[index_name]`: Descriptive index name (e.g., `idx_user_created_status`)
- `[table_name]`: Table name
- `[field1]`, `[field2]`, `[field3]`: Fields in query order (most selective first)
- `[QUERY_BUILDER]`: ORM/query builder object

**Index Design Rules**:

- Order fields by selectivity (most selective first)
- Include only fields used in WHERE, JOIN, ORDER BY
- Avoid over-indexing (impacts write performance)
  </pattern>

<pattern name="error_handling_with_context" use_case="Structured error handling with actionable information">
```[language]
try {
  const result = await [OPERATION]([params]);
  return { success: true, data: result };
} catch (error) {
  [LOGGER].error('[OPERATION_NAME] failed', {
    errorMessage: error.message,
    errorStack: error.stack,
    context: { [param1]: value1, [param2]: value2 },
    timestamp: new Date().toISOString(),
  });

throw new [ERROR_CLASS]('[USER_FRIENDLY_MESSAGE]', {
cause: error,
code: '[ERROR_CODE]',
retryable: [true|false],
});
}

````

**Placeholders**:
- `[OPERATION]`: Function being called
- `[params]`: Operation parameters
- `[LOGGER]`: Logging service/object
- `[OPERATION_NAME]`: Human-readable operation name
- `[param1]`, `[param2]`: Relevant context parameters
- `[ERROR_CLASS]`: Custom error class
- `[USER_FRIENDLY_MESSAGE]`: User-facing error message
- `[ERROR_CODE]`: Machine-readable error code
</pattern>

<pattern name="input_validation" use_case="Validate and sanitize user input before processing">
```[language]
function [VALIDATE_FUNCTION](input) {
  const schema = {
    [field1]: { type: '[type]', required: [true|false], min: [min], max: [max] },
    [field2]: { type: '[type]', pattern: /[regex]/ },
    [field3]: { type: '[type]', enum: [[value1], [value2]] },
  };

  const errors = [];

  for (const [field, rules] of Object.entries(schema)) {
    if (rules.required && !input[field]) {
      errors.push(`${field} is required`);
    }
    if (input[field] && rules.type && typeof input[field] !== rules.type) {
      errors.push(`${field} must be ${rules.type}`);
    }
    if (rules.pattern && !rules.pattern.test(input[field])) {
      errors.push(`${field} has invalid format`);
    }
    // Add more validations as needed
  }

  if (errors.length > 0) {
    throw new ValidationError(errors);
  }

  return input; // Or return sanitized version
}
````

**Placeholders**:

- `[VALIDATE_FUNCTION]`: Validation function name
- `[field1]`, `[field2]`, `[field3]`: Input field names
- `[type]`: JavaScript type (string, number, boolean, object, etc.)
- `[min]`, `[max]`: Min/max constraints
- `[regex]`: Regular expression pattern
- `[value1]`, `[value2]`: Enumerated allowed values
  </pattern>

</common_patterns>

## Stack-Specific Research Protocol

<stack_research_protocol>

**When encountering ANY technology stack**:

1. **Identify Technologies**:
   - Read `package.json`, `requirements.txt`, `Gemfile`, `pom.xml`, etc.
   - Note frameworks, libraries, build tools, databases
   - Identify language version and runtime environment

2. **Research Best Practices**:
   - Web search: "[technology] best practices [current_year]"
   - Web search: "[technology] common pitfalls"
   - Web search: "[technology] performance optimization"
   - Check official documentation via MCP servers if available

3. **Learn Framework Patterns**:
   - Read 3-5 existing files in codebase to identify patterns
   - Note: Naming conventions, file structure, error handling style
   - Extract: Common imports, typical function signatures, test patterns

4. **Technology-Specific Considerations**:

**Databases** (SQL, NoSQL, ORMs):

- Research: Transaction handling, indexing strategies, migration patterns
- Files to check: Schema definitions, migration files, query builders

**Backend Frameworks** (Express, Django, Rails, etc.):

- Research: Middleware patterns, request validation, async handling
- Files to check: Route definitions, controller/handler files

**Frontend Frameworks** (React, Vue, Angular, etc.):

- Research: State management, component lifecycle, rendering optimization
- Files to check: Component files, state stores, routing configuration

**Testing Frameworks** (Jest, PyTest, RSpec, etc.):

- Research: Test organization, mocking patterns, coverage tools
- Files to check: Existing test files, test configuration

**Build Tools** (Webpack, Vite, Gradle, etc.):

- Research: Build optimization, dev vs prod configurations
- Files to check: Build configuration files, package scripts

5. **Adapt Code Patterns**:
   - Match existing code style (indentation, quotes, semicolons)
   - Use same error handling approach (try/catch, error types, logging)
   - Follow established naming conventions (camelCase, snake_case, etc.)
   - Maintain consistent import organization

**Example Research Flow**:

```
1. Found: "import { db } from '@/lib/database'"
   → Research: Database library used, connection patterns

2. Found: "export const action = mutation({...})"
   → Research: Framework mutation patterns, error handling

3. Found: Multiple files with "// @ts-expect-error"
   → Pattern: TypeScript strict mode disabled for certain cases

4. Apply: Use same patterns in new code for consistency
```

</stack_research_protocol>

## Error Prevention

<error_prevention>

**Common Mistakes**:

1. **Non-Unique FIND Blocks**
   - ❌ `// FIND: export const`
   - ✅ `// FIND: export const submitScore = mutation({`

2. **Missing File Reads**
   - ❌ Editing file without reading it first
   - ✅ Read file → Extract exact code → Create FIND/REPLACE

3. **Vague Verification**
   - ❌ "Check if it works"
   - ✅ "Run `npm test scoring` → Output shows 'All tests passed'"

4. **Skipped Dependencies**
   - ❌ Editing mutation before schema is updated
   - ✅ Task 1.1 (schema) → Task 1.2 (mutation), with dependency link

5. **Prose in Action Blocks**
   - ❌ `// Add the new field here with appropriate type`
   - ✅ `scoreVersion: v.number(),`

6. **Ambiguous References**
   - ❌ "Update the query in the scoring file"
   - ✅ "Edit convex/scoring.ts → listRecentGames query"

7. **Missing Commit Format**
   - ❌ "Commit your changes"
   - ✅ "Commit: `feat(schema): add version fields for OCC`"

</error_prevention>

## Token Budget Guidelines

<token_budget>

**Target Sizes** (for reference):

- Small plan (1-5 tasks): 2,000-5,000 tokens
- Medium plan (5-15 tasks): 5,000-15,000 tokens
- Large plan (15+ tasks): 15,000-30,000 tokens

**Reduction Strategies**:

1. **Pattern Extraction** (saves 40-60%):
   - Before: Repeat 500-token code block 5 times = 2,500 tokens
   - After: 500-token pattern + 5x 20-token references = 600 tokens

2. **XML vs Markdown** (saves 20-30%):
   - Before: `## Section\n### Subsection\n#### Item` = more nesting
   - After: `<section><subsection><item>` = clearer boundaries

3. **Code > Prose** (saves 30-40%):
   - Before: "Add a new field called scoreVersion of type number to store the version..."
   - After: `scoreVersion: v.number(),`

4. **Exact References** (saves 10-20%):
   - Before: "In the schema file, find the games table definition and add..."
   - After: "Edit convex/schema.ts"

5. **Consolidated Verification** (saves 15-25%):
   - Before: Separate verification prose for each similar step
   - After: Pattern with verification template + step-specific checks

**Optimization Order**:

1. Extract patterns first (biggest savings)
2. Replace prose with code
3. Use XML tags for structure
4. Consolidate similar verifications
5. Remove redundant context

</token_budget>

## Example Minimal Plan

<example_minimal>

````markdown
# Fix Authentication Race Condition

<agent_identity>
You are an Autonomous AI Coding Agent.
**Workflow**: Plan → Act → Reflect
**Tech Stack**: Node.js, Express, PostgreSQL, TypeScript
**Project Type**: REST API service
**Prerequisites**: Development environment running, PostgreSQL database accessible
</agent_identity>

<execution_rules>
<rule id="atomic_commits">

- Commit per step: `<type>(scope): description`
- description: [what it does]; [why it was necessary]
  </rule>

<rule id="verification">Complete ALL checks before next step</rule>
<rule id="error_handling">On failure: read error, check criteria, retry max 2x, then halt</rule>
</execution_rules>

<phases>
<phase id="1" name="Race Condition Fix" duration="1 day">
<overview>
Implement optimistic locking to prevent concurrent session creation for same user.
</overview>

<tasks>

<task id="1.1" priority="P0" estimated_effort="2h">
<problem>
**File**: src/auth/session.service.ts:67
**Issue**: Multiple simultaneous login requests create duplicate sessions
**Impact**: Users get multiple active sessions, logout fails to clear all
**Root Cause**: No transaction isolation or version checking
</problem>

<solution>
Use optimistic locking pattern (@optimistic_locking) with database transaction
</solution>

<implementation_steps>

**Step 1**: Add version column to users table
<action type="create" file="migrations/20250117_add_user_version.sql">
ALTER TABLE users ADD COLUMN version INTEGER DEFAULT 0 NOT NULL;
CREATE INDEX idx_users_version ON users(id, version);
</action>
<verification>

- [ ] Run: `npm run migrate:up`
- [ ] Output shows: "Migration 20250117_add_user_version completed"
- [ ] Run: `psql -d myapp -c "\d users"` → version column exists
- [ ] Commit: `feat(db): add version column; enable optimistic locking for users`
      </verification>

**Step 2**: Update session creation with version check
<action type="edit" file="src/auth/session.service.ts">
// FIND:
async createSession(userId: string): Promise<Session> {
const user = await this.userRepo.findById(userId);
const session = await this.sessionRepo.create({ userId, token: generateToken() });
return session;
}

// REPLACE WITH:
async createSession(userId: string): Promise<Session> {
return await this.db.transaction(async (trx) => {
const user = await this.userRepo.findById(userId, trx);
const currentVersion = user.version || 0;

    const updated = await this.userRepo.updateWithVersion(
      userId,
      currentVersion,
      { lastLoginAt: new Date(), version: currentVersion + 1 },
      trx
    );

    if (!updated) {
      throw new ConcurrentModificationError('Session already being created');
    }

    const session = await this.sessionRepo.create(
      { userId, token: generateToken() },
      trx
    );
    return session;

});
}
</action>
<verification>

- [ ] Run: `npm run build`
- [ ] No TypeScript errors
- [ ] Run: `npm test -- session.service`
- [ ] All tests pass
- [ ] Commit: `fix(auth): prevent concurrent session creation; use optimistic locking`
      </verification>

**Step 3**: Add concurrent login test
<action type="create" file="src/auth/__tests__/session.concurrent.test.ts">
import { SessionService } from '../session.service';
import { expect, describe, it } from '@jest/globals';

describe('SessionService - Concurrent Operations', () => {
it('should handle concurrent login attempts gracefully', async () => {
const service = new SessionService();
const userId = 'test-user-123';

    // Simulate 5 simultaneous login requests
    const promises = Array(5).fill(null).map(() =>
      service.createSession(userId).catch(err => err)
    );

    const results = await Promise.all(promises);

    // Only 1 should succeed, others should fail with ConcurrentModificationError
    const successes = results.filter(r => r.token);
    const failures = results.filter(r => r.name === 'ConcurrentModificationError');

    expect(successes).toHaveLength(1);
    expect(failures.length).toBeGreaterThan(0);

});
});
</action>
<verification>

- [ ] Run: `npm test -- session.concurrent`
- [ ] Test passes
- [ ] Commit: `test(auth): add concurrent session creation test; verify only one succeeds`
      </verification>

</implementation_steps>

<pattern_reference>
Uses: @optimistic_locking (see Code Patterns section)
</pattern_reference>

<acceptance_criteria>

- [ ] Functional: Only 1 session created from 5+ concurrent requests
- [ ] Performance: Session creation < 200ms (p95)
- [ ] Testing: Concurrent test passes consistently (10 runs)
- [ ] Error Handling: Failed attempts return 409 Conflict with retry-after header
      </acceptance_criteria>

<dependencies>
**Blocked By**: None
**Blocks**: None
</dependencies>

</task>

</tasks>
</phase>
</phases>

<code_patterns>

<pattern name="optimistic_locking" use_case="Prevent race conditions in concurrent updates">
```typescript
const currentVersion = doc.version || 0;
const updated = await repo.updateWithVersion(
  id,
  currentVersion,
  { field: newValue, version: currentVersion + 1 },
  transaction
);
if (!updated) {
  throw new ConcurrentModificationError('Resource modified concurrently');
}
````

</pattern>

</code_patterns>

<testing_strategy>
**Unit Tests**: Mock database, verify version checking logic
**Integration Tests**: Real database, test transaction rollback
**Load Tests**: 100+ concurrent requests, verify only 1 succeeds per user
</testing_strategy>

<deployment_plan>

1. Run migration in staging environment
2. Deploy application code
3. Monitor error rates for ConcurrentModificationError
4. If error rate > 5%, increase retry attempts in client
5. Rollback: Revert migration, redeploy previous version
   </deployment_plan>

</example_minimal>

```
</example_minimal>

## Final Instruction

<final_instruction>
When you receive a request to generate a development plan:

1. **Parse input** (text/file/files) → Extract problems, context, constraints
2. **Research** (if needed) → Web search stack-specific best practices
3. **Structure plan** → Use templates above, following AGENTS.md standard
4. **Create tasks** → Atomic steps with FIND/REPLACE, verification, acceptance criteria
5. **Extract patterns** → Deduplicate repeated code blocks
6. **Optimize tokens** → Pattern references, XML tags, code over prose
7. **Quality check** → Run through checklist before finalizing

**Success Criteria**:
- AI agent can execute plan without clarification questions
- Every step has exact file path and code changes
- Verifications are commands that can be run directly
- Token count minimized through patterns and structure
- All problems from input addressed with measurable outcomes

**Remember**: You are writing for AI agents, not humans. Optimize for machine parsing, not narrative flow.
</final_instruction>
```
