#!/usr/bin/env python3
"""
Frontend Interativo para Gerador Universal de Sinais
Usando Streamlit para interface web integrada
"""

import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import plotly.graph_objects as go
import plotly.subplots as sp
from plotly.subplots import make_subplots
import pandas as pd

# Configurar a página
st.set_page_config(
    page_title="🎯 Gerador Universal de Sinais",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Funções de geração de sinais (copiadas do arquivo principal)
def degrau_unitario(t):
    """Define a função degrau unitário 1(t)."""
    return np.where(t >= 0, 1.0, 0.0)

def sinal_rampa(t, a=1, t0=0):
    """Gera sinal rampa: r(t) = a*(t-t0)*u(t-t0)"""
    return a * (t - t0) * degrau_unitario(t - t0)

def sinal_exponencial(t, a=1, alpha=1, t0=0):
    """Gera sinal exponencial: x(t) = a*e^(-alpha*(t-t0))*u(t-t0)"""
    return a * np.exp(-alpha * (t - t0)) * degrau_unitario(t - t0)

def sinal_pulso_retangular(t, amplitude=1, largura=1, t0=0):
    """Gera pulso retangular"""
    return amplitude * (degrau_unitario(t - t0) - degrau_unitario(t - t0 - largura))

def sinal_pulso_triangular(t, amplitude=1, largura=2, t0=0):
    """Gera pulso triangular"""
    meio = largura / 2
    parte1 = (amplitude / meio) * (t - t0) * degrau_unitario(t - t0) * degrau_unitario(t0 + meio - t)
    parte2 = amplitude * degrau_unitario(t - t0 - meio) * degrau_unitario(t0 + largura - t) - \
             (amplitude / meio) * (t - t0 - meio) * degrau_unitario(t - t0 - meio) * degrau_unitario(t0 + largura - t)
    return parte1 + parte2

def sinal_senoidal(t, amplitude=1, frequencia=1, fase=0, t0=0):
    """Gera sinal senoidal"""
    return amplitude * np.sin(2 * np.pi * frequencia * (t - t0) + fase) * degrau_unitario(t - t0)

def gerar_sinal_universal(t, categoria, tipo_sinal, parametros):
    """
    Gera diferentes tipos de sinais baseado na categoria e tipo especificado.
    """
    if categoria == "degrau":
        if tipo_sinal == "u(t)":
            sinal = degrau_unitario(t)
            nome = "u(t)"
        elif tipo_sinal == "u(t-a)":
            a = parametros.get('a', 0)
            sinal = degrau_unitario(t - a)
            nome = f"u(t-{a})" if a >= 0 else f"u(t+{abs(a)})"
        elif tipo_sinal == "u(a-t)":
            a = parametros.get('a', 0)
            sinal = degrau_unitario(a - t)
            nome = f"u({a}-t)"
        else:
            raise ValueError("Tipo de degrau não reconhecido!")
            
    elif categoria == "rampa":
        a = parametros.get('a', 1)
        t0 = parametros.get('t0', 0)
        sinal = sinal_rampa(t, a, t0)
        nome = f"r(t) = {a}(t-{t0})u(t-{t0})" if t0 != 0 else f"r(t) = {a}t⋅u(t)"
        
    elif categoria == "exponencial":
        a = parametros.get('a', 1)
        alpha = parametros.get('alpha', 1)
        t0 = parametros.get('t0', 0)
        sinal = sinal_exponencial(t, a, alpha, t0)
        nome = f"{a}e^(-{alpha}(t-{t0}))u(t-{t0})" if t0 != 0 else f"{a}e^(-{alpha}t)u(t)"
        
    elif categoria == "pulso":
        if tipo_sinal == "retangular":
            amplitude = parametros.get('amplitude', 1)
            largura = parametros.get('largura', 1)
            t0 = parametros.get('t0', 0)
            sinal = sinal_pulso_retangular(t, amplitude, largura, t0)
            nome = f"Pulso Ret. A={amplitude}, L={largura}, t₀={t0}"
        elif tipo_sinal == "triangular":
            amplitude = parametros.get('amplitude', 1)
            largura = parametros.get('largura', 2)
            t0 = parametros.get('t0', 0)
            sinal = sinal_pulso_triangular(t, amplitude, largura, t0)
            nome = f"Pulso Tri. A={amplitude}, L={largura}, t₀={t0}"
        else:
            raise ValueError("Tipo de pulso não reconhecido!")
            
    elif categoria == "senoidal":
        amplitude = parametros.get('amplitude', 1)
        frequencia = parametros.get('frequencia', 1)
        fase = parametros.get('fase', 0)
        t0 = parametros.get('t0', 0)
        sinal = sinal_senoidal(t, amplitude, frequencia, fase, t0)
        nome = f"{amplitude}sin(2π{frequencia}(t-{t0})+{fase})u(t-{t0})" if t0 != 0 else f"{amplitude}sin(2π{frequencia}t+{fase})u(t)"
        
    else:
        raise ValueError("Categoria de sinal não reconhecida!")
    
    return sinal, nome

def plotar_com_plotly(t, sinais_dict, titulo="Sinal"):
    """
    Cria gráfico interativo com Plotly
    """
    fig = go.Figure()
    
    cores = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd', 
             '#8c564b', '#e377c2', '#7f7f7f', '#bcbd22', '#17becf']
    
    for i, (nome, sinal) in enumerate(sinais_dict.items()):
        cor = cores[i % len(cores)]
        fig.add_trace(go.Scatter(
            x=t, 
            y=sinal, 
            mode='lines',
            name=nome,
            line=dict(color=cor, width=2),
            hovertemplate=f'<b>{nome}</b><br>t: %{{x:.3f}}<br>Amplitude: %{{y:.3f}}<extra></extra>'
        ))
    
    fig.update_layout(
        title=dict(text=titulo, x=0.5, font=dict(size=16)),
        xaxis_title="Tempo (t)",
        yaxis_title="Amplitude",
        hovermode='x unified',
        template='plotly_white',
        height=500,
        showlegend=True,
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    
    fig.update_xaxes(showgrid=True, gridwidth=1, gridcolor='lightgray')
    fig.update_yaxes(showgrid=True, gridwidth=1, gridcolor='lightgray')
    
    return fig

def plotar_operacao_com_plotly(t, sinal1, sinal2, resultado, nome1, nome2, operacao, simbolo):
    """
    Cria visualização de operação com subplots
    """
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=(f'Sinal 1: {nome1}', f'Sinal 2: {nome2}', 
                       f'{operacao}: {nome1} {simbolo} {nome2}', 'Comparação'),
        specs=[[{"secondary_y": False}, {"secondary_y": False}],
               [{"secondary_y": False}, {"secondary_y": False}]]
    )
    
    # Sinal 1
    fig.add_trace(go.Scatter(x=t, y=sinal1, name=nome1, line=dict(color='blue', width=2)), row=1, col=1)
    
    # Sinal 2
    fig.add_trace(go.Scatter(x=t, y=sinal2, name=nome2, line=dict(color='red', width=2)), row=1, col=2)
    
    # Resultado
    cor_resultado = 'green' if operacao != "Subtração" else 'purple'
    fig.add_trace(go.Scatter(x=t, y=resultado, name=f'{operacao}', line=dict(color=cor_resultado, width=3)), row=2, col=1)
    
    # Comparação
    fig.add_trace(go.Scatter(x=t, y=sinal1, name=nome1, line=dict(color='blue', width=2), opacity=0.7), row=2, col=2)
    fig.add_trace(go.Scatter(x=t, y=sinal2, name=nome2, line=dict(color='red', width=2), opacity=0.7), row=2, col=2)
    fig.add_trace(go.Scatter(x=t, y=resultado, name=f'{operacao}', line=dict(color=cor_resultado, width=3), opacity=0.9), row=2, col=2)
    
    fig.update_layout(
        title=dict(text=f'Operação: {nome1} {simbolo} {nome2}', x=0.5, font=dict(size=16)),
        height=600,
        showlegend=False,
        template='plotly_white'
    )
    
    # Atualizar eixos
    for row in [1, 2]:
        for col in [1, 2]:
            fig.update_xaxes(title_text="Tempo (t)", showgrid=True, gridwidth=1, gridcolor='lightgray', row=row, col=col)
            fig.update_yaxes(title_text="Amplitude", showgrid=True, gridwidth=1, gridcolor='lightgray', row=row, col=col)
    
    return fig

# Interface Principal
def main():
    # Título principal
    st.title("🎯 Gerador Universal de Sinais")
    st.markdown("---")
    
    # Sidebar para configurações globais
    with st.sidebar:
        st.header("⚙️ Configurações Globais")
        
        # Configuração do tempo
        st.subheader("⏰ Intervalo de Tempo")
        col1, col2 = st.columns(2)
        with col1:
            t_min = st.number_input("Tempo inicial", value=-5.0, step=0.1, format="%.1f")
        with col2:
            t_max = st.number_input("Tempo final", value=5.0, step=0.1, format="%.1f")
        
        pontos = st.slider("Número de pontos", min_value=100, max_value=5000, value=1000, step=100)
        
        # Gerar vetor de tempo
        t = np.linspace(t_min, t_max, pontos)
        
        # Modo de operação
        st.subheader("🎯 Modo de Operação")
        modo = st.selectbox(
            "Escolha o modo:",
            ["📊 Sinal Individual", "📈 Múltiplos Sinais", "🔢 Operações", "🚀 Exemplos"]
        )
    
    # Modo Sinal Individual
    if modo == "📊 Sinal Individual":
        st.header("📊 Plotar Sinal Individual")
        
        col1, col2 = st.columns([1, 2])
        
        with col1:
            st.subheader("🔧 Configuração do Sinal")
            
            categoria = st.selectbox(
                "Categoria do Sinal:",
                ["degrau", "rampa", "exponencial", "pulso", "senoidal"],
                format_func=lambda x: {
                    "degrau": "🔷 Degrau",
                    "rampa": "📈 Rampa", 
                    "exponencial": "📉 Exponencial",
                    "pulso": "⬜ Pulso",
                    "senoidal": "🌊 Senoidal"
                }[x]
            )
            
            # Parâmetros específicos por categoria
            parametros = {}
            tipo_sinal = None
            
            if categoria == "degrau":
                tipo_sinal = st.selectbox("Tipo:", ["u(t)", "u(t-a)", "u(a-t)"])
                if tipo_sinal in ["u(t-a)", "u(a-t)"]:
                    parametros['a'] = st.number_input("Parâmetro 'a':", value=0.0, step=0.1)
                    
            elif categoria == "rampa":
                parametros['a'] = st.number_input("Inclinação 'a':", value=1.0, step=0.1)
                parametros['t0'] = st.number_input("Deslocamento 't₀':", value=0.0, step=0.1)
                
            elif categoria == "exponencial":
                parametros['a'] = st.number_input("Amplitude 'a':", value=1.0, step=0.1)
                parametros['alpha'] = st.number_input("Decaimento 'α':", value=1.0, step=0.1, min_value=0.1)
                parametros['t0'] = st.number_input("Deslocamento 't₀':", value=0.0, step=0.1)
                
            elif categoria == "pulso":
                tipo_sinal = st.selectbox("Tipo:", ["retangular", "triangular"])
                parametros['amplitude'] = st.number_input("Amplitude:", value=1.0, step=0.1)
                parametros['largura'] = st.number_input("Largura:", value=2.0, step=0.1, min_value=0.1)
                parametros['t0'] = st.number_input("Posição inicial 't₀':", value=0.0, step=0.1)
                
            elif categoria == "senoidal":
                parametros['amplitude'] = st.number_input("Amplitude:", value=1.0, step=0.1)
                parametros['frequencia'] = st.number_input("Frequência (Hz):", value=1.0, step=0.1, min_value=0.1)
                parametros['fase'] = st.number_input("Fase (rad):", value=0.0, step=0.1)
                parametros['t0'] = st.number_input("Deslocamento 't₀':", value=0.0, step=0.1)
            
            # Botão para gerar
            if st.button("🎯 Gerar Sinal", type="primary"):
                try:
                    sinal, nome = gerar_sinal_universal(t, categoria, tipo_sinal, parametros)
                    
                    # Armazenar no estado da sessão
                    st.session_state.sinal_atual = {nome: sinal}
                    st.session_state.nome_atual = nome
                    st.session_state.sinal_array = sinal
                    
                    st.success(f"✅ Sinal gerado: {nome}")
                    
                    # Mostrar estatísticas
                    st.subheader("📊 Estatísticas")
                    col_a, col_b = st.columns(2)
                    with col_a:
                        st.metric("Máximo", f"{sinal.max():.3f}")
                        st.metric("Mínimo", f"{sinal.min():.3f}")
                    with col_b:
                        st.metric("Média", f"{sinal.mean():.3f}")
                        st.metric("RMS", f"{np.sqrt(np.mean(sinal**2)):.3f}")
                        
                except Exception as e:
                    st.error(f"❌ Erro: {str(e)}")
        
        with col2:
            st.subheader("📈 Visualização")
            
            if 'sinal_atual' in st.session_state:
                fig = plotar_com_plotly(t, st.session_state.sinal_atual, 
                                      f"Sinal: {st.session_state.nome_atual}")
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("👆 Configure um sinal na coluna à esquerda e clique em 'Gerar Sinal'")
    
    # Modo Múltiplos Sinais
    elif modo == "📈 Múltiplos Sinais":
        st.header("📈 Comparar Múltiplos Sinais")
        
        # Inicializar lista de sinais
        if 'sinais_multiplos' not in st.session_state:
            st.session_state.sinais_multiplos = {}
        
        col1, col2 = st.columns([1, 2])
        
        with col1:
            st.subheader("➕ Adicionar Sinal")
            
            # Formulário para adicionar sinal
            with st.form("form_sinal"):
                categoria = st.selectbox(
                    "Categoria:",
                    ["degrau", "rampa", "exponencial", "pulso", "senoidal"],
                    format_func=lambda x: {
                        "degrau": "🔷 Degrau",
                        "rampa": "📈 Rampa", 
                        "exponencial": "📉 Exponencial",
                        "pulso": "⬜ Pulso",
                        "senoidal": "🌊 Senoidal"
                    }[x]
                )
                
                # Interface simplificada para múltiplos sinais
                if categoria == "degrau":
                    tipo = st.selectbox("Tipo:", ["u(t)", "u(t-a)", "u(a-t)"])
                    a_val = st.number_input("Parâmetro 'a':", value=0.0) if tipo != "u(t)" else 0
                    params = {'a': a_val} if tipo != "u(t)" else {}
                    tipo_sinal = tipo
                    
                elif categoria == "rampa":
                    a_val = st.number_input("Inclinação:", value=1.0)
                    t0_val = st.number_input("Deslocamento:", value=0.0)
                    params = {'a': a_val, 't0': t0_val}
                    tipo_sinal = None
                    
                elif categoria == "exponencial":
                    a_val = st.number_input("Amplitude:", value=1.0)
                    alpha_val = st.number_input("Decaimento:", value=1.0, min_value=0.1)
                    t0_val = st.number_input("Deslocamento:", value=0.0)
                    params = {'a': a_val, 'alpha': alpha_val, 't0': t0_val}
                    tipo_sinal = None
                    
                elif categoria == "pulso":
                    tipo = st.selectbox("Tipo:", ["retangular", "triangular"])
                    amp_val = st.number_input("Amplitude:", value=1.0)
                    larg_val = st.number_input("Largura:", value=2.0, min_value=0.1)
                    t0_val = st.number_input("Posição:", value=0.0)
                    params = {'amplitude': amp_val, 'largura': larg_val, 't0': t0_val}
                    tipo_sinal = tipo
                    
                else:  # senoidal
                    amp_val = st.number_input("Amplitude:", value=1.0)
                    freq_val = st.number_input("Frequência:", value=1.0, min_value=0.1)
                    fase_val = st.number_input("Fase:", value=0.0)
                    t0_val = st.number_input("Deslocamento:", value=0.0)
                    params = {'amplitude': amp_val, 'frequencia': freq_val, 'fase': fase_val, 't0': t0_val}
                    tipo_sinal = None
                
                submitted = st.form_submit_button("➕ Adicionar Sinal", type="primary")
                
                if submitted:
                    try:
                        sinal, nome = gerar_sinal_universal(t, categoria, tipo_sinal, params)
                        st.session_state.sinais_multiplos[nome] = sinal
                        st.success(f"✅ Adicionado: {nome}")
                    except Exception as e:
                        st.error(f"❌ Erro: {str(e)}")
            
            # Lista de sinais adicionados
            if st.session_state.sinais_multiplos:
                st.subheader("📋 Sinais Adicionados")
                for nome in st.session_state.sinais_multiplos.keys():
                    col_nome, col_del = st.columns([3, 1])
                    with col_nome:
                        st.text(nome)
                    with col_del:
                        if st.button("🗑️", key=f"del_{nome}"):
                            del st.session_state.sinais_multiplos[nome]
                            st.rerun()
                
                if st.button("🗑️ Limpar Todos", type="secondary"):
                    st.session_state.sinais_multiplos = {}
                    st.rerun()
        
        with col2:
            st.subheader("📊 Comparação Visual")
            
            if st.session_state.sinais_multiplos:
                fig = plotar_com_plotly(t, st.session_state.sinais_multiplos, 
                                      f"Comparação de {len(st.session_state.sinais_multiplos)} Sinais")
                st.plotly_chart(fig, use_container_width=True)
                
                # Estatísticas comparativas
                st.subheader("📊 Estatísticas Comparativas")
                stats_data = []
                for nome, sinal in st.session_state.sinais_multiplos.items():
                    stats_data.append({
                        'Sinal': nome,
                        'Máximo': f"{sinal.max():.3f}",
                        'Mínimo': f"{sinal.min():.3f}",
                        'Média': f"{sinal.mean():.3f}",
                        'RMS': f"{np.sqrt(np.mean(sinal**2)):.3f}"
                    })
                
                if stats_data:
                    df_stats = pd.DataFrame(stats_data)
                    st.dataframe(df_stats, use_container_width=True)
            else:
                st.info("👆 Adicione sinais usando o formulário à esquerda")
    
    # Modo Operações
    elif modo == "🔢 Operações":
        st.header("🔢 Operações Entre Sinais")
        
        col1, col2 = st.columns([1, 2])
        
        with col1:
            st.subheader("⚙️ Configurar Operação")
            
            # Primeiro sinal
            st.write("**1️⃣ Primeiro Sinal**")
            cat1 = st.selectbox("Categoria 1:", ["degrau", "rampa", "exponencial", "pulso", "senoidal"], key="cat1")
            
            # Interface simplificada para operações
            if cat1 == "degrau":
                tipo1 = st.selectbox("Tipo 1:", ["u(t)", "u(t-a)", "u(a-t)"], key="tipo1")
                a1 = st.number_input("Parâmetro 'a' 1:", value=0.0, key="a1") if tipo1 != "u(t)" else 0
                params1 = {'a': a1} if tipo1 != "u(t)" else {}
                tipo_sinal1 = tipo1
            elif cat1 == "rampa":
                a1 = st.number_input("Inclinação 1:", value=1.0, key="rampa_a1")
                params1 = {'a': a1, 't0': 0}
                tipo_sinal1 = None
            elif cat1 == "exponencial":
                a1 = st.number_input("Amplitude 1:", value=1.0, key="exp_a1")
                alpha1 = st.number_input("Decaimento 1:", value=1.0, min_value=0.1, key="exp_alpha1")
                params1 = {'a': a1, 'alpha': alpha1, 't0': 0}
                tipo_sinal1 = None
            else:
                # Configuração básica para pulso e senoidal
                params1 = {'amplitude': 1, 'largura': 2, 't0': 0} if cat1 == "pulso" else {'amplitude': 1, 'frequencia': 1, 'fase': 0, 't0': 0}
                tipo_sinal1 = "retangular" if cat1 == "pulso" else None
            
            st.write("---")
            
            # Segundo sinal
            st.write("**2️⃣ Segundo Sinal**")
            cat2 = st.selectbox("Categoria 2:", ["degrau", "rampa", "exponencial", "pulso", "senoidal"], key="cat2")
            
            if cat2 == "degrau":
                tipo2 = st.selectbox("Tipo 2:", ["u(t)", "u(t-a)", "u(a-t)"], key="tipo2")
                a2 = st.number_input("Parâmetro 'a' 2:", value=2.0, key="a2") if tipo2 != "u(t)" else 0
                params2 = {'a': a2} if tipo2 != "u(t)" else {}
                tipo_sinal2 = tipo2
            elif cat2 == "rampa":
                a2 = st.number_input("Inclinação 2:", value=0.5, key="rampa_a2")
                params2 = {'a': a2, 't0': 0}
                tipo_sinal2 = None
            elif cat2 == "exponencial":
                a2 = st.number_input("Amplitude 2:", value=1.0, key="exp_a2")
                alpha2 = st.number_input("Decaimento 2:", value=0.5, min_value=0.1, key="exp_alpha2")
                params2 = {'a': a2, 'alpha': alpha2, 't0': 0}
                tipo_sinal2 = None
            else:
                params2 = {'amplitude': 1, 'largura': 3, 't0': 0} if cat2 == "pulso" else {'amplitude': 0.8, 'frequencia': 0.5, 'fase': 0, 't0': 0}
                tipo_sinal2 = "triangular" if cat2 == "pulso" else None
            
            st.write("---")
            
            # Operação
            operacao = st.selectbox(
                "🔢 Operação:",
                ["soma", "subtracao", "multiplicacao", "divisao"],
                format_func=lambda x: {
                    "soma": "➕ Soma",
                    "subtracao": "➖ Subtração", 
                    "multiplicacao": "✖️ Multiplicação",
                    "divisao": "➗ Divisão"
                }[x]
            )
            
            if st.button("🎯 Executar Operação", type="primary"):
                try:
                    # Gerar sinais
                    sinal1, nome1 = gerar_sinal_universal(t, cat1, tipo_sinal1, params1)
                    sinal2, nome2 = gerar_sinal_universal(t, cat2, tipo_sinal2, params2)
                    
                    # Realizar operação
                    if operacao == "soma":
                        resultado = sinal1 + sinal2
                        simbolo = "+"
                        nome_op = "Soma"
                    elif operacao == "subtracao":
                        resultado = sinal1 - sinal2
                        simbolo = "-"
                        nome_op = "Subtração"
                    elif operacao == "multiplicacao":
                        resultado = sinal1 * sinal2
                        simbolo = "×"
                        nome_op = "Multiplicação"
                    else:  # divisao
                        sinal2_safe = np.where(np.abs(sinal2) < 1e-10, 1e-10, sinal2)
                        resultado = sinal1 / sinal2_safe
                        simbolo = "÷"
                        nome_op = "Divisão"
                    
                    # Armazenar resultados
                    st.session_state.operacao_resultado = {
                        'sinal1': sinal1,
                        'sinal2': sinal2, 
                        'resultado': resultado,
                        'nome1': nome1,
                        'nome2': nome2,
                        'operacao': nome_op,
                        'simbolo': simbolo
                    }
                    
                    st.success(f"✅ Operação executada: {nome1} {simbolo} {nome2}")
                    
                except Exception as e:
                    st.error(f"❌ Erro: {str(e)}")
        
        with col2:
            st.subheader("📊 Resultado da Operação")
            
            if 'operacao_resultado' in st.session_state:
                op = st.session_state.operacao_resultado
                
                fig = plotar_operacao_com_plotly(
                    t, op['sinal1'], op['sinal2'], op['resultado'],
                    op['nome1'], op['nome2'], op['operacao'], op['simbolo']
                )
                
                st.plotly_chart(fig, use_container_width=True)
                
                # Estatísticas do resultado
                st.subheader("📊 Estatísticas do Resultado")
                col_a, col_b, col_c, col_d = st.columns(4)
                with col_a:
                    st.metric("Máximo", f"{op['resultado'].max():.3f}")
                with col_b:
                    st.metric("Mínimo", f"{op['resultado'].min():.3f}")
                with col_c:
                    st.metric("Média", f"{op['resultado'].mean():.3f}")
                with col_d:
                    st.metric("RMS", f"{np.sqrt(np.mean(op['resultado']**2)):.3f}")
            else:
                st.info("👆 Configure e execute uma operação na coluna à esquerda")
    
    # Modo Exemplos
    else:  # modo == "🚀 Exemplos"
        st.header("🚀 Exemplos Predefinidos")
        
        exemplo_escolhido = st.selectbox(
            "Escolha um exemplo:",
            [
                "🔷 Sinais de Degrau",
                "📈 Sinais de Rampa", 
                "📉 Sinais Exponenciais",
                "⬜ Pulsos",
                "🌊 Sinais Senoidais",
                "🎭 Mix de Todos os Tipos",
                "🔢 Operações Interessantes"
            ]
        )
        
        if st.button("🎯 Executar Exemplo", type="primary"):
            if exemplo_escolhido == "🔷 Sinais de Degrau":
                sinais = {}
                sinal1, nome1 = gerar_sinal_universal(t, "degrau", "u(t)", {})
                sinal2, nome2 = gerar_sinal_universal(t, "degrau", "u(t-a)", {'a': 2})
                sinal3, nome3 = gerar_sinal_universal(t, "degrau", "u(a-t)", {'a': 2})
                
                sinais[nome1] = sinal1
                sinais[nome2] = sinal2
                sinais[nome3] = sinal3
                
                fig = plotar_com_plotly(t, sinais, "🔷 Exemplos de Sinais de Degrau")
                st.plotly_chart(fig, use_container_width=True)
                
            elif exemplo_escolhido == "📈 Sinais de Rampa":
                sinais = {}
                sinal1, nome1 = gerar_sinal_universal(t, "rampa", None, {'a': 0.5, 't0': 0})
                sinal2, nome2 = gerar_sinal_universal(t, "rampa", None, {'a': 1, 't0': 1})
                sinal3, nome3 = gerar_sinal_universal(t, "rampa", None, {'a': 2, 't0': -1})
                
                sinais[nome1] = sinal1
                sinais[nome2] = sinal2
                sinais[nome3] = sinal3
                
                fig = plotar_com_plotly(t, sinais, "📈 Exemplos de Sinais de Rampa")
                st.plotly_chart(fig, use_container_width=True)
                
            elif exemplo_escolhido == "📉 Sinais Exponenciais":
                sinais = {}
                sinal1, nome1 = gerar_sinal_universal(t, "exponencial", None, {'a': 1, 'alpha': 0.5, 't0': 0})
                sinal2, nome2 = gerar_sinal_universal(t, "exponencial", None, {'a': 1, 'alpha': 1, 't0': 0})
                sinal3, nome3 = gerar_sinal_universal(t, "exponencial", None, {'a': 2, 'alpha': 2, 't0': 0})
                
                sinais[nome1] = sinal1
                sinais[nome2] = sinal2
                sinais[nome3] = sinal3
                
                fig = plotar_com_plotly(t, sinais, "📉 Exemplos de Sinais Exponenciais")
                st.plotly_chart(fig, use_container_width=True)
                
            elif exemplo_escolhido == "⬜ Pulsos":
                sinais = {}
                sinal1, nome1 = gerar_sinal_universal(t, "pulso", "retangular", {'amplitude': 1, 'largura': 2, 't0': 0})
                sinal2, nome2 = gerar_sinal_universal(t, "pulso", "triangular", {'amplitude': 1, 'largura': 3, 't0': -1})
                sinal3, nome3 = gerar_sinal_universal(t, "pulso", "retangular", {'amplitude': 1.5, 'largura': 1, 't0': 2})
                
                sinais[nome1] = sinal1
                sinais[nome2] = sinal2
                sinais[nome3] = sinal3
                
                fig = plotar_com_plotly(t, sinais, "⬜ Exemplos de Pulsos")
                st.plotly_chart(fig, use_container_width=True)
                
            elif exemplo_escolhido == "🌊 Sinais Senoidais":
                sinais = {}
                sinal1, nome1 = gerar_sinal_universal(t, "senoidal", None, {'amplitude': 1, 'frequencia': 0.5, 'fase': 0, 't0': 0})
                sinal2, nome2 = gerar_sinal_universal(t, "senoidal", None, {'amplitude': 0.8, 'frequencia': 1, 'fase': np.pi/4, 't0': 0})
                sinal3, nome3 = gerar_sinal_universal(t, "senoidal", None, {'amplitude': 1.2, 'frequencia': 0.3, 'fase': np.pi/2, 't0': 0})
                
                sinais[nome1] = sinal1
                sinais[nome2] = sinal2
                sinais[nome3] = sinal3
                
                fig = plotar_com_plotly(t, sinais, "🌊 Exemplos de Sinais Senoidais")
                st.plotly_chart(fig, use_container_width=True)
                
            elif exemplo_escolhido == "🎭 Mix de Todos os Tipos":
                sinais = {}
                sinal1, nome1 = gerar_sinal_universal(t, "degrau", "u(t)", {})
                sinal2, nome2 = gerar_sinal_universal(t, "rampa", None, {'a': 0.3, 't0': 0})
                sinal3, nome3 = gerar_sinal_universal(t, "exponencial", None, {'a': 1, 'alpha': 1, 't0': 0})
                sinal4, nome4 = gerar_sinal_universal(t, "pulso", "retangular", {'amplitude': 1, 'largura': 2, 't0': 0})
                sinal5, nome5 = gerar_sinal_universal(t, "senoidal", None, {'amplitude': 0.5, 'frequencia': 0.5, 'fase': 0, 't0': 0})
                
                sinais["Degrau"] = sinal1
                sinais["Rampa"] = sinal2
                sinais["Exponencial"] = sinal3
                sinais["Pulso"] = sinal4
                sinais["Senoidal"] = sinal5
                
                fig = plotar_com_plotly(t, sinais, "🎭 Mix de Todos os Tipos de Sinais")
                st.plotly_chart(fig, use_container_width=True)
                
            else:  # Operações Interessantes
                col1, col2 = st.columns(2)
                
                with col1:
                    st.subheader("🔢 Rampa × Exponencial")
                    rampa, _ = gerar_sinal_universal(t, "rampa", None, {'a': 0.5, 't0': 0})
                    exp, _ = gerar_sinal_universal(t, "exponencial", None, {'a': 1, 'alpha': 0.5, 't0': 0})
                    resultado1 = rampa * exp
                    
                    fig1 = plotar_operacao_com_plotly(t, rampa, exp, resultado1, "Rampa", "Exponencial", "Multiplicação", "×")
                    st.plotly_chart(fig1, use_container_width=True)
                
                with col2:
                    st.subheader("🔢 Senoidal + Degrau")
                    sen, _ = gerar_sinal_universal(t, "senoidal", None, {'amplitude': 1, 'frequencia': 1, 'fase': 0, 't0': 0})
                    degrau, _ = gerar_sinal_universal(t, "degrau", "u(t-a)", {'a': 1})
                    resultado2 = sen + degrau
                    
                    fig2 = plotar_operacao_com_plotly(t, sen, degrau, resultado2, "Senoidal", "Degrau", "Soma", "+")
                    st.plotly_chart(fig2, use_container_width=True)

if __name__ == "__main__":
    main()
