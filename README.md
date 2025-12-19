# AI-assisted Language Practice

To run this project locally:

1. ensure you have docker-compose installed

2. run `docker-compose up`

This will start the application on `http://localhost:3000`

By default, this will use the stub service. To run with an LLM (openai supported only) you can modify the 
[docker-compose file](./docker-compose.yml):

```diff
    environment:
      - DATABASE_URL=sqlite:////data/irregular_verbs.db
-      - USE_STUB_SERVICE=true
+      - USE_STUB_SERVICE=false
      - CORS_ORIGINS=http://localhost:3000
      # Uncomment and set these if using OpenAI
-      # - OPENAI_API_KEY=${OPENAI_API_KEY}
+      # - OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

## Scope and tradeoffs

1. In stub mode, only past simple tense is supported. In LLM mode, all tenses are supported.
This was to reduce the amount of hardcoded mapping work required for the stub service - in hindsight this could've been
generated with the help of an AI tool to cover more tenses.

1. Base verbs and difficulty are hardcoded.
Both the stub service and ai service use hardcoded lists of base verbs and difficulty levels. Although the AI service could
generate verbs and difficulties dynamically, this was avoided to keep the difficulty levels consistent between sessions.

1. Only a single user is supported.
This was mostly to reduce scope for authentication and user management implementation for this exercise - although this
could have been made easier with the choice of a batteries-included framework like Django.

1. SQLite is used as the database.
This was to reduce the complexity of initial setup for this exercise although the addition of docker-compose has made this easier
for local setup.

1. Minimal frontend implementation.
The frontend has minmal styling, and error handling is basic. I've tried to minimise external dependencies like a router
and query client - but in a production system these would be useful additions to prevent boilerplate code and improve user experience.

1. No CI/CD pipeline
This was to reduce scope for this exercise, but in a production system this would be essential. Currently the api sdk is
commited to this repo but this could be built and published as part of a CI/CD pipeline to ensure synchronisation between
frontend and backend.
