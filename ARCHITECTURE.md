# Insighta Web Portal Architecture

## Overview
This application is a thin FastAPI + Jinja2 + htmx web portal that acts as a presentation layer over a backend API. All business logic, validation, authentication, and data persistence are handled by the backend. The frontend is responsible only for rendering, routing, and minimal progressive enhancement.

---

## High-Level Architecture

```mermaid
graph TD
    subgraph Frontend (Portal)
        A[User Browser]
        B[Jinja2 Templates]
        C[htmx.js]
        D[Minimal JS/CSS]
    end
    subgraph FastAPI Web Portal
        E[FastAPI Route Layer]
        F[Proxy/Adapter Layer]
    end
    subgraph Backend API - Exist on a different Repo
        G[FastAPI Backend] 
        H[Supabase Postgres]
        I[External APIs (Genderize, Agify, Nationalize)]
    end
    A-->|HTTP/HTML/htmx|B
    B-->|htmx AJAX|E
    C-->|htmx AJAX|E
    D-->|CSRF/UX|E
    E-->|Proxy/Adapter|F
    F-->|REST API|G
    G-->|DB|H
    G-->|External API|I
```

---

## Components

### 1. Frontend (Presentation Layer)
- **Jinja2 Templates**: Rendered server-side, minimal logic, includes base, navbar, dashboard, profiles, etc.
- **htmx.js**: Enables progressive enhancement and AJAX interactions mapped directly to backend endpoints.
- **Minimal JS/CSS**: Only for CSRF header and basic UI; no business logic or session management.

### 2. FastAPI Web Portal
- **Route Layer**: Maps URLs to templates and proxies requests to backend API.
- **Proxy/Adapter Layer**: Forwards requests, attaches auth headers/cookies, and normalizes backend responses for the UI.

### 3. Backend API (Single Source of Truth) - Exist on a different Repo
- **FastAPI Backend**: Implements all business logic, validation, RBAC, and OAuth.
- **Supabase Postgres**: Stores profile and user data.
- **External APIs**: Genderize, Agify, Nationalize for enrichment.

---

## Data Flow
1. **User** interacts with the portal via browser (HTML/htmx).
2. **Frontend** renders templates and issues htmx requests for dynamic actions.
3. **Portal** proxies these requests to the backend API, attaching any required headers/cookies.
4. **Backend API** performs all business logic, validation, and data persistence.
5. **Responses** are normalized and rendered by the frontend.

---


## Security & Auth
- All `/api/*` endpoints require a valid bearer token (stateless, backend-validated).
- OAuth login is initiated via `/auth/github` and completed via `/auth/github/callback`.
- No frontend session refresh or token lifecycle logic; all handled by backend.

### B. Web Authentication Flow

| Step | Actor         | Action/Description                                 |
|------|--------------|----------------------------------------------------|
| 1    | User         | Clicks "Continue with GitHub"                      |
| 2    | Frontend     | Redirects browser to `/auth/github`                |
| 3    | Backend      | Issues GitHub OAuth redirect (PKCE)                |
| 4    | User/GitHub  | User authenticates and authorizes app on GitHub    |
| 5    | GitHub       | Redirects browser to `/auth/github/callback` (dont load the page on UI)       |
| 6    | Backend      | Processes callback, exchanges code for identity    |
| 7    | Backend      | Sets secure cookies/session, redirects to portal   |
| 8    | User         | Session is established, portal access is granted   |
| 9    | Frontend     | Redirect to Dashbaord page   |

**Notes:**
- OAuth is handled directly in the browser; no client-side token logic.
- All session and token management is backend-only and stateless.

---

## Progressive Enhancement
- htmx enables AJAX updates for forms and lists, but all core functionality works with plain HTML.
- Minimal JS is used only for CSRF protection and htmx integration.

---

## Key Principles
- **Backend is the single source of truth** for all data, validation, and auth.
- **Frontend is a thin, stateless presentation layer**.
- **No duplicated business logic** in the frontend.
- **All UI actions map directly to backend contract endpoints**.

---

## Directory Structure (Key Parts)

```
app/
  main.py
  api/
    auth.py
    proxy.py
    web.py
  core/
    config.py
    csrf.py
    security.py
  services/
    backend_client.py
web/
  static/
    css/
    js/
  templates/
    base.html
    dashboard.html
    profiles.html
    ...
```

---

## Diagram

See the Mermaid diagram above for a visual summary.
