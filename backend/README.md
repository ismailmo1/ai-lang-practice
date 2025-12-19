# Backend

## Tech Stack

This is a fastapi project using pydantic-ai for llm validation.

## Setup

1. Ensure you have `uv` installed.

2. run the app in development mode

```bash
uv run fastapi dev
```

The api docs will be available at `http://localhost:8000/docs`

## Tests

the key focus has been to increase the number of fast unit tests, and fewer end-to-end tests following the wisdom of the
test pyramid. There aren't currently any tests/evals for the AI service, but this is intended to run separately i.e. in
a different CI step due to cost and speed considerations.

You can run the tests using:

```bash
uv run pytest
```

