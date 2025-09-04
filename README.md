# Chatbot de Análise Financeira com IA

Um chatbot inteligente que utiliza a API do ChatGPT para analisar demonstrativos financeiros, responder perguntas sobre gastos e gerar insights automáticos.

## 🚀 Funcionalidades

- **Chat Inteligente**: Conversa natural sobre questões financeiras
- **Análise de Demonstrativos**: Análise automática de dados financeiros em formato JSON
- **Perguntas sobre Gastos**: Respostas contextualizadas baseadas nos dados inseridos
- **Insights Automáticos**: Geração de insights e recomendações personalizadas
- **Gestão de Dados**: Adição e gerenciamento de dados financeiros
- **Análise Avançada**: Métricas, tendências e padrões detalhados
- **Interface Moderna**: Design responsivo e intuitivo

## 🛠️ Tecnologias Utilizadas

- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **IA**: OpenAI GPT-4 API
- **Banco de Dados**: SQLite
- **Análise de Dados**: Pandas, NumPy
- **Estilização**: CSS Grid, Flexbox, Font Awesome

## 📋 Pré-requisitos

- Python 3.11+
- Chave da API OpenAI
- Navegador web moderno

## 🔧 Instalação

1. **Clone ou extraia o projeto**:
   ```bash
   cd chatbot-financeiro
   ```

2. **Ative o ambiente virtual**:
   ```bash
   source venv/bin/activate  # Linux/Mac
   # ou
   venv\\Scripts\\activate  # Windows
   ```

3. **Instale as dependências**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure as variáveis de ambiente**:
   - As variáveis `OPENAI_API_KEY` e `OPENAI_API_BASE` já estão configuradas no ambiente

5. **Execute a aplicação**:
   ```bash
   python src/main.py
   ```

6. **Acesse no navegador**:
   ```
   http://localhost:5000
   ```

## 📖 Como Usar

### 1. Chat Básico
- Digite mensagens na caixa de chat
- O bot responderá com informações e orientações financeiras
- Mantenha conversas contextualizadas sobre finanças

### 2. Adicionar Dados Financeiros
- Clique em "Adicionar Dados"
- Preencha o formulário com:
  - Tipo (Receita, Despesa, Investimento, Ativo, Passivo)
  - Valor em reais
  - Descrição detalhada
  - Categoria (opcional)
  - Data

### 3. Analisar Demonstrativo
- Clique em "Analisar Demonstrativo"
- Insira dados financeiros em formato JSON:
  ```json
  {
    "receitas": 100000,
    "despesas": 80000,
    "lucro_liquido": 20000,
    "ativos": 500000,
    "passivos": 300000
  }
  ```
- Receba análise detalhada com métricas e recomendações

### 4. Fazer Perguntas sobre Gastos
- Clique em "Perguntar sobre Gastos"
- Digite perguntas como:
  - "Qual categoria teve maior gasto este mês?"
  - "Como está meu fluxo de caixa?"
  - "Onde posso economizar?"

### 5. Gerar Insights Automáticos
- Clique em "Gerar Insights"
- Receba análise automática dos seus dados com:
  - Padrões identificados
  - Tendências temporais
  - Alertas importantes
  - Recomendações personalizadas

## 🔌 API Endpoints

### Chat
- `POST /api/chat` - Enviar mensagem para o chatbot

### Análise Financeira
- `POST /api/analyze-financial-statement` - Analisar demonstrativo
- `POST /api/ask-expense-question` - Fazer pergunta sobre gastos
- `POST /api/generate-insights` - Gerar insights automáticos

### Dados Financeiros
- `POST /api/add-financial-data` - Adicionar dados financeiros
- `GET /api/financial-data/<session_id>` - Buscar dados da sessão
- `GET /api/advanced-analysis/<session_id>` - Análise avançada
- `GET /api/export-data/<session_id>` - Exportar dados da sessão

### Histórico
- `GET /api/conversation-history/<session_id>` - Histórico de conversas

## 📊 Estrutura do Projeto

```
chatbot-financeiro/
├── src/
│   ├── models/
│   │   ├── user.py              # Modelo de usuário
│   │   └── chatbot.py           # Modelos do chatbot
│   ├── routes/
│   │   ├── user.py              # Rotas de usuário
│   │   └── chatbot.py           # Rotas do chatbot
│   ├── services/
│   │   ├── chatgpt_service.py   # Integração ChatGPT
│   │   └── financial_analyzer.py # Análise financeira
│   ├── static/
│   │   ├── index.html           # Interface principal
│   │   ├── styles.css           # Estilos CSS
│   │   └── script.js            # JavaScript
│   ├── database/
│   │   └── app.db               # Banco SQLite
│   └── main.py                  # Aplicação principal
├── venv/                        # Ambiente virtual
├── requirements.txt             # Dependências
└── README.md                    # Documentação
```

## 🎨 Recursos da Interface

- **Design Responsivo**: Funciona em desktop e mobile
- **Tema Moderno**: Gradientes e efeitos visuais
- **Animações Suaves**: Transições e hover effects
- **Notificações**: Feedback visual para ações
- **Modais Interativos**: Formulários organizados
- **Chat em Tempo Real**: Interface de conversa fluida

## 🔒 Segurança

- Validação de dados no frontend e backend
- Sanitização de entradas JSON
- Tratamento de erros robusto
- Sessões isoladas por usuário
- CORS configurado adequadamente

## 📈 Análises Disponíveis

### Métricas Básicas
- Total de receitas e despesas
- Patrimônio líquido
- Índice de gastos
- Médias e contadores

### Análise por Categoria
- Distribuição de gastos
- Principais categorias
- Percentuais de participação

### Tendências Temporais
- Análise mensal
- Taxas de crescimento
- Padrões sazonais

### Alertas Inteligentes
- Gastos excessivos
- Patrimônio negativo
- Concentração de riscos

## 🤖 Integração com IA

O sistema utiliza GPT-4 para:
- Análise contextual de dados financeiros
- Geração de insights personalizados
- Respostas em linguagem natural
- Recomendações estratégicas
- Interpretação de padrões complexos

## 🚀 Deployment

Para deploy em produção:

1. Configure variáveis de ambiente adequadas
2. Use um servidor WSGI (Gunicorn, uWSGI)
3. Configure proxy reverso (Nginx)
4. Implemente HTTPS
5. Configure backup do banco de dados

## 📝 Licença

Este projeto foi criado como exemplo educacional e pode ser modificado conforme necessário.

## 🆘 Suporte

Para dúvidas ou problemas:
1. Verifique os logs da aplicação
2. Confirme as configurações da API
3. Teste a conectividade de rede
4. Valide o formato dos dados de entrada

## 🔄 Atualizações Futuras

Possíveis melhorias:
- Integração com bancos reais via API
- Gráficos e visualizações interativas
- Relatórios em PDF
- Notificações por email
- Análise preditiva avançada
- Suporte a múltiplas moedas

## 👩🏻‍💻 Criado por:
- Luciana Sena 
- Em 2025