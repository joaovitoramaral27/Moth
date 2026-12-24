import torch
import torch.nn as nn

class TokenEmbeddings(nn.Module):

    def __init__(self,vocab_size=8000,embedding_dim=256):
        super().__init__()
        self.embedding = nn.Embedding(num_embeddings=vocab_size,embedding_dim=embedding_dim)

    def forward(self, token_ids):

        embeddings = self.embedding(token_ids)
        return embeddings