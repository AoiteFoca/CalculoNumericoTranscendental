# Desafio Numérico Transcendental - Método da Bisseção

# Passo a passo do método da bisseção

# Dado um intervalo [a,b], se f(a)⋅f(b)<0, então existe uma raiz entre a e b

# Calcule o ponto médio z=(a+b)/2

# Verifique o sinal de f(z). Dependendo de onde está a troca de sinal, atualiza-se a ou b:

# Se f(a)⋅f(z)<0: raiz está entre a e z → define b=z

# Se f(b)⋅f(z)<0: raiz está entre z e b → define a=z

# Repete-se até o erro relativo entre as iterações ser menor que uma tolerância desejada (por exemplo, 0.001% ou 1%)

# A função em questão é: f(x)=e^x−3x=0

import math # Import necessário para trabalhar com funções exponenciais em exp

def f(x):
    return math.exp(x) - 3 * x # Função desse desafio

def bissecao(a, b, tolerancia=1e-5, max_iter=100): # Aqui existem dois parâmetros, fora "a" e "b", que são a tolerância e o número máximo de iterações. Esses carinhas são opcionais, mas é bom ter eles para evitar loops infinitos ou erros de precisão
    iteracoes = []
    erro_percentual = None

    for i in range(max_iter): # Loop de iterações, com um número máximo definido por max_iter
        z = (a + b) / 2
        fa = f(a)
        fb = f(b)
        fz = f(z)

        if i > 0:
            erro_percentual = abs((z - z_anterior) / z) * 100
        else:
            erro_percentual = None

        iteracoes.append({
            "iteracao": i,
            "a": a,
            "b": b,
            "z": z,
            "f(a)": fa,
            "f(b)": fb,
            "f(z)": fz,
            "erro_%": erro_percentual
        })

        if abs(fz) < tolerancia: # Aqui usamos aquele valor de tolerancia que definimos no começo da função. Se o valor absoluto de f(z) for menor que a tolerância, que é 1e-5, consideramos que encontramos a raiz
            break

        if fa * fz < 0: # Aqui aplicamos a lógica de condicional que fizemos na planilha em aula. Se o produto de f(a) e f(z) for menor que 0, significa que a raiz está entre a e z
            b = z
        else:
            a = z

        z_anterior = z # Essa variável é usada para calcular o erro percentual entre as iterações

    return iteracoes

# Exemplo para o 1º intervalo [0, 1]
# Para realizar o procedimento com outros intervalos vistos em aula, basta alterar os valores da bissecao abaixo
resultado = bissecao(0, 2)

# Impressão dos resultados com saída formatada
print("Resultados do Metodo da Bissecao:")
print("Intervalo: [0, 2]")
print(f"{'Iter':<5} {'a':<10} {'b':<10} {'z=(a+b)/2':<12} {'f(a)':<12} {'f(b)':<12} {'f(z)':<12} {'Erro %':<10}")
for r in resultado:
    print(f"{r['iteracao']:<5} {r['a']:<10.6f} {r['b']:<10.6f} {r['z']:<12.6f} {r['f(a)']:<12.6f} {r['f(b)']:<12.6f} {r['f(z)']:<12.6f} {r['erro_%'] if r['erro_%'] else '-----':<10}")
