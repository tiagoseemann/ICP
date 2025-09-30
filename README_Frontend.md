# 🎯 Gerador Universal de Sinais - Frontend Interativo

## 📋 Descrição

Um aplicativo web interativo para gerar, visualizar e manipular diferentes tipos de sinais matemáticos, incluindo:

- 🔷 **Degrau**: u(t), u(t-a), u(a-t)
- 📈 **Rampa**: r(t) = a⋅(t-t₀)⋅u(t-t₀)
- 📉 **Exponencial**: a⋅e^(-α(t-t₀))⋅u(t-t₀)
- ⬜ **Pulso**: Retangular e Triangular
- 🌊 **Senoidal**: a⋅sin(2πf(t-t₀)+φ)⋅u(t-t₀)

## 🚀 Como Executar

### Método 1: Script Automático
```bash
./executar_frontend.sh
```

### Método 2: Manual
```bash
/Users/tiagoseemann/Projetos/ICP/.venv/bin/python -m streamlit run frontend_app.py
```

## 🎯 Funcionalidades

### 📊 Sinal Individual
- Configure qualquer tipo de sinal com parâmetros personalizáveis
- Visualização interativa em tempo real
- Estatísticas detalhadas (máximo, mínimo, média, RMS)

### 📈 Múltiplos Sinais
- Compare até 10 sinais diferentes no mesmo gráfico
- Adicione e remova sinais dinamicamente
- Tabela de estatísticas comparativas
- Cores automáticas para diferenciação

### 🔢 Operações Entre Sinais
- Soma (sinal1 + sinal2)
- Subtração (sinal1 - sinal2)
- Multiplicação (sinal1 × sinal2)
- Divisão (sinal1 ÷ sinal2)
- Visualização em subplots com comparação

### 🚀 Exemplos Predefinidos
- Exemplos por categoria de sinal
- Mix de todos os tipos
- Operações matemáticas interessantes
- Demonstrações educativas

## 🎨 Interface

### Configurações Globais (Sidebar)
- **Intervalo de Tempo**: Defina t_min e t_max
- **Resolução**: Número de pontos (100 a 5000)
- **Modo de Operação**: Escolha entre os 4 modos

### Visualização Interativa
- **Zoom**: Clique e arraste para dar zoom
- **Pan**: Segure Shift e arraste para mover
- **Hover**: Passe o mouse para ver valores exatos
- **Reset**: Duplo clique para resetar zoom

## 📱 Recursos da Interface

### ⚙️ Controles Dinâmicos
- Parâmetros se adaptam ao tipo de sinal escolhido
- Validação de entrada em tempo real
- Feedback visual para operações

### 📊 Estatísticas Automáticas
- Cálculo automático de métricas
- Comparação entre múltiplos sinais
- Valores RMS para análise de energia

### 🎨 Design Responsivo
- Layout adaptável a diferentes tamanhos de tela
- Sidebar colapsável
- Organização em colunas otimizada

## 🔧 Parâmetros por Tipo de Sinal

### 🔷 Degrau
- **u(t)**: Sem parâmetros
- **u(t-a)**: `a` = deslocamento horizontal
- **u(a-t)**: `a` = ponto de inversão

### 📈 Rampa
- **a**: Inclinação da rampa
- **t₀**: Deslocamento horizontal

### 📉 Exponencial
- **a**: Amplitude inicial
- **α**: Constante de decaimento
- **t₀**: Deslocamento horizontal

### ⬜ Pulso
- **Amplitude**: Altura do pulso
- **Largura**: Duração do pulso
- **t₀**: Posição inicial

### 🌊 Senoidal
- **Amplitude**: Amplitude da onda
- **Frequência**: Frequência em Hz
- **Fase**: Deslocamento de fase em radianos
- **t₀**: Deslocamento horizontal

## 💡 Dicas de Uso

1. **Ajuste o Intervalo**: Configure t_min e t_max adequadamente para ver seu sinal
2. **Use a Resolução**: Mais pontos = gráficos mais suaves (mas mais lento)
3. **Experimente Operações**: Combine diferentes tipos de sinais
4. **Explore Exemplos**: Use os exemplos predefinidos para aprender
5. **Salve Configurações**: Use o estado da sessão para manter seus sinais

## 🐛 Troubleshooting

### Problema: Sinal não aparece
- **Solução**: Verifique se o sinal está dentro do intervalo de tempo configurado

### Problema: Gráfico muito lento
- **Solução**: Reduza o número de pontos nas configurações globais

### Problema: Operação resulta em erro
- **Solução**: Evite divisão por zero ou parâmetros inválidos

## 📚 Exemplos Educativos

### Exemplo 1: Rampa Deslocada
- Configure uma rampa com `a=1, t₀=2`
- Observe como o sinal inicia em t=2

### Exemplo 2: Senoidal Amortecida
- Use multiplicação entre senoidal e exponencial
- Resultado: oscilação com amplitude decrescente

### Exemplo 3: Pulso Triangular
- Configure pulso triangular com diferentes larguras
- Compare com pulso retangular da mesma largura

## 🔄 Atualizações Futuras

- [ ] Exportação de gráficos em alta resolução
- [ ] Salvamento de configurações de sessão
- [ ] Mais tipos de sinais (square wave, sawtooth)
- [ ] Análise de Fourier integrada
- [ ] Comparação de espectros

---

**Desenvolvido com ❤️ usando Streamlit e Plotly**
