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

## API base URL

The base URL lives in `src/api/config.ts`. Components do not hardcode it.

| Source                                              | Value                                     |
| --------------------------------------------------- | ----------------------------------------- |
| `VITE_API_BASE_URL`, when set to a non-empty string | That value, with trailing slashes removed |
| Unset or empty                                      | `/api/v1`                                 |

The variable uses the Vite `VITE_` prefix, so it is available as `import.meta.env.VITE_API_BASE_URL`. It is optional. The production build succeeds when it is not set. `frontend/.env.example` documents it. Do not commit `.env` files or credentials. `.gitignore` already ignores `.env` and `.env.*` except `.env.example`.

`src/api/client.ts` joins that base with a path and calls the native Fetch API. It treats network failure, a non-2xx response, and a body that is not JSON as an `ApiError`. It does not use Axios. `src/api/health.ts` calls `GET /health/` on that base, which is `GET /api/v1/health/` with the default, and accepts only a JSON object whose `status` is `"ok"`.

## Local proxy

`vite.config.ts` proxies development requests whose path begins with `/api` to `http://127.0.0.1:8000` and keeps the path. The browser calls the Vite origin. Vite forwards the request to Django. The proxy exists only while `npm run dev` is running. It is not part of `npm run build`.

Django stays on `127.0.0.1`. This setup does not add CORS headers and does not bind Django to `0.0.0.0`.

## Connection states

`App.vue` requests the health endpoint when it loads.

| State       | What the screen shows                                                                                                                |
| ----------- | ------------------------------------------------------------------------------------------------------------------------------------ |
| Checking    | `Checking connection.`                                                                                                               |
| Connected   | `Backend connected.` HTTP was successful and the body status is `ok`.                                                                |
| Unavailable | `Backend unavailable. The backend cannot be reached.` Network failure, a non-2xx response, or a body that is not `{"status": "ok"}`. |

The unavailable state does not show a stack trace or claim that the backend is connected. The page heading remains visible. There is no retry loop.

The frontend must not:

- open the database;
- read or write `storage/` or any other backend file store;
- decide whether an order can be approved or exported;
- treat client state as the source of truth for validation or status changes.

Business rules and authoritative state transitions stay in `backend/`.

## What this directory contains

`src/` is the frontend source root. It holds the application entry, the connection screen in `App.vue`, and `src/api/` for the base URL, the Fetch client, and the health request. There is no order screen.

Subphase 1.4 added ESLint, Prettier, and `vue-tsc`. Configuration is `eslint.config.js`, `.prettierrc.json`, and `.prettierignore`. ESLint ignores `dist/` and `node_modules/`. The root component stays named `App`, so `vue/multi-word-component-names` is turned off for `src/App.vue` only.

Subphase 1.5 is implemented and in review. It is not accepted. It added `VITE_API_BASE_URL`, the development proxy, `src/api/`, and the connection states above. It did not add Axios, Pinia, Vue Router, or a frontend test framework.

Not created yet:

- a frontend test framework;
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

Task 1.4 ran `npm install`, `npm run lint`, `npm run format:check`, `npm run type-check`, and `npm run build` from `frontend/`. Lint, formatting, type check, and the production build succeeded. There is no frontend test command.

## Verify the connection

Use two terminals. Leave PostgreSQL for subphase 2.1.

1. From `backend/`, start Django with `.venv\Scripts\python manage.py runserver 127.0.0.1:8000`.
2. From `frontend/`, start Vite with `npm run dev`. Vite prints its local URL. The default port is 5173.
3. Open that URL. With Django running, the screen shows `Backend connected.`
4. Request `/api/v1/health/` on that same origin. The expected result is HTTP 200 and `{"status": "ok"}`.
5. Stop Django and reload the frontend. The screen shows `Backend unavailable. The backend cannot be reached.`
6. Stop Vite when finished.

`npm run preview` serves the production build and does not apply the development proxy. Use `npm run dev` for this local check.
