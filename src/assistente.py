"""Assistente didático offline. Não usa modelo de linguagem nem executa código."""
import argparse

EXEMPLOS = {
    "vetores": (
        "Um vetor armazena elementos do mesmo tipo em posições consecutivas. "
        "Em C, os índices começam em zero.",
        '#include <stdio.h>\nint main(void) {\n    int numeros[] = {2, 4, 6};\n    for (int i = 0; i < 3; i++) printf("%d\\n", numeros[i]);\n    return 0;\n}'
    ),
    "funcoes": (
        "Funções separam responsabilidades e permitem reutilizar operações.",
        '#include <stdio.h>\nint soma(int a, int b) { return a + b; }\nint main(void) {\n    printf("%d\\n", soma(2, 3));\n    return 0;\n}'
    ),
    "ponteiros": (
        "Um ponteiro guarda o endereço de um objeto. & obtém o endereço; * acessa o objeto.",
        '#include <stdio.h>\nint main(void) {\n    int valor = 10;\n    int *p = &valor;\n    *p = 20;\n    printf("%d\\n", valor);\n    return 0;\n}'
    ),
    "memoria": (
        "malloc reserva memória dinâmica; verifique o retorno e libere a memória com free.",
        '#include <stdio.h>\n#include <stdlib.h>\nint main(void) {\n    int *v = malloc(3 * sizeof *v);\n    if (v == NULL) return EXIT_FAILURE;\n    for (int i = 0; i < 3; i++) v[i] = i;\n    printf("%d\\n", v[2]);\n    free(v);\n    return EXIT_SUCCESS;\n}'
    ),
    "estruturas": (
        "Uma struct agrupa campos que podem ter tipos diferentes.",
        '#include <stdio.h>\nstruct Ponto { int x; int y; };\nint main(void) {\n    struct Ponto p = {3, 4};\n    printf("%d %d\\n", p.x, p.y);\n    return 0;\n}'
    ),
    "recursao": (
        "Recursão resolve um problema por chamadas menores e precisa de um caso base.",
        '#include <stdio.h>\nunsigned fatorial(unsigned n) {\n    return n <= 1 ? 1 : n * fatorial(n - 1);\n}\nint main(void) {\n    printf("%u\\n", fatorial(5));\n    return 0;\n}'
    ),
}

def consultar(tema):
    chave = tema.strip().casefold()
    if chave not in EXEMPLOS:
        raise ValueError("Tema desconhecido. Consulte a lista de temas.")
    explicacao, codigo = EXEMPLOS[chave]
    return {"tema": chave, "explicacao": explicacao, "codigo": codigo}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tema", nargs="?")
    parser.add_argument("--listar", action="store_true")
    args = parser.parse_args()
    if args.listar:
        print("\n".join(sorted(EXEMPLOS)))
        return
    if args.tema is None:
        parser.error("Informe um tema ou --listar.")
    try:
        resultado = consultar(args.tema)
    except ValueError as erro:
        parser.error(str(erro))
    print(resultado["explicacao"])
    print()
    print(resultado["codigo"])

if __name__ == "__main__":
    main()
