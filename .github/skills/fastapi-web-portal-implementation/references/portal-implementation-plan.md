# Portal Implementation Plan

## Integration Contract

- `GET /api/classify`
- `POST /api/profiles`
- `GET /api/profiles`
- `DELETE /api/profiles`
- `GET /auth/github`
- `GET /auth/github/callback`

## Phase 1 Portal Integration

- Configure `BACKEND_BASE_URL` for the external backend.
- Add proxy/pass-through routes for classify and profile endpoints.
- Add auth redirect pass-through routes for GitHub OAuth endpoints.

## Phase 2 Frontend Foundation

- Configure FastAPI static files + Jinja2 templates.
- Add base layout and shared components.
- Add login page and auth redirect behavior.

## Phase 3 Core Pages

- Dashboard with classify quick action.
- Profiles list with filters and backend-connected results.
- Search/classify with delayed query submit.
- Profile detail with admin-only edit/delete controls.
- Account page with preference updates and session details.

## Phase 4 Quality And Security

- Add responsive styles and theme toggle.
- Add 404/500 pages.
- Add endpoint and middleware tests.
- Verify CSRF/session/cookie flags and headers.

## Security Baseline

- Forward only required auth/CSRF headers from portal to backend.
- Keep OAuth and token issuance in backend source-of-truth service.
- Avoid exposing sensitive credentials in URL or JavaScript.
- Keep endpoint parity with backend contract; do not invent incompatible API routes.
