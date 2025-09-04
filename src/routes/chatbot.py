from flask import Blueprint, request, jsonify
from src.models.chatbot import db, Conversation, FinancialData
from src.services.chatgpt_service import ChatGPTService
import uuid
import json
from datetime import datetime

chatbot_bp = Blueprint('chatbot', __name__)
chatgpt_service = ChatGPTService()

@chatbot_bp.route('/chat', methods=['POST'])
def chat():
    """
    Endpoint principal para conversas com o chatbot
    """
    try:
        data = request.get_json()
        message = data.get('message', '')
        session_id = data.get('session_id', str(uuid.uuid4()))
        
        if not message:
            return jsonify({'error': 'Mensagem é obrigatória'}), 400
        
        # Busca histórico da conversa
        conversation_history = Conversation.query.filter_by(session_id=session_id).order_by(Conversation.timestamp.desc()).limit(5).all()
        history_list = [conv.to_dict() for conv in conversation_history]
        
        # Gera resposta usando ChatGPT
        bot_response = chatgpt_service.chat_response(message, history_list)
        
        # Salva a conversa no banco
        conversation = Conversation(
            session_id=session_id,
            user_message=message,
            bot_response=bot_response
        )
        db.session.add(conversation)
        db.session.commit()
        
        return jsonify({
            'response': bot_response,
            'session_id': session_id,
            'timestamp': datetime.utcnow().isoformat()
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@chatbot_bp.route('/analyze-financial-statement', methods=['POST'])
def analyze_financial_statement():
    """
    Analisa demonstrativos financeiros
    """
    try:
        data = request.get_json()
        financial_data = data.get('financial_data', {})
        session_id = data.get('session_id', str(uuid.uuid4()))
        
        if not financial_data:
            return jsonify({'error': 'Dados financeiros são obrigatórios'}), 400
        
        # Gera análise usando ChatGPT
        analysis = chatgpt_service.analyze_financial_statement(financial_data)
        
        # Salva a análise como conversa
        conversation = Conversation(
            session_id=session_id,
            user_message=f"Análise de demonstrativo financeiro: {json.dumps(financial_data, ensure_ascii=False)}",
            bot_response=analysis
        )
        db.session.add(conversation)
        db.session.commit()
        
        return jsonify({
            'analysis': analysis,
            'session_id': session_id,
            'timestamp': datetime.utcnow().isoformat()
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@chatbot_bp.route('/ask-expense-question', methods=['POST'])
def ask_expense_question():
    """
    Responde perguntas sobre gastos
    """
    try:
        data = request.get_json()
        question = data.get('question', '')
        session_id = data.get('session_id', str(uuid.uuid4()))
        
        if not question:
            return jsonify({'error': 'Pergunta é obrigatória'}), 400
        
        # Busca dados financeiros da sessão
        financial_data = FinancialData.query.filter_by(session_id=session_id).all()
        financial_context = [fd.to_dict() for fd in financial_data]
        
        # Gera resposta usando ChatGPT
        answer = chatgpt_service.answer_expense_question(question, financial_context)
        
        # Salva a conversa
        conversation = Conversation(
            session_id=session_id,
            user_message=question,
            bot_response=answer
        )
        db.session.add(conversation)
        db.session.commit()
        
        return jsonify({
            'answer': answer,
            'session_id': session_id,
            'timestamp': datetime.utcnow().isoformat()
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@chatbot_bp.route('/generate-insights', methods=['POST'])
def generate_insights():
    """
    Gera insights automáticos baseados nos dados financeiros
    """
    try:
        data = request.get_json()
        session_id = data.get('session_id', str(uuid.uuid4()))
        
        # Busca dados financeiros da sessão
        financial_data = FinancialData.query.filter_by(session_id=session_id).all()
        
        if not financial_data:
            return jsonify({'error': 'Nenhum dado financeiro encontrado para esta sessão'}), 400
        
        financial_list = [fd.to_dict() for fd in financial_data]
        
        # Gera insights usando ChatGPT
        insights = chatgpt_service.generate_financial_insights(financial_list)
        
        # Salva como conversa
        conversation = Conversation(
            session_id=session_id,
            user_message="Gerar insights automáticos dos dados financeiros",
            bot_response=insights
        )
        db.session.add(conversation)
        db.session.commit()
        
        return jsonify({
            'insights': insights,
            'session_id': session_id,
            'timestamp': datetime.utcnow().isoformat()
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@chatbot_bp.route('/add-financial-data', methods=['POST'])
def add_financial_data():
    """
    Adiciona dados financeiros para análise
    """
    try:
        data = request.get_json()
        session_id = data.get('session_id', str(uuid.uuid4()))
        
        required_fields = ['data_type', 'description', 'amount', 'date']
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'Campo {field} é obrigatório'}), 400
        
        # Converte a data
        date_obj = datetime.strptime(data['date'], '%Y-%m-%d').date()
        
        financial_data = FinancialData(
            session_id=session_id,
            data_type=data['data_type'],
            description=data['description'],
            amount=float(data['amount']),
            category=data.get('category'),
            date=date_obj,
            metadata_json=json.dumps(data.get('metadata', {}))
        )
        
        db.session.add(financial_data)
        db.session.commit()
        
        return jsonify({
            'message': 'Dados financeiros adicionados com sucesso',
            'data': financial_data.to_dict()
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@chatbot_bp.route('/financial-data/<session_id>', methods=['GET'])
def get_financial_data(session_id):
    """
    Busca dados financeiros de uma sessão
    """
    try:
        financial_data = FinancialData.query.filter_by(session_id=session_id).all()
        return jsonify({
            'data': [fd.to_dict() for fd in financial_data]
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@chatbot_bp.route('/conversation-history/<session_id>', methods=['GET'])
def get_conversation_history(session_id):
    """
    Busca histórico de conversas de uma sessão
    """
    try:
        conversations = Conversation.query.filter_by(session_id=session_id).order_by(Conversation.timestamp.asc()).all()
        return jsonify({
            'conversations': [conv.to_dict() for conv in conversations]
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500



@chatbot_bp.route('/advanced-analysis/<session_id>', methods=['GET'])
def get_advanced_analysis(session_id):
    """
    Gera análise financeira avançada usando dados da sessão
    """
    try:
        from src.services.financial_analyzer import FinancialAnalyzer
        
        # Busca dados financeiros da sessão
        financial_data = FinancialData.query.filter_by(session_id=session_id).all()
        
        if not financial_data:
            return jsonify({'error': 'Nenhum dado financeiro encontrado para esta sessão'}), 400
        
        # Converter para lista de dicionários
        financial_records = [fd.to_dict() for fd in financial_data]
        
        # Criar analisador e processar dados
        analyzer = FinancialAnalyzer()
        analyzer.load_data_from_records(financial_records)
        
        # Gerar análise completa
        analysis = analyzer.get_comprehensive_analysis()
        
        return jsonify({
            'analysis': analysis,
            'session_id': session_id,
            'timestamp': datetime.utcnow().isoformat()
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@chatbot_bp.route('/export-data/<session_id>', methods=['GET'])
def export_session_data(session_id):
    """
    Exporta dados da sessão em formato JSON
    """
    try:
        # Buscar dados financeiros
        financial_data = FinancialData.query.filter_by(session_id=session_id).all()
        
        # Buscar histórico de conversas
        conversations = Conversation.query.filter_by(session_id=session_id).order_by(Conversation.timestamp.asc()).all()
        
        export_data = {
            'session_id': session_id,
            'export_timestamp': datetime.utcnow().isoformat(),
            'financial_data': [fd.to_dict() for fd in financial_data],
            'conversations': [conv.to_dict() for conv in conversations],
            'summary': {
                'total_financial_records': len(financial_data),
                'total_conversations': len(conversations)
            }
        }
        
        return jsonify(export_data)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

