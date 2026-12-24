import json
import os

class Tokenizer:

    def __init__(self, tokenizer_path="models/tokenizer/tokenizer.json"):

        if not os.path.exists(tokenizer_path):
            raise FileNotFoundError(
                "Arquivo do tokenizer não encontrado!"
            )

        with open(tokenizer_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        self.vocab = data["vocab"]

        self.inverse_vocab = {
            token_id: token
            for token, token_id in self.vocab.items()
        }

        self.merges = [
            tuple(pair)
            for pair in data["merges"]
        ]

        self.merge_ranks = {
            pair: rank
            for rank, pair in enumerate(self.merges)
        }

        self.unk_token = data["special_tokens"]["unk"]
        self.unk_id = self.vocab[self.unk_token]

    def encode(self, text):

        if not isinstance(text, str):
            raise TypeError("O texto precisa ser uma string!")

        if not text:
            return []

        tokens = list(text)

        while len(tokens) > 1:

            best_pair = None
            best_rank = float("inf")

            for i in range(len(tokens) - 1):

                pair = (tokens[i], tokens[i + 1])
                rank = self.merge_ranks.get(pair)

                if rank is not None and rank < best_rank:
                    best_pair = pair
                    best_rank = rank

            if best_pair is None:
                break

            merged_tokens = []
            i = 0

            while i < len(tokens):

                if (i < len(tokens) - 1 and (tokens[i], tokens[i + 1]) == best_pair):
                    merged_tokens.append(tokens[i] + tokens[i + 1])
                    i += 2

                else:
                    merged_tokens.append(tokens[i])
                    i += 1

            tokens = merged_tokens

        return [
            self.vocab.get(token, self.unk_id)
            for token in tokens
        ]

    def decode(self, token_ids):
        tokens = []
        
        for token_id in token_ids:
            token = self.inverse_vocab.get(token_id,self.unk_token)
            if token == self.unk_token:
                token = "�"
            tokens.append(token)

        return "".join(tokens)