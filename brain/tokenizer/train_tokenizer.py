import json
import os

class TokenizerTrainer:

    def __init__(
        self,
        corpus_path="data/corpus",
        output_path="models/tokenizer/tokenizer.json",
        vocab_size=8000,
        min_frequency=2
    ):
        self.corpus_path = corpus_path
        self.output_path = output_path
        self.vocab_size = vocab_size
        self.min_frequency = min_frequency
        self.special_tokens = {
            "unk": "<unk>"
        }

    def load_corpus(self):

        texts = []
    
        if not os.path.isdir(self.corpus_path):
            raise FileNotFoundError(
                "Diretório do corpus não encontrado!"
            )

        print("Diretório atual:", os.getcwd())
        print("Caminho do corpus:", os.path.abspath(self.corpus_path))
        print("Arquivos encontrados:", os.listdir(self.corpus_path))

        for filename in os.listdir(self.corpus_path):
            file_path = os.path.join(self.corpus_path, filename)

            if not filename.endswith(".txt"):
                continue

            with open(
                file_path,
                "r",
                encoding="utf-8"
            ) as file:
                text = file.read()

                if text.strip():
                    texts.append(text)

        if not texts:
            raise ValueError(
                "Nenhum texto encontrado no corpus!"
            )

        return texts

    def count_pairs(self, sequences):

        pair_counts = {}

        for sequence in sequences:
            for i in range(len(sequence) - 1):
                pair = (sequence[i],sequence[i + 1])
                pair_counts[pair] = (pair_counts.get(pair, 0) + 1)
        return pair_counts

    def merge_pair(self, sequences, target_pair):

        merged_sequences = []

        for sequence in sequences:
            new_sequence = []
            i = 0
            while i < len(sequence):
                if (i < len(sequence) - 1 and (sequence[i], sequence[i + 1]) == target_pair):
                    new_sequence.append(sequence[i] + sequence[i + 1])
                    i += 2
                else:
                    new_sequence.append(sequence[i])
                    i += 1
            merged_sequences.append(new_sequence)
        return merged_sequences

    def train(self):

        texts = self.load_corpus()
        sequences = [list(text)for text in texts]
        vocabulary = set()

        for sequence in sequences:
            vocabulary.update(sequence)
        vocabulary.add(self.special_tokens["unk"])
        merges = []
        print("Iniciando treinamento do tokenizer...")

        while len(vocabulary) < self.vocab_size:
            pair_counts = self.count_pairs(sequences)

            if not pair_counts:
                break
            best_pair = max(pair_counts,key=pair_counts.get)
            frequency = pair_counts[best_pair]

            if frequency < self.min_frequency:
                break

            merged_token = best_pair[0] + best_pair[1]
            sequences = self.merge_pair(sequences,best_pair)
            merges.append(best_pair)
            vocabulary.add(merged_token)
            print(
                f"Novo token: {merged_token!r} "
                f"| Frequência: {frequency} "
                f"| Vocabulário: {len(vocabulary)}"
            )
        vocab = {
            token: token_id
            for token_id, token in enumerate(sorted(vocabulary))
        }
        os.makedirs(os.path.dirname(self.output_path),exist_ok=True)
        tokenizer_data = {"vocab": vocab,
            "merges": [list(pair) for pair in merges],
            "special_tokens": self.special_tokens
        }
        with open(self.output_path,"w",encoding="utf-8") as file:
            json.dump(tokenizer_data,file,ensure_ascii=False,indent=4)
        print("Treinamento concluído!")
        print(f"Total de tokens: {len(vocab)}")
        print(f"Arquivo salvo em: {self.output_path}")

if __name__ == "__main__":

    trainer = TokenizerTrainer()
    trainer.train()