# Frontend

This directory is the Order Desk user interface.

Approved stack for the local synthetic MVP:

- Vue 3
- TypeScript
- Vite
- CSS, including scoped CSS in single-file components

Package manager: **npm**. It is the package manager already provided with Node.js, so no second package manager is installed.

Selected versions, also recorded in `package.json` and `package-lock.json`:

| Package | Version | Role |
|---|---|---|
| `vue` | 3.5.47 | Vue 3 |
| `vite` | 8.4.1 | Build tool |
| `@vitejs/plugin-vue` | 6.1.1 | Vite Vue integration |
| `typescript` | 5.9.3 | TypeScript |

Vite 8.4.1 and `@vitejs/plugin-vue` 6.1.1 require Node.js `^20.19.0 || >=22.12.0`. The production build ran on Node.js v26.14.0 and npm 11.21.3. TypeScript stays on 5.9.3. TypeScript 7.0.2 was not selected: this subphase does not run a separate type check, and that check belongs to subphase 1.4.

Vue Router and Pinia are not installed. This shell has no routes and no shared application state. The approved architecture still names Vue Router for later navigation and Pinia only where shared state is needed.

## Responsibility

The frontend owns screens and client-side interaction. It talks to the backend only through the documented REST API.

The frontend must not:

- open the database;
- read or write `storage/` or any other backend file store;
- decide whether an order can be approved or exported;
- treat client state as the source of truth for validation or status changes.

Business rules and authoritative state transitions stay in `backend/`.

## What this directory contains

`src/` is the frontend source root. It holds the application entry and one foundation component. There is no API client and no order screen.

Not created yet:

- lint, format, and type-check tools (subphase 1.4);
- API client and health-check screen (subphase 1.5);
- feature directories such as orders, documents, review, and export (the phases that build those screens).

The logical target for those later directories is section 5 of `docs/13_ARCHITECTURE_DECISIONS.md`.

`node_modules/` and `dist/` are local install and build output. `.gitignore` excludes them.

## Local commands

Run these from `frontend/`.

| Step | Command |
|---|---|
| Install dependencies | `npm install` |
| Start the development server | `npm run dev` |
| Production build | `npm run build` |
| Preview the production build | `npm run preview` |

`npm install` and `npm run build` were run for task 1.2.5. `npm run dev` and `npm run preview` are defined and were not started. Lint, format, and type-check scripts are not defined; they belong to subphase 1.4.
