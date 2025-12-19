# Frontend

## Tech Stack

This project was bootstrapped with vite using the react-ts template.

It also uses the @hey-api/openapi-ts" package to generate an API client from the backend OpenAPI specification.

## Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install --include=dev
   ```

If you want to run the application during developement, you can use the following command:

```bash
# make sure the api client is up to date (in case the backend has changed)
npm run generate:api

# run dev server
npm run dev
```

The application will be available at `http://localhost:5173`

## Tests

Currently there is no test suite for the frontend.
