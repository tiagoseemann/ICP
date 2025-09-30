#!/usr/bin/env python3
"""
Demonstração do Frontend Interativo
Este arquivo mostra as principais funcionalidades disponíveis
"""

import webbrowser
import time
import subprocess
import sys
import os

def mostrar_introducao():
    """
    Mostra introdução ao frontend interativo
    """
    print("="*80)
    print("🎯 FRONTEND INTERATIVO - GERADOR UNIVERSAL DE SINAIS")
    print("="*80)
    print()
    print("📚 O frontend oferece uma interface web completa com:")
    print()
    print("🔷 RECURSOS PRINCIPAIS:")
    print("   📊 Sinal Individual - Configure qualquer sinal com parâmetros interativos")
    print("   📈 Múltiplos Sinais - Compare até 10 sinais diferentes")
    print("   🔢 Operações - Execute operações matemáticas entre sinais")
    print("   🚀 Exemplos - Explore demonstrações predefinidas")
    print()
    print("🎨 INTERFACE INTERATIVA:")
    print("   • Gráficos Plotly interativos (zoom, pan, hover)")
    print("   • Configuração de parâmetros em tempo real")
    print("   • Visualização integrada (sem janelas separadas)")
    print("   • Estatísticas automáticas dos sinais")
    print()
    print("📊 TIPOS DE SINAIS SUPORTADOS:")
    print("   🔷 Degrau: u(t), u(t-a), u(a-t)")
    print("   📈 Rampa: r(t) = a⋅(t-t₀)⋅u(t-t₀)")
    print("   📉 Exponencial: a⋅e^(-α(t-t₀))⋅u(t-t₀)")
    print("   ⬜ Pulso: Retangular e Triangular")
    print("   🌊 Senoidal: a⋅sin(2πf(t-t₀)+φ)⋅u(t-t₀)")
    print()

def verificar_frontend_rodando():
    """
    Verifica se o frontend já está rodando
    """
    try:
        import requests
        response = requests.get("http://localhost:8501", timeout=2)
        return response.status_code == 200
    except:
        return False

def executar_frontend():
    """
    Executa o frontend se não estiver rodando
    """
    if not verificar_frontend_rodando():
        print("🚀 Iniciando o frontend...")
        
        # Executar o frontend em background
        venv_python = "/Users/tiagoseemann/Projetos/ICP/.venv/bin/python"
        app_path = "/Users/tiagoseemann/Projetos/ICP/frontend_app.py"
        
        cmd = [venv_python, "-m", "streamlit", "run", app_path, "--server.port", "8501"]
        
        process = subprocess.Popen(cmd, 
                                 stdout=subprocess.PIPE, 
                                 stderr=subprocess.PIPE,
                                 text=True)
        
        print("⏳ Aguardando o frontend inicializar...")
        
        # Aguardar o frontend ficar disponível
        for i in range(30):  # Tentar por 30 segundos
            time.sleep(1)
            if verificar_frontend_rodando():
                print("✅ Frontend iniciado com sucesso!")
                return process
            print(f"   Tentativa {i+1}/30...")
        
        print("❌ Timeout ao iniciar o frontend")
        return None
    else:
        print("✅ Frontend já está rodando!")
        return None

def abrir_navegador():
    """
    Abre o navegador na URL do frontend
    """
    url = "http://localhost:8501"
    print(f"🌐 Abrindo navegador em: {url}")
    
    try:
        webbrowser.open(url)
        print("✅ Navegador aberto com sucesso!")
    except Exception as e:
        print(f"❌ Erro ao abrir navegador: {e}")
        print(f"📱 Acesse manualmente: {url}")

def mostrar_guia_uso():
    """
    Mostra guia de uso do frontend
    """
    print("\n" + "="*60)
    print("📖 GUIA DE USO DO FRONTEND")
    print("="*60)
    print()
    print("🎯 PASSOS PARA USAR:")
    print()
    print("1. 📊 SINAL INDIVIDUAL:")
    print("   • Escolha 'Sinal Individual' no sidebar")
    print("   • Selecione a categoria (degrau, rampa, etc.)")
    print("   • Configure os parâmetros")
    print("   • Clique em 'Gerar Sinal'")
    print("   • Veja o gráfico interativo à direita")
    print()
    print("2. 📈 MÚLTIPLOS SINAIS:")
    print("   • Escolha 'Múltiplos Sinais'")
    print("   • Adicione sinais um por um")
    print("   • Veja a comparação no gráfico")
    print("   • Use a tabela de estatísticas")
    print()
    print("3. 🔢 OPERAÇÕES:")
    print("   • Escolha 'Operações'")
    print("   • Configure dois sinais")
    print("   • Escolha a operação (soma, multiplicação, etc.)")
    print("   • Veja o resultado em subplots")
    print()
    print("4. 🚀 EXEMPLOS:")
    print("   • Escolha 'Exemplos'")
    print("   • Selecione um exemplo predefinido")
    print("   • Clique em 'Executar Exemplo'")
    print()
    print("💡 DICAS:")
    print("   • Ajuste o intervalo de tempo no sidebar")
    print("   • Use o zoom interativo nos gráficos")
    print("   • Passe o mouse sobre os gráficos para valores exatos")
    print("   • Experimente diferentes combinações!")

def main():
    """
    Função principal da demonstração
    """
    mostrar_introducao()
    
    resposta = input("🚀 Deseja iniciar o frontend interativo? (s/n): ").lower().strip()
    
    if resposta in ['s', 'sim', 'y', 'yes']:
        process = executar_frontend()
        
        time.sleep(2)  # Dar tempo para o frontend inicializar
        
        abrir_navegador()
        
        mostrar_guia_uso()
        
        print("\n" + "="*60)
        print("🎉 FRONTEND ATIVO!")
        print("="*60)
        print("📱 URL: http://localhost:8501")
        print("🛑 Para parar o frontend, feche esta janela ou pressione Ctrl+C")
        print("📖 Consulte o README_Frontend.md para mais informações")
        print()
        
        if process:
            try:
                print("⏳ Pressione Ctrl+C para parar o servidor...")
                process.wait()
            except KeyboardInterrupt:
                print("\n🛑 Parando o frontend...")
                process.terminate()
                process.wait()
                print("✅ Frontend parado com sucesso!")
    else:
        print("👋 Ok, o frontend não foi iniciado.")
        print("💡 Você pode iniciar manualmente executando:")
        print("   ./executar_frontend.sh")
        print("   OU")
        print(f"   {sys.executable} -m streamlit run frontend_app.py")

if __name__ == "__main__":
    main()
