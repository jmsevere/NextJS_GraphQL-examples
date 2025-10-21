# Backend

GraphQL server built with Go and gqlgen.

## Setup

```bash
go mod download
```

## Run

```bash
go run server.go
```

Server starts on http://localhost:8080

## GraphQL Playground

Visit http://localhost:8080 to access the GraphQL playground.

## API

- **Query**: `lastPing` - Returns the last ping timestamp
- **Mutation**: `ping` - Creates a new ping and returns timestamp
- **Subscription**: `pingUpdated` - Real-time updates when pings occur
