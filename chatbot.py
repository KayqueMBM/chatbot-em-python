import json
import re
import unicodedata
from pathlib import Path

DATA_FILE = Path(__file__).with_name("empresa_info.json")


def normalize_text(text: str) -> str:
    text = text.lower().strip()
    text = "".join(
        c for c in unicodedata.normalize("NFD", text)
        if unicodedata.category(c) != "Mn"
    )
    return re.sub(r"\s+", " ", text)


def load_data(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def answer_question(user_input: str, data: dict) -> str:
    normalized_input = normalize_text(user_input)

    if normalized_input in {"sair", "exit", "quit"}:
        return "Encerrando atendimento. Até logo!"

    if "nome" in normalized_input or "empresa" in normalized_input:
        return f"Nossa empresa se chama {data['empresa']['nome']}."

    if "descricao" in normalized_input or "sobre" in normalized_input:
        return data["empresa"]["descricao"]

    if "missao" in normalized_input:
        return f"Missão: {data['empresa']['missao']}"

    if "valores" in normalized_input:
        return "Valores: " + ", ".join(data["empresa"]["valores"])

    for item in data.get("faq", []):
        faq_question = normalize_text(item["pergunta"])
        if faq_question in normalized_input or normalized_input in faq_question:
            return item["resposta"]

    return (
        "Desculpe, não encontrei essa informação. "
        "Você pode perguntar sobre serviços, contato, horário de atendimento, missão ou valores."
    )


def main() -> None:
    data = load_data(DATA_FILE)
    print("🤖 Chatbot da empresa iniciado!")
    print("Digite sua pergunta (ou 'sair' para encerrar).\n")

    while True:
        question = input("Você: ")
        answer = answer_question(question, data)
        print(f"Bot: {answer}\n")

        if normalize_text(question) in {"sair", "exit", "quit"}:
            break


if __name__ == "__main__":
    main()
