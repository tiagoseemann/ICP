# Importa as bibliotecas necessárias
import numpy as np
import matplotlib.pyplot as plt

def plotar_sinal(t, y, titulo, xlabel="Tempo (t)", ylabel="Amplitude", cor='blue'):
    """
    Função auxiliar para plotar os gráficos de forma padronizada.
    """
    plt.figure(figsize=(10, 6))  # Define o tamanho da figura
    plt.plot(t, y, lw=2, color=cor)         # Plota o sinal com uma linha mais grossa
    plt.title(titulo, fontsize=14)            # Adiciona um título ao gráfico
    plt.xlabel(xlabel, fontsize=12)           # Adiciona rótulo ao eixo X
    plt.ylabel(ylabel, fontsize=12)           # Adiciona rótulo ao eixo Y
    plt.grid(True, alpha=0.3)               # Adiciona uma grade ao fundo
    plt.ylim(-0.2, 1.2)          # Define limites para o eixo Y para melhor visualização
    plt.axhline(0, color='black', lw=0.5) # Linha do eixo X mais escura
    plt.axvline(0, color='black', lw=0.5) # Linha do eixo Y mais escura
    plt.show()

def plotar_multiplos_sinais(t, sinais_dict, titulo="Comparação de Sinais"):
    """
    Plota múltiplos sinais no mesmo gráfico para comparação.
    sinais_dict: dicionário com formato {'nome_sinal': array_valores}
    """
    plt.figure(figsize=(12, 8))
    cores = ['blue', 'red', 'green', 'orange', 'purple', 'brown']
    
    for i, (nome, y) in enumerate(sinais_dict.items()):
        cor = cores[i % len(cores)]
        plt.plot(t, y, lw=2, label=nome, color=cor)
    
    plt.title(titulo, fontsize=14)
    plt.xlabel("Tempo (t)", fontsize=12)
    plt.ylabel("Amplitude", fontsize=12)
    plt.grid(True, alpha=0.3)
    plt.ylim(-0.2, 1.2)
    plt.axhline(0, color='black', lw=0.5)
    plt.axvline(0, color='black', lw=0.5)
    plt.legend(fontsize=10)
    plt.show()

def degrau_unitario(t):
    """
    Define a função degrau unitário 1(t).
    Retorna 1 para t >= 0 e 0 para t < 0.
    """
    # np.where é uma forma eficiente de criar a função:
    # Onde (condição, valor se verdadeiro, valor se falso)
    return np.where(t >= 0, 1.0, 0.0)

def sinal_rampa(t, a=1, t0=0):
    """
    Gera sinal rampa: r(t) = a*(t-t0)*u(t-t0)
    """
    return a * (t - t0) * degrau_unitario(t - t0)

def sinal_exponencial(t, a=1, alpha=1, t0=0):
    """
    Gera sinal exponencial: x(t) = a*e^(-alpha*(t-t0))*u(t-t0)
    """
    return a * np.exp(-alpha * (t - t0)) * degrau_unitario(t - t0)

def sinal_pulso_retangular(t, amplitude=1, largura=1, t0=0):
    """
    Gera pulso retangular: p(t) = amplitude * [u(t-t0) - u(t-t0-largura)]
    """
    return amplitude * (degrau_unitario(t - t0) - degrau_unitario(t - t0 - largura))

def sinal_pulso_triangular(t, amplitude=1, largura=2, t0=0):
    """
    Gera pulso triangular
    """
    meio = largura / 2
    # Primeira metade: rampa crescente
    parte1 = (amplitude / meio) * (t - t0) * degrau_unitario(t - t0) * degrau_unitario(t0 + meio - t)
    # Segunda metade: rampa decrescente  
    parte2 = amplitude * degrau_unitario(t - t0 - meio) * degrau_unitario(t0 + largura - t) - \
             (amplitude / meio) * (t - t0 - meio) * degrau_unitario(t - t0 - meio) * degrau_unitario(t0 + largura - t)
    return parte1 + parte2

def sinal_senoidal(t, amplitude=1, frequencia=1, fase=0, t0=0):
    """
    Gera sinal senoidal: x(t) = amplitude * sin(2*pi*frequencia*(t-t0) + fase) * u(t-t0)
    """
    return amplitude * np.sin(2 * np.pi * frequencia * (t - t0) + fase) * degrau_unitario(t - t0)

def gerar_sinal_universal(t, categoria, tipo_sinal, parametros):
    """
    Gera diferentes tipos de sinais baseado na categoria e tipo especificado.
    
    Parâmetros:
    - t: vetor de tempo
    - categoria: 'degrau', 'rampa', 'exponencial', 'pulso', 'senoidal'
    - tipo_sinal: subtipo específico dentro da categoria
    - parametros: dicionário com parâmetros específicos
    
    Retorna: tuple (sinal, nome_descritivo, cor_sugerida)
    """
    if categoria == "degrau":
        if tipo_sinal == "u(t)":
            sinal = degrau_unitario(t)
            nome = "u(t)"
            cor = 'blue'
        elif tipo_sinal == "u(t-a)":
            a = parametros.get('a', 0)
            sinal = degrau_unitario(t - a)
            nome = f"u(t-{a})" if a >= 0 else f"u(t+{abs(a)})"
            cor = 'red'
        elif tipo_sinal == "u(a-t)":
            a = parametros.get('a', 0)
            sinal = degrau_unitario(a - t)
            nome = f"u({a}-t)"
            cor = 'green'
        else:
            raise ValueError("Tipo de degrau não reconhecido!")
            
    elif categoria == "rampa":
        a = parametros.get('a', 1)
        t0 = parametros.get('t0', 0)
        sinal = sinal_rampa(t, a, t0)
        nome = f"r(t) = {a}(t-{t0})u(t-{t0})" if t0 != 0 else f"r(t) = {a}t⋅u(t)"
        cor = 'orange'
        
    elif categoria == "exponencial":
        a = parametros.get('a', 1)
        alpha = parametros.get('alpha', 1)
        t0 = parametros.get('t0', 0)
        sinal = sinal_exponencial(t, a, alpha, t0)
        nome = f"{a}e^(-{alpha}(t-{t0}))u(t-{t0})" if t0 != 0 else f"{a}e^(-{alpha}t)u(t)"
        cor = 'purple'
        
    elif categoria == "pulso":
        if tipo_sinal == "retangular":
            amplitude = parametros.get('amplitude', 1)
            largura = parametros.get('largura', 1)
            t0 = parametros.get('t0', 0)
            sinal = sinal_pulso_retangular(t, amplitude, largura, t0)
            nome = f"Pulso Ret. A={amplitude}, L={largura}, t0={t0}"
            cor = 'brown'
        elif tipo_sinal == "triangular":
            amplitude = parametros.get('amplitude', 1)
            largura = parametros.get('largura', 2)
            t0 = parametros.get('t0', 0)
            sinal = sinal_pulso_triangular(t, amplitude, largura, t0)
            nome = f"Pulso Tri. A={amplitude}, L={largura}, t0={t0}"
            cor = 'pink'
        else:
            raise ValueError("Tipo de pulso não reconhecido!")
            
    elif categoria == "senoidal":
        amplitude = parametros.get('amplitude', 1)
        frequencia = parametros.get('frequencia', 1)
        fase = parametros.get('fase', 0)
        t0 = parametros.get('t0', 0)
        sinal = sinal_senoidal(t, amplitude, frequencia, fase, t0)
        nome = f"{amplitude}sin(2π{frequencia}(t-{t0})+{fase})u(t-{t0})" if t0 != 0 else f"{amplitude}sin(2π{frequencia}t+{fase})u(t)"
        cor = 'teal'
        
    else:
        raise ValueError("Categoria de sinal não reconhecida!")
    
    return sinal, nome, cor

# Manter compatibilidade com função antiga
def gerar_sinal_degrau(t, tipo_sinal="u(t)", parametro=0):
    """
    Função legada para compatibilidade - usa a nova função universal.
    """
    if tipo_sinal == "u(t)":
        return gerar_sinal_universal(t, "degrau", "u(t)", {})[:2]
    elif tipo_sinal == "u(t-a)":
        return gerar_sinal_universal(t, "degrau", "u(t-a)", {'a': parametro})[:2]
    elif tipo_sinal == "u(a-t)":
        return gerar_sinal_universal(t, "degrau", "u(a-t)", {'a': parametro})[:2]
    elif tipo_sinal == "pulso":
        sinal, nome, _ = gerar_sinal_universal(t, "pulso", "retangular", {'amplitude': 1, 'largura': parametro, 't0': 0})
        return sinal, f"u(t) * u({parametro}-t)"  # Manter nome antigo
    else:
        raise ValueError("Tipo de sinal não reconhecido!")

def confirmar_saida():
    """
    Confirma se o usuário realmente quer sair do programa.
    """
    print("\n⚠️  Tem certeza que deseja sair do programa?")
    resposta = input("Digite 's' para sair ou qualquer tecla para continuar: ").strip().lower()
    return resposta in ['s', 'sim', 'y', 'yes']

def menu_interativo():
    """
    Menu interativo para o usuário escolher que tipo de sinal plotar.
    """
    print("\n" + "="*80)
    print("           GERADOR UNIVERSAL DE SINAIS")
    print("="*80)
    print("🎯 Escolha uma opção:")
    print("1. 📊 Plotar um sinal individual")
    print("2. 📈 Comparar múltiplos sinais")
    print("3. 🔢 Operações entre sinais (soma, subtração, multiplicação)")
    print("4. 🚀 Executar exemplos predefinidos")
    print("5. 🌟 Explorar todos os tipos de sinais")
    print("6. 🚪 Sair do programa")
    print("-"*80)
    
    while True:
        try:
            opcao = input("Digite sua opção (1-6): ").strip()
            
            if opcao == "1":
                plotar_sinal_individual_universal()
            elif opcao == "2":
                comparar_multiplos_sinais_universal()
            elif opcao == "3":
                operacoes_entre_sinais_universal()
            elif opcao == "4":
                executar_exemplos_universal()
            elif opcao == "5":
                explorar_todos_sinais()
            elif opcao == "6":
                if confirmar_saida():
                    print("\n" + "="*50)
                    print("    🎉 Obrigado por usar o programa!")
                    print("    ✅ Programa encerrado com sucesso.")
                    print("="*50)
                    break
                else:
                    continue
            else:
                print("❌ Opção inválida! Digite um número de 1 a 6.")
                
            print("\n" + "-"*60)
            
        except KeyboardInterrupt:
            print("\n\n⚠️  Programa interrompido pelo usuário (Ctrl+C)")
            if confirmar_saida():
                print("🛑 Saindo do programa...")
                break
            else:
                print("▶️  Continuando...")
                continue
        except Exception as e:
            print(f"❌ Erro inesperado: {e}")
            print("🔄 Tente novamente ou escolha outra opção.")

def mostrar_menu_categorias():
    """
    Mostra as categorias de sinais disponíveis.
    """
    print("📊 CATEGORIAS DE SINAIS DISPONÍVEIS:")
    print("1. 🔷 Degrau - u(t), u(t-a), u(a-t)")
    print("2. 📈 Rampa - r(t) = a⋅t⋅u(t)")  
    print("3. � Exponencial - e^(-αt)⋅u(t)")
    print("4. ⬜ Pulso - Retangular e Triangular")
    print("5. 🌊 Senoidal - sin(2πft)⋅u(t)")

def obter_parametros_sinal(categoria, tipo_sinal=None):
    """
    Coleta parâmetros específicos para cada tipo de sinal.
    """
    parametros = {}
    
    if categoria == "degrau":
        if tipo_sinal in ["u(t-a)", "u(a-t)"]:
            parametros['a'] = float(input("Parâmetro 'a' (deslocamento): ") or "0")
            
    elif categoria == "rampa":
        parametros['a'] = float(input("Coeficiente 'a' (inclinação, padrão=1): ") or "1")
        parametros['t0'] = float(input("Deslocamento 't0' (padrão=0): ") or "0")
        
    elif categoria == "exponencial":
        parametros['a'] = float(input("Amplitude 'a' (padrão=1): ") or "1")
        parametros['alpha'] = float(input("Constante de decaimento 'α' (padrão=1): ") or "1")
        parametros['t0'] = float(input("Deslocamento 't0' (padrão=0): ") or "0")
        
    elif categoria == "pulso":
        parametros['amplitude'] = float(input("Amplitude (padrão=1): ") or "1")
        parametros['largura'] = float(input("Largura do pulso (padrão=2): ") or "2")
        parametros['t0'] = float(input("Posição inicial 't0' (padrão=0): ") or "0")
        
    elif categoria == "senoidal":
        parametros['amplitude'] = float(input("Amplitude (padrão=1): ") or "1")
        parametros['frequencia'] = float(input("Frequência em Hz (padrão=1): ") or "1")
        parametros['fase'] = float(input("Fase em radianos (padrão=0): ") or "0")
        parametros['t0'] = float(input("Deslocamento 't0' (padrão=0): ") or "0")
    
    return parametros

def plotar_sinal_individual_universal():
    """
    Permite ao usuário plotar qualquer tipo de sinal individual.
    """
    print("\n" + "="*70)
    print("        PLOTAR SINAL INDIVIDUAL - MODO UNIVERSAL")
    print("="*70)
    
    try:
        mostrar_menu_categorias()
        categoria_num = input("\nEscolha a categoria (1-5): ").strip()
        
        categorias = {
            "1": "degrau",
            "2": "rampa", 
            "3": "exponencial",
            "4": "pulso",
            "5": "senoidal"
        }
        
        if categoria_num not in categorias:
            print("❌ Categoria inválida!")
            return
            
        categoria = categorias[categoria_num]
        
        # Submenu para tipos específicos
        tipo_sinal = None
        if categoria == "degrau":
            print("\n🔷 TIPOS DE DEGRAU:")
            print("1. u(t) - Degrau básico")
            print("2. u(t-a) - Degrau deslocado")
            print("3. u(a-t) - Degrau invertido")
            tipo_num = input("Escolha o tipo (1-3): ").strip()
            tipos_degrau = {"1": "u(t)", "2": "u(t-a)", "3": "u(a-t)"}
            tipo_sinal = tipos_degrau.get(tipo_num)
            
        elif categoria == "pulso":
            print("\n⬜ TIPOS DE PULSO:")
            print("1. Retangular")
            print("2. Triangular")
            tipo_num = input("Escolha o tipo (1-2): ").strip()
            tipos_pulso = {"1": "retangular", "2": "triangular"}
            tipo_sinal = tipos_pulso.get(tipo_num)
        
        # Definir intervalo de tempo
        t_min = float(input("\n⏰ Tempo inicial (ex: -5): ") or "-5")
        t_max = float(input("⏰ Tempo final (ex: 5): ") or "5")
        t = np.linspace(t_min, t_max, 1000)
        
        # Obter parâmetros específicos
        print(f"\n⚙️ PARÂMETROS PARA {categoria.upper()}:")
        parametros = obter_parametros_sinal(categoria, tipo_sinal)
        
        # Gerar sinal
        sinal, nome, cor = gerar_sinal_universal(t, categoria, tipo_sinal, parametros)
        
        # Plotar
        plotar_sinal(t, sinal, f"📈 {categoria.title()}: {nome}", cor=cor)
        
        # Mostrar informações
        print(f"\n✅ SINAL PLOTADO COM SUCESSO!")
        print(f"   📊 Categoria: {categoria.title()}")
        print(f"   🏷️ Nome: {nome}")
        print(f"   ⏱️ Intervalo: [{t_min}, {t_max}]")
        print(f"   🎯 Pontos: {len(t)}")
        print(f"   📈 Máximo: {sinal.max():.3f}")
        print(f"   📉 Mínimo: {sinal.min():.3f}")
        
    except ValueError:
        print("❌ Erro: Digite valores numéricos válidos!")
    except Exception as e:
        print(f"❌ Erro: {e}")

# Manter função original para compatibilidade
def plotar_sinal_individual():
    """
    Função legada - chama a nova função universal.
    """
    plotar_sinal_individual_universal()

def criar_sinal_para_operacao(t, numero_sinal):
    """
    Cria um sinal para operações matemáticas.
    """
    print(f"\n📊 {numero_sinal}º SINAL:")
    print("="*30)
    mostrar_menu_categorias()
    
    categoria_input = input(f"Categoria do {numero_sinal}º sinal (1-5): ").strip()
    
    categorias = {
        "1": "degrau",
        "2": "rampa", 
        "3": "exponencial",
        "4": "pulso",
        "5": "senoidal"
    }
    
    if categoria_input not in categorias:
        raise ValueError("Categoria inválida!")
        
    categoria = categorias[categoria_input]
    
    # Submenu para tipos específicos
    tipo_sinal = None
    if categoria == "degrau":
        print("🔷 Tipos: 1=u(t), 2=u(t-a), 3=u(a-t)")
        tipo_num = input("Tipo (1-3): ").strip()
        tipos_degrau = {"1": "u(t)", "2": "u(t-a)", "3": "u(a-t)"}
        tipo_sinal = tipos_degrau.get(tipo_num)
        
    elif categoria == "pulso":
        print("⬜ Tipos: 1=Retangular, 2=Triangular")
        tipo_num = input("Tipo (1-2): ").strip()
        tipos_pulso = {"1": "retangular", "2": "triangular"}
        tipo_sinal = tipos_pulso.get(tipo_num)
    
    # Obter parâmetros
    print("⚙️ Parâmetros:")
    parametros = obter_parametros_sinal(categoria, tipo_sinal)
    
    # Gerar sinal
    sinal, nome, cor = gerar_sinal_universal(t, categoria, tipo_sinal, parametros)
    
    return sinal, nome, cor

def operacoes_entre_sinais_universal():
    """
    Permite realizar operações matemáticas entre dois sinais de qualquer tipo.
    """
    print("\n" + "="*70)
    print("        OPERAÇÕES UNIVERSAIS ENTRE SINAIS")
    print("="*70)
    print("🎯 Vamos criar dois sinais de qualquer tipo e realizar operações!")
    
    try:
        # Definir intervalo de tempo
        t_min = float(input("⏰ Tempo inicial (ex: -5): ") or "-5")
        t_max = float(input("⏰ Tempo final (ex: 5): ") or "5")
        t = np.linspace(t_min, t_max, 1000)
        
        # Criar primeiro sinal
        sinal1, nome1, cor1 = criar_sinal_para_operacao(t, 1)
        print(f"✅ Primeiro sinal criado: {nome1}")
        
        # Criar segundo sinal
        sinal2, nome2, cor2 = criar_sinal_para_operacao(t, 2)
        print(f"✅ Segundo sinal criado: {nome2}")
        
        # Escolher operação
        print("\n🔢 OPERAÇÕES DISPONÍVEIS:")
        print("1. ➕ Soma: sinal1 + sinal2")
        print("2. ➖ Subtração: sinal1 - sinal2")
        print("3. ✖️ Multiplicação: sinal1 × sinal2")
        print("4. ➗ Divisão: sinal1 ÷ sinal2")
        print("5. 🎯 Todas as operações")
        
        operacao = input("Escolha a operação (1-5): ").strip()
        
        # Realizar operações
        if operacao == "1":
            resultado = sinal1 + sinal2
            plotar_operacao_visual(t, sinal1, sinal2, resultado, nome1, nome2, "Soma", "+")
        elif operacao == "2":
            resultado = sinal1 - sinal2
            plotar_operacao_visual(t, sinal1, sinal2, resultado, nome1, nome2, "Subtração", "-")
        elif operacao == "3":
            resultado = sinal1 * sinal2
            plotar_operacao_visual(t, sinal1, sinal2, resultado, nome1, nome2, "Multiplicação", "×")
        elif operacao == "4":
            # Evitar divisão por zero
            sinal2_safe = np.where(np.abs(sinal2) < 1e-10, 1e-10, sinal2)
            resultado = sinal1 / sinal2_safe
            plotar_operacao_visual(t, sinal1, sinal2, resultado, nome1, nome2, "Divisão", "÷")
        elif operacao == "5":
            # Plotar todas as operações
            soma = sinal1 + sinal2
            subtracao = sinal1 - sinal2
            multiplicacao = sinal1 * sinal2
            # Divisão segura
            sinal2_safe = np.where(np.abs(sinal2) < 1e-10, 1e-10, sinal2)
            divisao = sinal1 / sinal2_safe
            
            plotar_operacao_visual(t, sinal1, sinal2, soma, nome1, nome2, "Soma", "+")
            plotar_operacao_visual(t, sinal1, sinal2, subtracao, nome1, nome2, "Subtração", "-")
            plotar_operacao_visual(t, sinal1, sinal2, multiplicacao, nome1, nome2, "Multiplicação", "×")
            plotar_operacao_visual(t, sinal1, sinal2, divisao, nome1, nome2, "Divisão", "÷")
        else:
            print("❌ Operação inválida!")
            
    except ValueError:
        print("❌ Erro: Digite valores numéricos válidos!")
    except Exception as e:
        print(f"❌ Erro: {e}")

# Manter função original para compatibilidade
def operacoes_entre_sinais():
    """
    Função legada - chama a nova função universal.
    """
    operacoes_entre_sinais_universal()

def plotar_operacao_visual(t, sinal1, sinal2, resultado, nome1, nome2, tipo_op, simbolo):
    """
    Plota uma visualização completa de uma operação entre dois sinais.
    """
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 10))
    fig.suptitle(f'Operação: {nome1} {simbolo} {nome2}', fontsize=16, fontweight='bold')
    
    # Primeiro sinal
    ax1.plot(t, sinal1, 'b-', linewidth=2, label=nome1)
    ax1.set_title(f'Sinal 1: {nome1}', fontsize=12)
    ax1.set_xlabel('Tempo (t)')
    ax1.set_ylabel('Amplitude')
    ax1.grid(True, alpha=0.3)
    ax1.set_ylim(-0.2, 1.2)
    ax1.axhline(0, color='black', lw=0.5)
    ax1.axvline(0, color='black', lw=0.5)
    
    # Segundo sinal
    ax2.plot(t, sinal2, 'r-', linewidth=2, label=nome2)
    ax2.set_title(f'Sinal 2: {nome2}', fontsize=12)
    ax2.set_xlabel('Tempo (t)')
    ax2.set_ylabel('Amplitude')
    ax2.grid(True, alpha=0.3)
    ax2.set_ylim(-0.2, 1.2)
    ax2.axhline(0, color='black', lw=0.5)
    ax2.axvline(0, color='black', lw=0.5)
    
    # Resultado da operação
    cor_resultado = 'green' if tipo_op != "Subtração" else 'purple'
    ax3.plot(t, resultado, color=cor_resultado, linewidth=3, label=f'{nome1} {simbolo} {nome2}')
    ax3.set_title(f'{tipo_op}: {nome1} {simbolo} {nome2}', fontsize=12, fontweight='bold')
    ax3.set_xlabel('Tempo (t)')
    ax3.set_ylabel('Amplitude')
    ax3.grid(True, alpha=0.3)
    
    # Ajustar limites do eixo Y baseado no resultado
    y_min = min(resultado.min() - 0.1, -0.2)
    y_max = max(resultado.max() + 0.1, 1.2)
    ax3.set_ylim(y_min, y_max)
    ax3.axhline(0, color='black', lw=0.5)
    ax3.axvline(0, color='black', lw=0.5)
    
    # Comparação - todos os sinais juntos
    ax4.plot(t, sinal1, 'b-', linewidth=2, label=nome1, alpha=0.7)
    ax4.plot(t, sinal2, 'r-', linewidth=2, label=nome2, alpha=0.7)
    ax4.plot(t, resultado, color=cor_resultado, linewidth=3, label=f'{tipo_op}', alpha=0.9)
    ax4.set_title('Comparação Visual', fontsize=12)
    ax4.set_xlabel('Tempo (t)')
    ax4.set_ylabel('Amplitude')
    ax4.grid(True, alpha=0.3)
    ax4.set_ylim(y_min, y_max)
    ax4.axhline(0, color='black', lw=0.5)
    ax4.axvline(0, color='black', lw=0.5)
    ax4.legend(fontsize=10)
    
    plt.tight_layout()
    plt.show()
    
    # Mostrar informações numéricas
    print(f"\n📈 RESULTADO DA {tipo_op.upper()}:")
    print(f"   Operação: {nome1} {simbolo} {nome2}")
    print(f"   Valor máximo: {resultado.max():.3f}")
    print(f"   Valor mínimo: {resultado.min():.3f}")
    print(f"   Valor médio: {resultado.mean():.3f}")

def comparar_multiplos_sinais_universal():
    """
    Permite ao usuário comparar múltiplos sinais de diferentes tipos no mesmo gráfico.
    """
    print("\n" + "="*70)
    print("        COMPARAÇÃO UNIVERSAL DE MÚLTIPLOS SINAIS")
    print("="*70)
    print("🎯 Vamos comparar sinais de diferentes tipos!")
    
    try:
        # Definir intervalo de tempo
        t_min = float(input("⏰ Tempo inicial (ex: -5): ") or "-5")
        t_max = float(input("⏰ Tempo final (ex: 5): ") or "5")
        t = np.linspace(t_min, t_max, 1000)
        
        sinais_dict = {}
        cores_usadas = []
        
        while True:
            print(f"\n📊 SINAL #{len(sinais_dict) + 1}")
            print("="*40)
            mostrar_menu_categorias()
            
            categoria_input = input("\nCategoria (1-5) ou 'fim' para plotar: ").strip().lower()
            
            if categoria_input == 'fim' or categoria_input == 'f':
                break
                
            categorias = {
                "1": "degrau",
                "2": "rampa", 
                "3": "exponencial",
                "4": "pulso",
                "5": "senoidal"
            }
            
            if categoria_input not in categorias:
                print("❌ Categoria inválida!")
                continue
                
            categoria = categorias[categoria_input]
            
            # Submenu para tipos específicos
            tipo_sinal = None
            if categoria == "degrau":
                print("🔷 Tipos: 1=u(t), 2=u(t-a), 3=u(a-t)")
                tipo_num = input("Tipo (1-3): ").strip()
                tipos_degrau = {"1": "u(t)", "2": "u(t-a)", "3": "u(a-t)"}
                tipo_sinal = tipos_degrau.get(tipo_num)
                
            elif categoria == "pulso":
                print("⬜ Tipos: 1=Retangular, 2=Triangular")
                tipo_num = input("Tipo (1-2): ").strip()
                tipos_pulso = {"1": "retangular", "2": "triangular"}
                tipo_sinal = tipos_pulso.get(tipo_num)
            
            # Obter parâmetros
            print("⚙️ Parâmetros:")
            parametros = obter_parametros_sinal(categoria, tipo_sinal)
            
            try:
                # Gerar sinal
                sinal, nome, cor_sugerida = gerar_sinal_universal(t, categoria, tipo_sinal, parametros)
                
                # Evitar cores repetidas
                if cor_sugerida in cores_usadas:
                    cores_disponiveis = ['blue', 'red', 'green', 'orange', 'purple', 'brown', 'pink', 'gray', 'olive', 'cyan']
                    cor_sugerida = next((c for c in cores_disponiveis if c not in cores_usadas), 'black')
                
                cores_usadas.append(cor_sugerida)
                sinais_dict[nome] = sinal
                print(f"✅ Adicionado: {nome}")
                
            except Exception as e:
                print(f"❌ Erro ao gerar sinal: {e}")
                continue
        
        if sinais_dict:
            plotar_multiplos_sinais(t, sinais_dict, "🎯 Comparação Universal de Sinais")
            
            # Mostrar estatísticas
            print(f"\n📊 ESTATÍSTICAS DA COMPARAÇÃO:")
            print(f"   🔢 Total de sinais: {len(sinais_dict)}")
            print(f"   ⏱️ Intervalo de tempo: [{t_min}, {t_max}]")
            print(f"   📈 Resolução: {len(t)} pontos")
            
            for nome, sinal in sinais_dict.items():
                print(f"   • {nome}: max={sinal.max():.3f}, min={sinal.min():.3f}")
                
        else:
            print("❌ Nenhum sinal foi adicionado!")
            
    except ValueError:
        print("❌ Erro: Digite valores numéricos válidos!")
    except Exception as e:
        print(f"❌ Erro: {e}")

# Manter função original para compatibilidade
def comparar_multiplos_sinais():
    """
    Função legada - chama a nova função universal.
    """
    comparar_multiplos_sinais_universal()

def executar_exemplos_universal():
    """
    Executa exemplos predefinidos de todos os tipos de sinais.
    """
    print("\n" + "="*70)
    print("        EXEMPLOS UNIVERSAIS - TODOS OS TIPOS DE SINAIS")
    print("="*70)
    print("🚀 Executando exemplos de TODOS os tipos de sinais disponíveis...")
    
    # Definir intervalo de tempo
    t = np.linspace(-5, 5, 1000)
    
    print("\n📊 Gerando exemplos por categoria:")
    
    # === DEGRAU ===
    print("\n🔷 CATEGORIA: DEGRAU")
    sinal1, nome1, _ = gerar_sinal_universal(t, "degrau", "u(t)", {})
    sinal2, nome2, _ = gerar_sinal_universal(t, "degrau", "u(t-a)", {'a': 2})
    sinal3, nome3, _ = gerar_sinal_universal(t, "degrau", "u(a-t)", {'a': 2})
    
    plotar_sinal(t, sinal1, f"📈 Degrau: {nome1}", cor='blue')
    plotar_sinal(t, sinal2, f"📈 Degrau: {nome2}", cor='red')
    plotar_sinal(t, sinal3, f"📈 Degrau: {nome3}", cor='green')
    
    # === RAMPA ===
    print("\n📈 CATEGORIA: RAMPA")
    sinal4, nome4, _ = gerar_sinal_universal(t, "rampa", None, {'a': 1, 't0': 0})
    sinal5, nome5, _ = gerar_sinal_universal(t, "rampa", None, {'a': 2, 't0': 1})
    
    plotar_sinal(t, sinal4, f"📈 Rampa: {nome4}", cor='orange')
    plotar_sinal(t, sinal5, f"📈 Rampa: {nome5}", cor='darkorange')
    
    # === EXPONENCIAL ===
    print("\n📉 CATEGORIA: EXPONENCIAL")
    sinal6, nome6, _ = gerar_sinal_universal(t, "exponencial", None, {'a': 1, 'alpha': 1, 't0': 0})
    sinal7, nome7, _ = gerar_sinal_universal(t, "exponencial", None, {'a': 2, 'alpha': 0.5, 't0': 1})
    
    plotar_sinal(t, sinal6, f"📈 Exponencial: {nome6}", cor='purple')
    plotar_sinal(t, sinal7, f"📈 Exponencial: {nome7}", cor='magenta')
    
    # === PULSO ===
    print("\n⬜ CATEGORIA: PULSO")
    sinal8, nome8, _ = gerar_sinal_universal(t, "pulso", "retangular", {'amplitude': 1, 'largura': 2, 't0': 0})
    sinal9, nome9, _ = gerar_sinal_universal(t, "pulso", "triangular", {'amplitude': 1, 'largura': 3, 't0': -1})
    
    plotar_sinal(t, sinal8, f"📈 Pulso: {nome8}", cor='brown')
    plotar_sinal(t, sinal9, f"📈 Pulso: {nome9}", cor='pink')
    
    # === SENOIDAL ===
    print("\n🌊 CATEGORIA: SENOIDAL")
    sinal10, nome10, _ = gerar_sinal_universal(t, "senoidal", None, {'amplitude': 1, 'frequencia': 0.5, 'fase': 0, 't0': 0})
    sinal11, nome11, _ = gerar_sinal_universal(t, "senoidal", None, {'amplitude': 0.7, 'frequencia': 1, 'fase': np.pi/4, 't0': 0})
    
    plotar_sinal(t, sinal10, f"📈 Senoidal: {nome10}", cor='teal')
    plotar_sinal(t, sinal11, f"📈 Senoidal: {nome11}", cor='cyan')
    
    # === COMPARAÇÕES ===
    print("\n🎯 COMPARAÇÕES E OPERAÇÕES:")
    
    # Comparação por categoria
    degraus = {"u(t)": sinal1, "u(t-2)": sinal2, "u(2-t)": sinal3}
    plotar_multiplos_sinais(t, degraus, "🔷 Comparação: Sinais de Degrau")
    
    rampas = {"Rampa 1": sinal4, "Rampa 2": sinal5}
    plotar_multiplos_sinais(t, rampas, "📈 Comparação: Sinais de Rampa")
    
    exponenciais = {"Exp 1": sinal6, "Exp 2": sinal7}
    plotar_multiplos_sinais(t, exponenciais, "📉 Comparação: Sinais Exponenciais")
    
    pulsos = {"Retangular": sinal8, "Triangular": sinal9}
    plotar_multiplos_sinais(t, pulsos, "⬜ Comparação: Pulsos")
    
    senoidais = {"Sen 1": sinal10, "Sen 2": sinal11}
    plotar_multiplos_sinais(t, senoidais, "🌊 Comparação: Sinais Senoidais")
    
    # Comparação mista
    mistura = {
        "Degrau": sinal1,
        "Rampa": sinal4,
        "Exponencial": sinal6,
        "Pulso Ret.": sinal8,
        "Senoidal": sinal10
    }
    plotar_multiplos_sinais(t, mistura, "🎭 Comparação: Mix de Todos os Tipos")
    
    # Demonstração de operações interessantes
    print("\n🔢 OPERAÇÕES INTERESSANTES:")
    
    # Rampa × Degrau deslocado = Rampa deslocada
    op1 = sinal4 * sinal2
    plotar_operacao_visual(t, sinal4, sinal2, op1, "Rampa", "u(t-2)", "Rampa Deslocada", "×")
    
    # Exponencial × Senoidal = Senoidal amortecida
    op2 = sinal6 * sinal10
    plotar_operacao_visual(t, sinal6, sinal10, op2, "Exponencial", "Senoidal", "Senoidal Amortecida", "×")
    
    print("\n✅ TODOS OS EXEMPLOS UNIVERSAIS EXECUTADOS!")
    print("   🔷 3 sinais de degrau")
    print("   📈 2 sinais de rampa")
    print("   📉 2 sinais exponenciais")
    print("   ⬜2 pulsos (retangular e triangular)")
    print("   🌊 2 sinais senoidais")
    print("   📊 6 gráficos de comparação")
    print("   🔢 2 operações demonstrativas")

def explorar_todos_sinais():
    """
    Função interativa para explorar todos os tipos de sinais disponíveis.
    """
    print("\n" + "="*70)
    print("        EXPLORAÇÃO INTERATIVA DE TODOS OS SINAIS")
    print("="*70)
    print("🌟 Explore cada categoria de sinal individualmente!")
    
    while True:
        print("\n🎯 CATEGORIAS PARA EXPLORAR:")
        print("1. 🔷 Degrau - Explore u(t), u(t-a), u(a-t)")
        print("2. 📈 Rampa - Explore diferentes inclinações e deslocamentos")
        print("3. 📉 Exponencial - Explore decaimentos e amplitudes")
        print("4. ⬜ Pulso - Explore retangulares e triangulares")
        print("5. 🌊 Senoidal - Explore frequências e fases")
        print("6. 🎲 Exemplo aleatório - Gere um sinal surpresa")
        print("7. 🔙 Voltar ao menu principal")
        
        try:
            escolha = input("\nEscolha uma categoria (1-7): ").strip()
            
            if escolha == "7":
                print("🔙 Voltando ao menu principal...")
                break
                
            # Definir intervalo de tempo padrão
            t = np.linspace(-5, 5, 1000)
            
            if escolha == "1":
                print("\n🔷 EXPLORANDO DEGRAUS:")
                exemplos_degrau = [
                    ("u(t)", {}),
                    ("u(t-a)", {'a': 1}),
                    ("u(t-a)", {'a': -2}),
                    ("u(a-t)", {'a': 3})
                ]
                
                for tipo, params in exemplos_degrau:
                    sinal, nome, cor = gerar_sinal_universal(t, "degrau", tipo, params)
                    plotar_sinal(t, sinal, f"🔷 {nome}", cor=cor)
                    input("Pressione Enter para o próximo...")
                    
            elif escolha == "2":
                print("\n📈 EXPLORANDO RAMPAS:")
                exemplos_rampa = [
                    {'a': 0.5, 't0': 0},
                    {'a': 1, 't0': 0},
                    {'a': 2, 't0': 0},
                    {'a': 1, 't0': 2},
                    {'a': -1, 't0': 1}
                ]
                
                for params in exemplos_rampa:
                    sinal, nome, cor = gerar_sinal_universal(t, "rampa", None, params)
                    plotar_sinal(t, sinal, f"📈 {nome}", cor=cor)
                    input("Pressione Enter para o próximo...")
                    
            elif escolha == "3":
                print("\n📉 EXPLORANDO EXPONENCIAIS:")
                exemplos_exp = [
                    {'a': 1, 'alpha': 0.5, 't0': 0},
                    {'a': 1, 'alpha': 1, 't0': 0},
                    {'a': 1, 'alpha': 2, 't0': 0},
                    {'a': 2, 'alpha': 1, 't0': 1}
                ]
                
                for params in exemplos_exp:
                    sinal, nome, cor = gerar_sinal_universal(t, "exponencial", None, params)
                    plotar_sinal(t, sinal, f"📉 {nome}", cor=cor)
                    input("Pressione Enter para o próximo...")
                    
            elif escolha == "4":
                print("\n⬜ EXPLORANDO PULSOS:")
                exemplos_pulso = [
                    ("retangular", {'amplitude': 1, 'largura': 1, 't0': 0}),
                    ("retangular", {'amplitude': 2, 'largura': 3, 't0': -1}),
                    ("triangular", {'amplitude': 1, 'largura': 2, 't0': 0}),
                    ("triangular", {'amplitude': 1.5, 'largura': 4, 't0': -1})
                ]
                
                for tipo, params in exemplos_pulso:
                    sinal, nome, cor = gerar_sinal_universal(t, "pulso", tipo, params)
                    plotar_sinal(t, sinal, f"⬜ {nome}", cor=cor)
                    input("Pressione Enter para o próximo...")
                    
            elif escolha == "5":
                print("\n🌊 EXPLORANDO SENOIDAIS:")
                exemplos_sen = [
                    {'amplitude': 1, 'frequencia': 0.2, 'fase': 0, 't0': 0},
                    {'amplitude': 1, 'frequencia': 0.5, 'fase': 0, 't0': 0},
                    {'amplitude': 1, 'frequencia': 1, 'fase': np.pi/2, 't0': 0},
                    {'amplitude': 1.5, 'frequencia': 0.3, 'fase': np.pi, 't0': 1}
                ]
                
                for params in exemplos_sen:
                    sinal, nome, cor = gerar_sinal_universal(t, "senoidal", None, params)
                    plotar_sinal(t, sinal, f"🌊 {nome}", cor=cor)
                    input("Pressione Enter para o próximo...")
                    
            elif escolha == "6":
                print("\n🎲 SINAL SURPRESA!")
                # Gerar sinal aleatório
                import random
                categorias = ["degrau", "rampa", "exponencial", "pulso", "senoidal"]
                categoria = random.choice(categorias)
                
                if categoria == "degrau":
                    tipos = ["u(t)", "u(t-a)", "u(a-t)"]
                    tipo = random.choice(tipos)
                    params = {'a': random.uniform(-3, 3)} if tipo != "u(t)" else {}
                elif categoria == "rampa":
                    tipo = None
                    params = {'a': random.uniform(0.5, 3), 't0': random.uniform(-2, 2)}
                elif categoria == "exponencial":
                    tipo = None
                    params = {'a': random.uniform(0.5, 2), 'alpha': random.uniform(0.3, 2), 't0': random.uniform(-1, 2)}
                elif categoria == "pulso":
                    tipo = random.choice(["retangular", "triangular"])
                    params = {'amplitude': random.uniform(0.5, 2), 'largura': random.uniform(1, 4), 't0': random.uniform(-2, 1)}
                else:  # senoidal
                    tipo = None
                    params = {'amplitude': random.uniform(0.5, 2), 'frequencia': random.uniform(0.2, 1), 
                             'fase': random.uniform(0, 2*np.pi), 't0': random.uniform(-1, 2)}
                
                sinal, nome, cor = gerar_sinal_universal(t, categoria, tipo, params)
                plotar_sinal(t, sinal, f"🎲 Surpresa: {nome}", cor=cor)
                print(f"🎉 Sinal surpresa gerado: {categoria.title()} - {nome}")
                
            else:
                print("❌ Opção inválida!")
                
        except ValueError:
            print("❌ Erro: Digite valores válidos!")
        except Exception as e:
            print(f"❌ Erro: {e}")

# Manter função original para compatibilidade
def executar_exemplos():
    """
    Função legada - chama a nova função universal.
    """
    executar_exemplos_universal()

def mostrar_boas_vindas():
    """
    Mostra as boas-vindas e informações iniciais do programa.
    """
    print("\n" + "="*80)
    print("🎯 BEM-VINDO AO GERADOR UNIVERSAL DE SINAIS! 🎯")
    print("="*80)
    print("📚 Este programa permite plotar e manipular diversos tipos de sinais:")
    print("\n🔷 DEGRAU:      u(t), u(t-a), u(a-t)")
    print("📈 RAMPA:       r(t) = a⋅(t-t0)⋅u(t-t0)")
    print("📉 EXPONENCIAL: a⋅e^(-α(t-t0))⋅u(t-t0)")
    print("⬜ PULSO:       Retangular e Triangular")
    print("🌊 SENOIDAL:    a⋅sin(2πf(t-t0)+φ)⋅u(t-t0)")
    print("\n🎯 FUNCIONALIDADES:")
    print("   • Plotar sinais individuais com parâmetros personalizáveis")
    print("   • Comparar múltiplos sinais de diferentes tipos")
    print("   • Realizar operações matemáticas (soma, subtração, multiplicação, divisão)")
    print("   • Explorar exemplos predefinidos de todos os tipos")
    print("   • Modo exploração interativa por categoria")
    print("\n💡 DICAS:")
    print("   • Use Ctrl+C para interromper a qualquer momento")
    print("   • Valores padrão aparecem entre parênteses - pressione Enter para usar")
    print("   • Todos os gráficos são interativos - você pode dar zoom e mover")
    print("   • Experimente diferentes combinações de sinais!")
    print("="*80)

# --- SCRIPT PRINCIPAL ---
if __name__ == "__main__":
    try:
        # Mostrar boas-vindas
        mostrar_boas_vindas()
        
        # Opção 1: Modo interativo
        menu_interativo()
        
        # Opção 2: Executar exemplos automaticamente (descomente as linhas abaixo)
        # print("Executando exemplos automaticamente...")
        # executar_exemplos()
        
    except KeyboardInterrupt:
        print("\n\n🛑 Programa interrompido pelo usuário.")
        print("👋 Até a próxima!")
    except Exception as e:
        print(f"\n❌ Erro crítico: {e}")
        print("🔧 Por favor, reinicie o programa.")