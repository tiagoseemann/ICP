#!/bin/bash
# Script para executar o Frontend Interativo do Gerador de Sinais

echo "🚀 Iniciando Frontend Interativo do Gerador Universal de Sinais..."
echo "📍 O aplicativo será aberto no seu navegador padrão"
echo "🔗 URL local: http://localhost:8501"
echo ""
echo "💡 Para parar o servidor, pressione Ctrl+C"
echo ""

# Executar o Streamlit
/Users/tiagoseemann/Projetos/ICP/.venv/bin/python -m streamlit run /Users/tiagoseemann/Projetos/ICP/frontend_app.py --server.port 8501 --server.headless false
