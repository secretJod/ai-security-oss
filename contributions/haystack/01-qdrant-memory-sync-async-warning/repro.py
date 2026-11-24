import asyncio, logging, warnings
logging.basicConfig(level=logging.WARNING)
from haystack import Document
from haystack_integrations.document_stores.qdrant import QdrantDocumentStore
async def main():
    s = QdrantDocumentStore(location=":memory:", index="iso", embedding_dim=2, progress_bar=False)
    await s.write_documents_async([Document(id="a", content="hi", embedding=[1.0, 0.0])])
    print("async:", await s.count_documents_async(), "sync:", s.count_documents())
asyncio.run(main())
