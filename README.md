# Live Ping Monitor

Simple example of a real-time ping monitoring application demonstrating GraphQL queries, mutations, and subscriptions with WebSocket support.

## Architecture

This project consists of three components:

- **Frontend**: Next.js 15 + React 19 + Apollo Client + TypeScript
- **Backend (Go)**: Go + gqlgen GraphQL server
- **Backend (Python)**: Python + Strawberry GraphQL + FastAPI

Both backends implement the same GraphQL schema and are interchangeable.

## Features

GraphQL Queries - Fetch the last ping timestamp  
GraphQL Mutations - Send a new ping  
GraphQL Subscriptions - Real-time updates via WebSocket  
CORS enabled for cross-origin requests  
Auto-ping every 1-3 seconds from frontend  
Live timestamp updates in the UI

## Project Structure

```
example-graphQl/
├── frontend/          # Next.js React application
├── backend/           # Go GraphQL server
├── backend-py/        # Python GraphQL server
└── README.md
```

## Getting Started

### Option 1: Go Backend

**Prerequisites:** Go 1.21+

```bash
# Start the backend
cd backend
go run server.go

# Server runs on http://localhost:8080
# GraphQL Playground: http://localhost:8080/
```

### Option 2: Python Backend

**Prerequisites:** Python 3.10+

```bash
# Start the backend
cd backend-py
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python3 server.py

# Server runs on http://localhost:8080
# GraphiQL Playground: http://localhost:8080/query
```

### Frontend

**Prerequisites:** Node.js 18+

```bash
# Install dependencies
cd frontend
npm install

# Start the development server
npm run dev

# Frontend runs on http://localhost:3000
```

## GraphQL Schema

```graphql
scalar Time

type Query {
  lastPing: Time
}

type Mutation {
  ping: Time!
}

type Subscription {
  pingUpdated: Time!
}
```

## Example Operations

### Query Last Ping

```graphql
query {
  lastPing
}
```

### Send a Ping

```graphql
mutation {
  ping
}
```

### Subscribe to Ping Updates

```graphql
subscription {
  pingUpdated
}
```

## Technology Stack

### Frontend

- **Next.js 15** - React framework with App Router
- **React 19** - UI library
- **Apollo Client** - GraphQL client with caching
- **graphql-ws** - WebSocket client for subscriptions
- **TypeScript** - Type safety
- **Tailwind CSS** - Styling

### Backend (Go)

- **gqlgen** - GraphQL server generator
- **gorilla/websocket** - WebSocket support
- **Go 1.21+**

### Backend (Python)

- **Strawberry GraphQL** - Code-first GraphQL library
- **FastAPI** - Modern web framework
- **uvicorn** - ASGI server
- **Python 3.10+**

## Development

The frontend automatically connects to the backend at `http://localhost:8080/query`. Make sure the backend is running before starting the frontend.

Both Go and Python backends expose the same GraphQL endpoint and are functionally identical.
