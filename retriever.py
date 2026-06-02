import numpy as np
from sentence_transformers import SentenceTransformer
import faiss
from handbook_data import get_handbook_chunks

class HandbookRetriever:
    """Retrieves relevant handbook sections using semantic similarity."""
    
    def __init__(self, model_name='all-MiniLM-L6-v2'):
        """Initialize the retriever with a pre-trained embedding model."""
        self.model = SentenceTransformer(model_name)
        self.chunks = get_handbook_chunks()
        self.embeddings = None
        self.index = None
        self._build_index()
    
    def _build_index(self):
        """Build FAISS index from handbook chunks."""
        print("Building embeddings index...")
        self.embeddings = self.model.encode(self.chunks, show_progress_bar=True)
        
        # Convert to float32 for FAISS
        self.embeddings = np.array(self.embeddings, dtype=np.float32)
        
        # Create FAISS index
        dimension = self.embeddings.shape[1]
        self.index = faiss.IndexFlatL2(dimension)
        self.index.add(self.embeddings)
        print(f"Index built with {len(self.chunks)} chunks")
    
    def retrieve(self, query, top_k=3):
        """
        Retrieve top-k most relevant handbook sections.
        
        Args:
            query: User's question
            top_k: Number of results to return
            
        Returns:
            List of (chunk_text, score) tuples
        """
        # Encode query
        query_embedding = self.model.encode([query], show_progress_bar=False)[0]
        query_embedding = np.array([query_embedding], dtype=np.float32)
        
        # Search
        distances, indices = self.index.search(query_embedding, min(top_k, len(self.chunks)))
        
        # Return chunks with scores
        results = []
        for idx, distance in zip(indices[0], distances[0]):
            # Convert L2 distance to similarity score (0-1 range)
            similarity = 1 / (1 + distance)
            results.append({
                'text': self.chunks[int(idx)],
                'score': float(similarity)
            })
        
        return results
    
    def get_context(self, query, top_k=3):
        """
        Get context string for LLM prompt.
        
        Args:
            query: User's question
            top_k: Number of chunks to include
            
        Returns:
            Formatted context string
        """
        results = self.retrieve(query, top_k)
        
        context = "Based on the MTBC Employee Handbook:\n\n"
        for i, result in enumerate(results, 1):
            context += f"[Section {i}]\n{result['text']}\n\n"
        
        return context
