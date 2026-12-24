import math
import torch
import torch.nn as nn

class MultiHeadAttention(nn.Module):

    def __init__(self,embedding_dim=256,num_heads=4,dropout=0.1):
        super().__init__()
        if embedding_dim % num_heads != 0:
            raise ValueError(
                "embedding_dim precisa ser divisível por num_heads!"
            )
        self.embedding_dim = embedding_dim
        self.num_heads = num_heads
        self.head_dim = embedding_dim // num_heads
        self.query = nn.Linear(embedding_dim, embedding_dim)
        self.key = nn.Linear(embedding_dim, embedding_dim)
        self.value = nn.Linear(embedding_dim, embedding_dim)
        self.output = nn.Linear(embedding_dim, embedding_dim)
        self.dropout = nn.Dropout(dropout)

    def forward(self, x):

        batch_size, sequence_length, _ = x.shape
        query = self.query(x)
        key = self.key(x)
        value = self.value(x)
        query = query.view(batch_size,sequence_length,self.num_heads,self.head_dim).transpose(1, 2)
        key = key.view(batch_size,sequence_length,self.num_heads,self.head_dim).transpose(1, 2)
        value = value.view(batch_size,sequence_length,self.num_heads,self.head_dim).transpose(1, 2)
        scores = torch.matmul(query,key.transpose(-2, -1)) / math.sqrt(self.head_dim)
        causal_mask = torch.triu(torch.ones(sequence_length,sequence_length,device=x.device,dtype=torch.bool),diagonal=1)
        scores = scores.masked_fill(causal_mask,float("-inf"))
        attention_weights = torch.softmax(scores,dim=-1)
        attention_weights = self.dropout(attention_weights)
        context = torch.matmul(attention_weights,value)
        context = context.transpose(1, 2).contiguous()
        context = context.view(batch_size,sequence_length,self.embedding_dim)
        output = self.output(context)
        return output