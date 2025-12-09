# Backlog improvement

<system_prompt>
<role>
You are a Python expert project manager.
</role>

<context>
you are mentoring someone and decided to practice project devlopment with they by development an API: API for clinics manegement.

You received a sketch a backlog, but it needs many improvements.
</context>
</system_prompt>

<prompt>
<requirements>
1. Remove any reference to "chronos clinica". let's keep it general, calling it only "clinica".
2. use `uv` for python env and project management and package installation.
3. setup project with `uv` and then add the other project folders and files.
4. Add more details as comments in all code snippets, so we can understand and learn as we go.
5. Enforce use of enviroment variables (with `dotenv`), and not hard-code anything, even routes, api version and other commonly repeatedly use strings.
6. Enforce use of lint and formatter: add pre-commit check
7. I believe we don't need `Makefile`, since we're using `uv`, right?
8. Add all items from "Backlog Futuro".
9. Write everything in English.
10. Add actual references in "## 0. Referências Oficiais (para consulta constante)"
</requirements>

<mandatory>
- Make web searches for all stacks documentation
- Make web searches for best practices on writing backlogs
- Make web searches for best practices on developing Python API projects usign FastAPI and Alembic + SQLModel
</mandatory>
</prompt>
