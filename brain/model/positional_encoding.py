import torch
import torch.nn as nn
import math

class PositionalEncoding(nn.Module):

    def __init__(self,embedding_dim=256,max_seq_length=512,dropout=0.1):
        super().__init__()
        self.dropout = nn.Dropout(p=dropout)
        positional_encoding = torch.zeros(max_seq_length,embedding_dim)
        positions = torch.arange(max_seq_length).unsqueeze(1)
        dimensions = torch.arange(0,embedding_dim,2)
        angles = positions * torch.exp(-math.log(10000.0) * dimensions / embedding_dim)
        positional_encoding[:, 0::2] = torch.sin(angles)
        positional_encoding[:, 1::2] = torch.cos(angles)
        positional_encoding = positional_encoding.unsqueeze(0)
        self.register_buffer("positional_encoding",positional_encoding)

    def forward(self, embeddings):

        sequence_length = embeddings.size(1)
        positional = self.positional_encoding[:, :sequence_length, :]
        embeddings = embeddings + positional
        return self.dropout(embeddings)