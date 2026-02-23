#================= CALCULADORA DE IMC (Exercicio 1) ====================

altura = float(input("Digite sua altura em metros: "))
peso = int(input("Digite seu peso em quilogramas: " ))
imc = peso / (altura * altura)

print(f"\nSeu IMC e: {imc: .2f}")

if imc < 18.5:
    print(f"Abaixo do peso")
    
elif 18.5 <= imc <= 24.9:
    print(f"Peso normal")
    
elif 25.0 <= imc <= 29.9:
    print(f"Sobrepeso")
    
elif 30.0 <= imc <= 34.9:
    print(f"Obesidade grau 1")
    
elif 35.5 <= imc <= 39.9:
    print(f"Obesidade grau 2")
    
else: 
    print(f"Obesidade grau 3 ou superior")
    
#================= VALIDADOR DE CPF (Exercicio 2) ===================

cpf_usuario = (input("\nQual o seu CPF? .Exemplo: XXX.XXX.XXX-XX ou apenas 11 digitos: "))
cpf_limpo = cpf_usuario.replace(".", "").replace("-", "")

if len(cpf_limpo) == 11:
    print(f"\nCPF valido")
    print(f"\nO seu CPF limpo e: {cpf_limpo}")
    
else:
    print(f"\nCPF invalido! o CPF deve conter 11 digitos mas voce digitos {len(cpf_limpo)}")
    
#================== CONVERSOR DE TEMPERATURA (Exercicio 3) ==================

print("\nEscolha uma conversao (Sendo C para Celsius  e F para Fahrenheit)")
print("1 - Celsius para Fahrenheit ")
print("2 - Fahrenheit para Celsius ")

escolha = input("Digite a opçao (1 ou 2): ")

if escolha == "1":
    C = float(input("\nDigite a temperatura em Celsius: "))
    F = (C * 9/5) + 32
    print(f"{C}°C equivale a {F:.1f}°F")
    
elif escolha == "2":
    F = float(input("\nDigite a temperatura em Fahrenheit: "))
    C = (F - 32) * 5/9
    print(f"{C}°F equivale a {C:.1f}°C")
        
else:
    print(f"\nOpçao invalida! Digite apenas 1 ou 2")
    
#================= CALCULADORA DE JUROS SOMPLES (exercico 4) ====================

capital = float(input("\nQual foi o Valor Inicial do Investimento (capital)?: "))
tax_juros_anual = float(input("Qual foi o valor a taxa de juros anual (em porcentagem)?: "))
tempo_aplic = int(input("Qual foi o tempo de aplicaçao (em anos)?: "))

taxa_porcentagem = tax_juros_anual / 100

juros = capital * tax_juros_anual * tempo_aplic

# Pequeno ajuste aqui: somando juros ao capital para o montante
montante_final = capital + juros

print(f"\nO valor do seu Juros e de R$ {juros: .2f} ")
print(f"O valor do seu Montante e de R$ {montante_final: .2f} ")
    
#================ ANALISADOR DE TEXTO SIMPLES (exercico 5) ===========================

texto = str(input("\nDigite um texto, qualquer texto: "))
palavra = texto.split()
print(palavra)
texto_contado = (len(palavra))
print(f"Seu texto tem {texto_contado} palavras")

palavra_contada = str(input("\nDigite uma palavra especifica que deseja contar: ")).lower()
contador = 0
for a in palavra:
    if a.lower() == palavra_contada: # Adicionado .lower() para bater com a busca
        contador = contador + 1
        
print(f"A palavra {palavra_contada} apareceu {contador} vezes.")

#================= SIMULADOR DE EMPRESTIMO BANCARIO COM ANALISE COMPLETA (exercicio 6) =========================
       
nome_cliente = str(input("\nDigite seu nome de cliente: "))

valor_emprestimo = int(input("\nDigite o valor do emprestimo desejado (em reais): "))
while valor_emprestimo <= 1000:
    valor_emprestimo = int(input(f"Erro! Digite um valor maior que 1000 para ser valido: "))
    
tax_juros_men = float(input("\nDigite o valor da taxa de juros mensal (em %): "))
while tax_juros_men <= 0:
    tax_juros_men = float(input("\nErro! Digite um valor maior do que 0 para que seja valido: "))

num_parcelas = int(input("\nDigite o numero de parcelas (de 6 a 60): "))
while num_parcelas < 6 or num_parcelas > 60:
    num_parcelas = int(input("\nErro! Digite o numero de parcelas entre 6 a 60 para que seja valido: "))

taxa = tax_juros_men / 100
parcela = (valor_emprestimo * taxa) / (1 - (1 + taxa) **-num_parcelas)
valor_total = parcela * num_parcelas
juros_totais = valor_total - valor_emprestimo

print(f"\nValor da Parcela: R$ {parcela:.2f}")
print(f"Total a pagar: R$ {valor_total:.2f}")

print("\n" + "="*40)
print("          CENARIOS ALTERNATIVOS")
print("="*40)

cenarios = [0.8, 0.6, 0.4]
contador_cenario = 1

for porc in cenarios:
    # Correção: O cenário reduz o numero de parcelas, não o valor da parcela
    novas_parcelas_cen = int(num_parcelas * porc)
    nova_parcela_valor = (valor_emprestimo * taxa) / (1 - (1 + taxa) ** -novas_parcelas_cen)
    novo_valor_total = nova_parcela_valor * novas_parcelas_cen
    economia = valor_total - novo_valor_total
    
    # Os prints devem ficar dentro do FOR para aparecerem os 3 cenários
    print(f"CENÁRIO {contador_cenario} ({int(porc*100)}% das parcelas):")
    print(f" - Número de parcelas: {novas_parcelas_cen}")
    print(f" - Valor da parcela: R$ {nova_parcela_valor:.2f}")
    print(f" - Valor total a pagar: R$ {novo_valor_total:.2f}")
    print(f" - ECONOMIA GERADA: R$ {economia:.2f}")
    print("-" * 30)
    contador_cenario += 1

escolha_tabela = input("\nDeseja ver o detalhamento das 6 primeiras parcelas? (S/N): ").upper()

if escolha_tabela == "S":
    saldo_devedor = valor_emprestimo
    print("\n=== DETALHAMENTO DAS PARCELAS ===")
    for numero in range(1, 7):
        juros_mes = saldo_devedor * taxa
        amortizacao = parcela - juros_mes
        saldo_devedor = saldo_devedor - amortizacao
        # Os prints precisam estar dentro do FOR para listar as 6
        print(f"Parcela {numero}:")
        print(f"  - Juros: R$ {juros_mes:.2f}")
        print(f"  - Amortização: R$ {amortizacao:.2f}")
        print(f"  - Saldo Restante: R$ {saldo_devedor:.2f}")
        print("-" * 20)

relacao = parcela / valor_emprestimo
if relacao >= 0.05:
    print(f"\nRelação: {relacao:.2%}")
    print("Classificação: Risco ALTO - Parcelas muito pesadas")
elif relacao >= 0.03:
    print(f"\nRelação: {relacao:.2%}")
    print("Classificação: Risco MÉDIO - Parcelas moderadas")
else:
    print(f"\nRelação: {relacao:.2%}")
    print("Classificação: Risco BAIXO - Parcelas confortáveis")

print("\n" + "-"*30)
print("    RECOMENDACOES")
print("-"*30)

if num_parcelas > 48:
    print("• Prazo: Empréstimo de longo prazo. Você pagará mais juros, mas as parcelas são menores.")
elif 24 <= num_parcelas <= 48:
    print("• Prazo: Prazo equilibrado entre valor da parcela e juros totais.")
else:
    print("• Prazo: Empréstimo de curto prazo. Menos juros, mas parcelas maiores.")

if tax_juros_men >= 3.0:
    print("• Taxa: ATENÇÃO: Taxa de juros elevada! Considere negociar.")
elif tax_juros_men < 2.0:
    print("• Taxa: Taxa de juros atrativa para o mercado atual.")

print("-" * 30)
