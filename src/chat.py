from search import search_prompt

def main():
    chain = search_prompt()

    if not chain:
        print("Não foi possível iniciar o chat. Verifique os erros de inicialização.")
        return

    print("Chat iniciado! Digite 'sair' para encerrar.\n")

    try:
        while True:
            question = input("Faça sua pergunta: ").strip()

            if not question:
                continue

            if question.lower() == "sair":
                print("Encerrando chat. Até logo!")
                break

            try:
                answer = chain(question)
                print(f"\nPERGUNTA: {question}")
                print(f"RESPOSTA: {answer}\n")
            except Exception as e:
                print(f"\nErro ao processar pergunta: {e}\n")
    except KeyboardInterrupt:
        print("\nEncerrando chat. Até logo!")


if __name__ == "__main__":
    main()
