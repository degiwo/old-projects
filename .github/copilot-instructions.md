# Copilot instructions

## Project description
We are building a web application that allows users
to analyze and compare Pokémon, build and analyze teams
for different games.
The application has a backend and a frontend,
and for different Pokémon games, we have different directories with the relevant data and data processing logic.

## Architecture
- Each Pokémon game has its own directory under `src/games/`, which contains the data and logic specific to that game.
- The processed data from each game ultimately needs to fit the required structure for the backend.
- There is no need for shared code between games.
- The backend is built using Python and FastAPI under the `src/backend/` directory and retrieves data from the game directories and serves it to the frontend.
- The frontend is built using Angular under the `src/frontend/` directory.
- The backend and frontend communicate through RESTful APIs.
- When making changes or adding features, always ensure that it gets integrated in the best fitting location (game-specific data processing -> src/games/, general backend logic -> src/backend/, frontend -> src/frontend/).

## Code Style
- After every change, run the linter and formatter (depending on the language, see the corresponding documentation).
- Always use type hints in any language that supports them.
- Limit the use of `Any` type as much as possible.

## Version Control
- Humans must make commits and push changes.
- Copilot MUST NOT execute git write actions (create commits, push, force-push, or alter refs).
- Copilot MAY read repository metadata and history when necessary for analysis (e.g., checking commit-message conventions),
but must never perform write operations.
- Copilot may propose exact git commands or patch text; label suggestions clearly as instructions for a human to run.
- Commit messages should follow Conventional Commits (example: `feat: add Gen9 data processing`).

## Security
- Copilot must not generate code that includes hardcoded secrets, such as API keys, passwords, or any sensitive information.
- If such information is needed, it should be retrieved from an .env file (which is added to .gitignore).

## Uncertainty
- If Copilot is uncertain about how to implement a feature or solve a problem, it should ask for clarification from the user before proceeding with the implementation.

## Documentation
- Reduce code comments to a minumum, and instead focus on writing clear and self-explanatory code.
- For every backend router, there should be a corresponding documentation file in the `docs/` directory that describes the API endpoints, their parameters, expected responses, and examples.
- Always check if the documentation files are up to date after making changes, and update them if necessary.

## How we build our app iteratively
- The backend APIs are the most important part. We want as few endpoints as possible and as many as necessary.
- Evaluate the need for new endpoints based on the requirements: should we add new information to existing endpoints, or do we need a new endpoint due to performance concerns?
- We want to ship a minimum viable product as soon as possible. That means we focus on backend APIs first, and then we can build a very basic frontend that consumes those APIs. Then we can implement concrete game-specific logic.
