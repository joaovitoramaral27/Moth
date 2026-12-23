import json
import os
from core.moth_core import MothCore
from core.context import Context
from core.orchestrator import Orchestrator

ADMPASS = "M.O.T.H.270101"

def load_config():
    config_path = "config.json"

    if not os.path.exists(config_path):
        raise FileNotFoundError("Arquivo config.json não encontrado!")
    with open(config_path, "r", encoding="utf-8") as file:
        config = json.load(file)
    return config

def relatorio(moth, context, orchestrator):

        comando_senha = input("Digite a senha de administrador: ").strip()
        if comando_senha != ADMPASS:
            print("Senha incorreta. Iniciando Protocolo de Segurança.")
            return
        else:
            print("=" * 21)
            print(f"RELATÓRIO {moth.name} v{moth.version}")
            print("=" * 21)
            print("\nPersonalidade da Moth:")
            print(moth.get_personality_prompt())
            print("\nTestando comunicação:")
            response = orchestrator.process_message("Olá, Moth!")
            print(f"Moth: {response}")
            print("\nHistórico da conversa:")
            print(context.get_messages())

def main():

    print("Iniciando Moth...")
    config = load_config()
    moth = MothCore(config)
    moth.initialize()
    context = Context(max_messages=config["memory"]["short_term_limit"])
    orchestrator = Orchestrator(moth, context)

    while True:
        comando = input().strip().lower()
        if comando == "relatório":
            relatorio(moth, context, orchestrator)
        elif comando == "crisalida":
            print("Encerrando Moth...")
            break

if __name__ == "__main__":
    main()