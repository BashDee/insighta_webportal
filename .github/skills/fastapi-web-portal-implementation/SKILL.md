---
name: fastapi-web-portal-implementation
description: 'Implement and evolve a FastAPI + Jinja2 + htmx demographic web portal that consumes an external backend API. Use when building portal pages, auth redirects, and integrations for GET /api/classify, POST/GET/DELETE /api/profiles, GET /auth/github, and GET /auth/github/callback without re-implementing backend business logic.'
argument-hint: 'Provide phase, constraints, and target files or endpoints to implement.'
user-invocable: true
---

# FastAPI Web Portal Implementation

## When To Use
- Build a server-rendered portal on top of an already deployed backend.
- Add UI integrations for classify and profile CRUD via existing API endpoints.
- Route login through backend GitHub OAuth endpoints.
- Implement dashboard/profiles/search/account pages with htmx updates.
- Keep parity with existing API contracts without forking backend logic.

## Workflow
1. Validate current project structure and identify API routes that must remain unchanged.
2. Configure backend base URL and portal-side proxy/pass-through routes.
3. Implement auth redirect pass-through for `GET /auth/github` and `GET /auth/github/callback`.
4. Implement portal integration routes for `GET /api/classify` and `POST/GET/DELETE /api/profiles`.
5. Add web routes and Jinja2 templates for login, dashboard, profiles, profile detail, search, and account pages.
6. Integrate htmx interactions for classify/profile list updates while preserving progressive enhancement.
7. Verify endpoint parity, error handling, and run tests/lint checks.

## Outputs
- External-backend endpoint integration for classify and profile CRUD.
- Auth redirect pass-through for GitHub OAuth endpoints.
- Reusable template/components and static assets.
- Portal behavior consistent with backend endpoint contract.
- Updated implementation checklist and deployment notes.

## References
- Implementation checklist: [portal-implementation-plan](./references/portal-implementation-plan.md)
