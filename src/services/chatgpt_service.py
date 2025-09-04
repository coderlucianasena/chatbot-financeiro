import os
import openai
import json
from typing import Dict, List, Any

class ChatGPTService:
    def __init__(self):
        self.client = openai.OpenAI(
            api_key=os.getenv('OPENAI_API_KEY'),
            base_url=os.getenv('OPENAI_API_BASE')
        )
        
    def analyze_financial_statement(self, financial_data: Dict[str, Any]) -> str:
        """
        Analisa demonstrativos financeiros usando ChatGPT
        """
        prompt = f"""
        Como especialista em análise financeira, analise os seguintes dados financeiros:
        
        {json.dumps(financial_data, indent=2, ensure_ascii=False)}
        
        Forneça uma análise detalhada incluindo:
        1. Resumo da situação financeira
        2. Principais indicadores e métricas
        3. Pontos de atenção e riscos
        4. Recomendações para melhoria
        5. Insights automáticos baseados nos dados
        
        Responda em português brasileiro de forma clara e profissional.
        """
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "Você é um especialista em análise financeira com vasta experiência em demonstrativos financeiros, fluxo de caixa e planejamento financeiro."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=1500,
                temperature=0.7
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Erro ao processar análise: {str(e)}"
    
    def answer_expense_question(self, question: str, financial_context: List[Dict]) -> str:
        """
        Responde perguntas sobre gastos baseado no contexto financeiro
        """
        context_str = json.dumps(financial_context, indent=2, ensure_ascii=False)
        
        prompt = f"""
        Baseado nos seguintes dados financeiros:
        
        {context_str}
        
        Responda à seguinte pergunta sobre gastos: {question}
        
        Forneça uma resposta detalhada e específica baseada nos dados disponíveis.
        Se não houver dados suficientes, explique quais informações seriam necessárias.
        
        Responda em português brasileiro de forma clara e objetiva.
        """
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "Você é um consultor financeiro especializado em análise de gastos e orçamento pessoal/empresarial."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=1000,
                temperature=0.7
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Erro ao processar pergunta: {str(e)}"
    
    def generate_financial_insights(self, financial_data: List[Dict]) -> str:
        """
        Gera insights automáticos baseados nos dados financeiros
        """
        data_str = json.dumps(financial_data, indent=2, ensure_ascii=False)
        
        prompt = f"""
        Analise os seguintes dados financeiros e gere insights automáticos:
        
        {data_str}
        
        Gere insights sobre:
        1. Padrões de gastos identificados
        2. Tendências temporais
        3. Categorias com maior impacto
        4. Oportunidades de economia
        5. Alertas e recomendações
        6. Projeções baseadas nos dados históricos
        
        Seja específico e use os dados para fundamentar cada insight.
        Responda em português brasileiro de forma clara e acionável.
        """
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "Você é um analista financeiro especializado em identificar padrões e gerar insights acionáveis a partir de dados financeiros."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=1200,
                temperature=0.8
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Erro ao gerar insights: {str(e)}"
    
    def chat_response(self, message: str, conversation_history: List[Dict] = None) -> str:
        """
        Resposta geral do chatbot para conversas
        """
        messages = [
            {"role": "system", "content": "Você é um assistente financeiro inteligente. Ajude os usuários com questões financeiras, análises e planejamento. Seja sempre profissional, claro e útil. Responda em português brasileiro."}
        ]
        
        # Adiciona histórico da conversa se disponível
        if conversation_history:
            for conv in conversation_history[-5:]:  # Últimas 5 mensagens
                messages.append({"role": "user", "content": conv.get("user_message", "")})
                messages.append({"role": "assistant", "content": conv.get("bot_response", "")})
        
        messages.append({"role": "user", "content": message})
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=messages,
                max_tokens=800,
                temperature=0.7
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Desculpe, ocorreu um erro ao processar sua mensagem: {str(e)}"

