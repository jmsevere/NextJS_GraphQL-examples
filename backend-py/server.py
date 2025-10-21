from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from strawberry.fastapi import GraphQLRouter
from schema import schema

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

graphql_app = GraphQLRouter(
    schema,
    graphiql=True,
)

app.include_router(graphql_app, prefix="/query")

if __name__ == "__main__":
    import uvicorn
    print("🚀 GraphQL server starting on http://localhost:8080")
    print("📊 GraphiQL playground: http://localhost:8080/query")
    uvicorn.run(app, host="0.0.0.0", port=8080)
