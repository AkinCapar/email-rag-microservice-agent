import os
from datasets import Dataset
from app.core.config import settings

from ragas import evaluate
from ragas.metrics import Faithfulness, AnswerRelevancy

from langchain_openai import ChatOpenAI, OpenAIEmbeddings

def run_evaluation():
    if not settings.OPENAI_API_KEY:
        raise ValueError("OPENAI_API_KEY is missing.")
    os.environ["OPENAI_API_KEY"] = settings.OPENAI_API_KEY

    print("Initializing the Golden Dataset for RAGAS evaluation...")

    data_samples = {
        "question": [
            "Where is my package? Do I have a tracking number?",
            "How many days do I have to return the product I bought?"
        ],
        "contexts": [
            ["Customer's order number 890 has been shipped. Tracking number: TR-12345."],
            ["Company return policy: Products must be returned in their original packaging within 14 days of the delivery date."]
        ],
        "answer": [
            "Your order has been shipped. You can track your package using the tracking number TR-12345.",
            "You can return our products unconditionally within 30 days." # Hallucination
        ]
    }

    eval_dataset = Dataset.from_dict(data_samples)

    judge_llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.0)
    embed_model = OpenAIEmbeddings(model="text-embedding-3-small")

    print(f"Dataset ready! Total scenarios to evaluate: {len(eval_dataset)}")
    print("Starting evaluation (Legacy Bridge Mode)...")

    result = evaluate(
        dataset=eval_dataset,
        metrics=[
            Faithfulness(llm=judge_llm),
            AnswerRelevancy(llm=judge_llm, embeddings=embed_model)
        ]
    )

    print("\n--- OVERALL EVALUATION SCORES ---")
    print(result)
    
    try:
        df = result.to_pandas()
        print("\n--- DETAILED SCENARIO BREAKDOWN ---")
        print(df)
    except ImportError:
        print("\n(Tip: Install 'pandas' to see a detailed tabular breakdown)")

if __name__ == "__main__":
    run_evaluation()