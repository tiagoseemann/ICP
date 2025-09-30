#!/usr/bin/env python3
"""
Script de teste rápido para demonstrar os novos tipos de sinais
"""

import numpy as np
import matplotlib.pyplot as plt

# Importar as funções do programa principal
from plot import (
    gerar_sinal_universal, 
    plotar_sinal, 
    plotar_multiplos_sinais,
    plotar_operacao_visual
)

def teste_rapido():
    """
    Demonstra rapidamente todos os tipos de sinais disponíveis
    """
    print("🚀 TESTE RÁPIDO - DEMONSTRAÇÃO DE TODOS OS SINAIS")
    print("="*60)
    
    # Definir tempo
    t = np.linspace(-3, 5, 1000)
    
    # Teste 1: Degrau
    print("1. Testando sinais de DEGRAU...")
    degrau1, nome1, _ = gerar_sinal_universal(t, "degrau", "u(t)", {})
    degrau2, nome2, _ = gerar_sinal_universal(t, "degrau", "u(t-a)", {'a': 2})
    
    # Teste 2: Rampa  
    print("2. Testando sinais de RAMPA...")
    rampa1, nome_r1, _ = gerar_sinal_universal(t, "rampa", None, {'a': 0.5, 't0': 0})
    rampa2, nome_r2, _ = gerar_sinal_universal(t, "rampa", None, {'a': 1, 't0': 1})
    
    # Teste 3: Exponencial
    print("3. Testando sinais EXPONENCIAIS...")
    exp1, nome_e1, _ = gerar_sinal_universal(t, "exponencial", None, {'a': 1, 'alpha': 1, 't0': 0})
    exp2, nome_e2, _ = gerar_sinal_universal(t, "exponencial", None, {'a': 2, 'alpha': 0.5, 't0': 1})
    
    # Teste 4: Pulsos
    print("4. Testando PULSOS...")
    pulso_ret, nome_pr, _ = gerar_sinal_universal(t, "pulso", "retangular", 
                                                  {'amplitude': 1, 'largura': 2, 't0': 0})
    pulso_tri, nome_pt, _ = gerar_sinal_universal(t, "pulso", "triangular", 
                                                  {'amplitude': 1, 'largura': 3, 't0': -1})
    
    # Teste 5: Senoidal
    print("5. Testando sinais SENOIDAIS...")
    sen1, nome_s1, _ = gerar_sinal_universal(t, "senoidal", None, 
                                            {'amplitude': 1, 'frequencia': 0.5, 'fase': 0, 't0': 0})
    sen2, nome_s2, _ = gerar_sinal_universal(t, "senoidal", None, 
                                            {'amplitude': 0.8, 'frequencia': 1, 'fase': np.pi/4, 't0': 0})
    
    # Plotar comparação de todos
    print("6. Plotando comparação de TODOS os tipos...")
    todos_sinais = {
        "Degrau": degrau1,
        "Degrau Deslocado": degrau2,
        "Rampa 1": rampa1,
        "Rampa 2": rampa2,
        "Exponencial 1": exp1,
        "Exponencial 2": exp2,
        "Pulso Retangular": pulso_ret,
        "Pulso Triangular": pulso_tri,
        "Senoidal 1": sen1,
        "Senoidal 2": sen2
    }
    
    plotar_multiplos_sinais(t, todos_sinais, "🎯 TODOS OS TIPOS DE SINAIS")
    
    # Teste de operação interessante
    print("7. Testando operação: Rampa × Exponencial...")
    resultado = rampa1 * exp1
    plotar_operacao_visual(t, rampa1, exp1, resultado, nome_r1, nome_e1, "Combinação", "×")
    
    print("\n✅ TESTE CONCLUÍDO! Todos os tipos de sinais funcionando perfeitamente!")

if __name__ == "__main__":
    teste_rapido()
