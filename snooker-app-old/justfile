run-backend:
    cd apps/backend/src/teambuilder_backend && \
    uv run fastapi dev

check-backend:
    cd apps/backend/src/teambuilder_backend && \
    uv run ruff format && \
    uv run ruff check --fix

run-frontend:
    cd apps/frontend && npm start

check-frontend:
    cd apps/frontend && \
    npm run lint --fix && \
    npx prettier . --write && \
    ng test
