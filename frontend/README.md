# Frontend

This directory is the Order Desk user interface.

Approved stack for the local synthetic MVP:

- Vue 3
- TypeScript
- Vite
- CSS, including scoped CSS in single-file components

Package manager: **npm**. It is the package manager already provided with Node.js, so no second package manager is installed.

Selected versions, also recorded in `package.json` and `package-lock.json`:

| Package                  | Version | Role                                               |
| ------------------------ | ------- | -------------------------------------------------- |
| `vue`                    | 3.5.47  | Vue 3                                              |
| `vite`                   | 8.4.1   | Build tool                                         |
| `@vitejs/plugin-vue`     | 6.1.1   | Vite Vue integration                               |
| `typescript`             | 5.9.3   | TypeScript                                         |
| `vue-tsc`                | 3.4.0   | Vue and TypeScript type check                      |
| `eslint`                 | 10.16.0 | Linting                                            |
| `@eslint/js`             | 10.0.1  | ESLint recommended JavaScript rules                |
| `eslint-plugin-vue`      | 10.13.0 | Vue lint rules                                     |
| `typescript-eslint`      | 8.74.0  | TypeScript lint rules                              |
| `prettier`               | 3.10.2  | Formatting                                         |
| `eslint-config-prettier` | 10.1.9  | Turns off ESLint rules that conflict with Prettier |

Vite 8.4.1 and `@vitejs/plugin-vue` 6.1.1 require Node.js `^20.19.0 || >=22.12.0`. ESLint 10.16.0 requires Node.js `^20.19.0 || ^22.13.0 || >=24`. These checks ran on Node.js v26.14.0 and npm 11.21.3. TypeScript stays on 5.9.3. `vue-tsc` 3.4.0 accepts that version.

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

Subphase 1.4 added ESLint, Prettier, and `vue-tsc`. Configuration is `eslint.config.js`, `.prettierrc.json`, and `.prettierignore`. ESLint ignores `dist/` and `node_modules/`. The root component stays named `App`, so `vue/multi-word-component-names` is turned off for `src/App.vue` only.

Not created yet:

- a frontend test framework;
- API client and health-check screen (subphase 1.5);
- feature directories such as orders, documents, review, and export (the phases that build those screens).

The logical target for those later directories is section 5 of `docs/13_ARCHITECTURE_DECISIONS.md`.

`node_modules/` and `dist/` are local install and build output. `.gitignore` excludes them.

## Local commands

Run these from `frontend/`.

| Step                         | Command                |
| ---------------------------- | ---------------------- |
| Install dependencies         | `npm install`          |
| Lint                         | `npm run lint`         |
| Format                       | `npm run format`       |
| Check formatting             | `npm run format:check` |
| Type check                   | `npm run type-check`   |
| Start the development server | `npm run dev`          |
| Production build             | `npm run build`        |
| Preview the production build | `npm run preview`      |

Task 1.4 ran `npm install`, `npm run lint`, `npm run format:check`, `npm run type-check`, and `npm run build` from `frontend/`. Lint, formatting, type check, and the production build succeeded. `npm run dev` and `npm run preview` were not started. There is no frontend test command.
