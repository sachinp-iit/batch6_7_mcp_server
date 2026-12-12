from rag.ingestion.pipeline import ingest_transcripts

chunk_count = ingest_transcripts()
print(f"Successfully indexed {chunk_count} chunks.")
