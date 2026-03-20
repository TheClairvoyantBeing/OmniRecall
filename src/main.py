import sys
import os
import argparse
import glob
from src.ingest.html_parser import parse_my_activity
from src.ingest.pdf_parser import parse_pdf
from src.ingest.image_parser import ImageParser
from src.ingest.chunker import chunk_activities, chunk_text, format_activity_chunk
from src.memory.vector_store import VectorStore
from src.llm.mistral_client import MistralClient
from src.rag.retriever import Retriever

def ingest_file(file_path, vs, image_parser):
    """
    Ingests a single file based on its extension.
    """
    if not os.path.exists(file_path):
        print(f"Error: File {file_path} not found.")
        return

    ext = os.path.splitext(file_path.lower())[1]
    filename = os.path.basename(file_path)

    if ext == ".html":
        activities = parse_my_activity(file_path)
        chunks = chunk_activities(activities)
        metadatas = [{'product': a['product'], 'timestamp': a['timestamp'], 'source': filename} for a in activities]
        ids = [f"{filename}_{i}" for i in range(len(chunks))]
        vs.add_data(documents=chunks, metadatas=metadatas, ids=ids)
        print(f"Ingested {len(activities)} activities from {filename}")

    elif ext == ".pdf":
        text = parse_pdf(file_path)
        chunks = chunk_text(text)
        metadatas = [{'source': filename} for _ in chunks]
        ids = [f"{filename}_{i}" for i in range(len(chunks))]
        vs.add_data(documents=chunks, metadatas=metadatas, ids=ids)
        print(f"Ingested {len(chunks)} segments from {filename}")

    elif ext in [".md", ".txt"]:
        with open(file_path, 'r', encoding='utf-8') as f:
            text = f.read()
        chunks = chunk_text(text)
        metadatas = [{'source': filename} for _ in chunks]
        ids = [f"{filename}_{i}" for i in range(len(chunks))]
        vs.add_data(documents=chunks, metadatas=metadatas, ids=ids)
        print(f"Ingested {len(chunks)} segments from {filename}")

    elif ext in [".jpg", ".jpeg", ".png"]:
        print(f"Analyzing image {filename} (this may take a moment)...")
        description = image_parser.describe_image(file_path)
        vs.add_data(
            documents=[f"Image Description: {description}"],
            metadatas=[{'source': filename, 'type': 'image'}],
            ids=[f"{filename}_desc"]
        )
        print(f"Ingested visual description for {filename}")

    else:
        print(f"Skipping unsupported file: {filename}")

def main():
    parser = argparse.ArgumentParser(description="OmniRecall - Your Local Digital Memory via RAG")
    subparsers = parser.add_subparsers(dest="command", help="Commands")

    # Ingest command
    ingest_parser = subparsers.add_parser("ingest", help="Ingest a file or directory")
    ingest_parser.add_argument("path", help="Path to a file or directory to ingest")
    ingest_parser.add_argument("--recursive", action="store_true", help="Recurse into directories")

    # Search command
    search_parser = subparsers.add_parser("search", help="Search and reason over ingested activity")
    search_parser.add_argument("query", help="What do you want to find/ask about?")
    search_parser.add_argument("--top_k", type=int, default=5, help="Number of results to retrieve")

    args = parser.parse_args()

    # Initialize components
    vs = VectorStore()
    llm = MistralClient()
    rag = Retriever(vs, llm)
    img_p = ImageParser(llm)

    if args.command == "ingest":
        path = args.path
        if os.path.isdir(path):
            pattern = "**/*" if args.recursive else "*"
            files = glob.glob(os.path.join(path, pattern), recursive=args.recursive)
            for f in files:
                if os.path.isfile(f):
                    ingest_file(f, vs, img_p)
        else:
            ingest_file(path, vs, img_p)

    elif args.command == "search":
        print(f"Searching for: '{args.query}'...")
        answer = rag.search_and_reason(args.query, top_k=args.top_k)
        print("\n--- AI Response ---")
        print(answer)
        print("-------------------\n")

    else:
        parser.print_help()

if __name__ == "__main__":
    main()
