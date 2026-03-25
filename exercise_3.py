import os
from redisvl.extensions.router import SemanticRouter, Route
from redisvl.utils.vectorize import HFTextVectorizer

os.environ["TOKENIZERS_PARALLELISM"] = "false"


genai_route = Route(
    name="genai_programming",
    references=[
        "how does GPT work?",
        "explain transformers in machine learning",
        "how to build an AI model",
        "what is LLM in programming",
        "generate code using AI"
    ],
    metadata={"category": "genai", "priority": 1},
    distance_threshold=0.7
)

scifi_route = Route(
    name="scifi_entertainment",
    references=[
        "best sci-fi movies",
        "movies about space and aliens",
        "science fiction tv shows",
        "interstellar and star wars",
        "futuristic movies and series"
    ],
    metadata={"category": "scifi", "priority": 2},
    distance_threshold=0.72
)

classical_route = Route(
    name="classical_music",
    references=[
        "mozart symphony",
        "beethoven classical music",
        "baroque music composers",
        "classical piano music",
        "orchestra and symphony"
    ],
    metadata={"category": "music", "priority": 3},
    distance_threshold=0.68
)


router = SemanticRouter(
    name="semantic-router-challenge",
    vectorizer=HFTextVectorizer(),
    routes=[genai_route, scifi_route, classical_route],
    redis_url="redis://172.16.22.23:12000",  
    overwrite=True
)


queries = [
    "How do large language models generate text?",
    "Recommend me sci-fi movies about space",
    "Who is Beethoven?",
    "How to use AI in coding?",
    "Tell me about orchestras"
]

print("\n=== ROUTING RESULTS ===\n")

for q in queries:
    result = router(q)
    print(f"Query: {q}")
    print(f"Route: {result.name}")
    print("-" * 40)