# GraphQL Backend (Python)

Python implementation of the ping monitoring GraphQL backend using Strawberry GraphQL and FastAPI.

## Setup

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the server:**
   ```bash
   python3 server.py
   ```

   The server will start on `http://localhost:8080`

3. **Access GraphiQL playground:**
   Open `http://localhost:8080/query` in your browser

## GraphQL Schema

### Query
- `lastPing: Time` - Get the timestamp of the last ping

### Mutation
- `ping: Time!` - Send a ping and get the current timestamp

### Subscription
- `pingUpdated: Time!` - Subscribe to real-time ping updates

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

## Features

- GraphQL query, mutation, and subscription support
- WebSocket support for real-time subscriptions
- CORS enabled for frontend integration
- GraphiQL playground for testing
- Compatible with the React frontend
