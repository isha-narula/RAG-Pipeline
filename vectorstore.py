# vectorstore.py
import faiss
import numpy as np
import pickle


class VectorStore:

    def __init__(self, dimension):

        self.index = faiss.IndexFlatL2(
            dimension
        )

        self.documents = []

    def add(self, embeddings, chunks):

        self.index.add(
            embeddings.astype(np.float32)
        )

        self.documents.extend(chunks)

    def save(self):

        faiss.write_index(
            self.index,
            "vector.index"
        )

        with open(
            "documents.pkl",
            "wb"
        ) as f:
            pickle.dump(
                self.documents,
                f
            )