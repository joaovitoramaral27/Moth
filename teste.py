
import torch

from brain.model.attention import MultiHeadAttention


attention = MultiHeadAttention(
    embedding_dim=256,
    num_heads=4,
    dropout=0.1
)

x = torch.randn(1, 3, 256)

output = attention(x)

print("Formato da entrada:", x.shape)
print("Formato da saída:", output.shape)

print("Primeiro token antes:")
print(x[0, 0, :5])

print("Primeiro token depois:")
print(output[0, 0, :5])
