// Variáveis globais
let currentSessionId = null;
const API_BASE_URL = '/api';

// Inicialização
document.addEventListener('DOMContentLoaded', function() {
    initializeSession();
    setupEventListeners();
});

// Configuração de event listeners
function setupEventListeners() {
    // Fechar modais clicando fora
    window.addEventListener('click', function(event) {
        const modals = document.querySelectorAll('.modal');
        modals.forEach(modal => {
            if (event.target === modal) {
                modal.style.display = 'none';
            }
        });
    });
    
    // Definir data atual no formulário de dados
    const today = new Date().toISOString().split('T')[0];
    document.getElementById('data-date').value = today;
}

// Gerenciamento de sessão
function initializeSession() {
    currentSessionId = generateSessionId();
    updateSessionDisplay();
}

function generateSessionId() {
    return 'session_' + Date.now() + '_' + Math.random().toString(36).substr(2, 9);
}

function updateSessionDisplay() {
    const sessionDisplay = document.getElementById('session-id');
    sessionDisplay.textContent = currentSessionId;
}

function newSession() {
    initializeSession();
    clearChat();
    showNotification('Nova sessão iniciada!', 'success');
}

// Funções de chat
function handleKeyPress(event) {
    if (event.key === 'Enter') {
        sendMessage();
    }
}

async function sendMessage() {
    const messageInput = document.getElementById('message-input');
    const message = messageInput.value.trim();
    
    if (!message) return;
    
    // Adicionar mensagem do usuário ao chat
    addMessageToChat(message, 'user');
    messageInput.value = '';
    
    // Mostrar loading
    showLoading();
    
    try {
        const response = await fetch(`${API_BASE_URL}/chat`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                message: message,
                session_id: currentSessionId
            })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            // Adicionar resposta do bot ao chat
            addMessageToChat(data.response, 'bot');
            currentSessionId = data.session_id;
            updateSessionDisplay();
        } else {
            throw new Error(data.error || 'Erro ao enviar mensagem');
        }
    } catch (error) {
        console.error('Erro:', error);
        addMessageToChat('Desculpe, ocorreu um erro ao processar sua mensagem. Tente novamente.', 'bot');
        showNotification('Erro ao enviar mensagem', 'error');
    } finally {
        hideLoading();
    }
}

function addMessageToChat(message, sender) {
    const chatMessages = document.getElementById('chat-messages');
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${sender}-message`;
    
    const avatar = document.createElement('div');
    avatar.className = 'message-avatar';
    avatar.innerHTML = sender === 'bot' ? '<i class="fas fa-robot"></i>' : '<i class="fas fa-user"></i>';
    
    const content = document.createElement('div');
    content.className = 'message-content';
    
    const text = document.createElement('p');
    text.textContent = message;
    
    const time = document.createElement('span');
    time.className = 'message-time';
    time.textContent = new Date().toLocaleTimeString('pt-BR', { 
        hour: '2-digit', 
        minute: '2-digit' 
    });
    
    content.appendChild(text);
    content.appendChild(time);
    messageDiv.appendChild(avatar);
    messageDiv.appendChild(content);
    
    chatMessages.appendChild(messageDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

function clearChat() {
    const chatMessages = document.getElementById('chat-messages');
    chatMessages.innerHTML = `
        <div class="message bot-message">
            <div class="message-avatar">
                <i class="fas fa-robot"></i>
            </div>
            <div class="message-content">
                <p>Olá! Sou o FinanceBot, seu assistente de análise financeira com IA. Como posso ajudá-lo hoje?</p>
                <span class="message-time">Agora</span>
            </div>
        </div>
    `;
}

// Funções dos modais
function showModal(modalId) {
    document.getElementById(modalId).style.display = 'block';
}

function closeModal(modalId) {
    document.getElementById(modalId).style.display = 'none';
}

function showAnalysisForm() {
    showModal('analysis-modal');
}

function showExpenseForm() {
    showModal('expense-modal');
}

function showDataForm() {
    showModal('data-modal');
}

// Análise de demonstrativo financeiro
async function analyzeFinancialStatement() {
    const financialDataText = document.getElementById('financial-data').value.trim();
    
    if (!financialDataText) {
        showNotification('Por favor, insira os dados financeiros', 'error');
        return;
    }
    
    let financialData;
    try {
        financialData = JSON.parse(financialDataText);
    } catch (error) {
        showNotification('Formato JSON inválido. Verifique os dados inseridos.', 'error');
        return;
    }
    
    showLoading();
    closeModal('analysis-modal');
    
    try {
        const response = await fetch(`${API_BASE_URL}/analyze-financial-statement`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                financial_data: financialData,
                session_id: currentSessionId
            })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            addMessageToChat('Análise de demonstrativo financeiro solicitada', 'user');
            addMessageToChat(data.analysis, 'bot');
            currentSessionId = data.session_id;
            updateSessionDisplay();
            
            // Limpar formulário
            document.getElementById('financial-data').value = '';
        } else {
            throw new Error(data.error || 'Erro ao analisar demonstrativo');
        }
    } catch (error) {
        console.error('Erro:', error);
        showNotification('Erro ao analisar demonstrativo financeiro', 'error');
    } finally {
        hideLoading();
    }
}

// Pergunta sobre gastos
async function askExpenseQuestion() {
    const question = document.getElementById('expense-question').value.trim();
    
    if (!question) {
        showNotification('Por favor, digite sua pergunta', 'error');
        return;
    }
    
    showLoading();
    closeModal('expense-modal');
    
    try {
        const response = await fetch(`${API_BASE_URL}/ask-expense-question`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                question: question,
                session_id: currentSessionId
            })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            addMessageToChat(question, 'user');
            addMessageToChat(data.answer, 'bot');
            currentSessionId = data.session_id;
            updateSessionDisplay();
            
            // Limpar formulário
            document.getElementById('expense-question').value = '';
        } else {
            throw new Error(data.error || 'Erro ao processar pergunta');
        }
    } catch (error) {
        console.error('Erro:', error);
        showNotification('Erro ao processar pergunta sobre gastos', 'error');
    } finally {
        hideLoading();
    }
}

// Gerar insights automáticos
async function generateInsights() {
    showLoading();
    
    try {
        const response = await fetch(`${API_BASE_URL}/generate-insights`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                session_id: currentSessionId
            })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            addMessageToChat('Gerar insights automáticos dos dados financeiros', 'user');
            addMessageToChat(data.insights, 'bot');
            currentSessionId = data.session_id;
            updateSessionDisplay();
        } else {
            throw new Error(data.error || 'Erro ao gerar insights');
        }
    } catch (error) {
        console.error('Erro:', error);
        if (error.message.includes('Nenhum dado financeiro')) {
            showNotification('Adicione alguns dados financeiros primeiro para gerar insights', 'warning');
        } else {
            showNotification('Erro ao gerar insights automáticos', 'error');
        }
    } finally {
        hideLoading();
    }
}

// Adicionar dados financeiros
async function addFinancialData() {
    const dataType = document.getElementById('data-type').value;
    const amount = document.getElementById('data-amount').value;
    const description = document.getElementById('data-description').value.trim();
    const category = document.getElementById('data-category').value.trim();
    const date = document.getElementById('data-date').value;
    
    if (!amount || !description || !date) {
        showNotification('Por favor, preencha todos os campos obrigatórios', 'error');
        return;
    }
    
    if (parseFloat(amount) <= 0) {
        showNotification('O valor deve ser maior que zero', 'error');
        return;
    }
    
    showLoading();
    closeModal('data-modal');
    
    try {
        const response = await fetch(`${API_BASE_URL}/add-financial-data`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                session_id: currentSessionId,
                data_type: dataType,
                description: description,
                amount: parseFloat(amount),
                category: category || null,
                date: date
            })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            const typeLabels = {
                'income': 'Receita',
                'expense': 'Despesa',
                'investment': 'Investimento',
                'asset': 'Ativo',
                'liability': 'Passivo'
            };
            
            const message = `${typeLabels[dataType]} adicionada: ${description} - R$ ${parseFloat(amount).toLocaleString('pt-BR', {minimumFractionDigits: 2})}`;
            addMessageToChat(message, 'user');
            addMessageToChat('Dados financeiros adicionados com sucesso! Agora você pode gerar insights ou fazer perguntas sobre seus dados.', 'bot');
            
            // Limpar formulário
            document.getElementById('data-amount').value = '';
            document.getElementById('data-description').value = '';
            document.getElementById('data-category').value = '';
            
            showNotification('Dados adicionados com sucesso!', 'success');
        } else {
            throw new Error(data.error || 'Erro ao adicionar dados');
        }
    } catch (error) {
        console.error('Erro:', error);
        showNotification('Erro ao adicionar dados financeiros', 'error');
    } finally {
        hideLoading();
    }
}

// Funções de utilidade
function showLoading() {
    document.getElementById('loading-overlay').style.display = 'block';
}

function hideLoading() {
    document.getElementById('loading-overlay').style.display = 'none';
}

function showNotification(message, type = 'info') {
    // Criar elemento de notificação
    const notification = document.createElement('div');
    notification.className = `notification notification-${type}`;
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        padding: 15px 20px;
        border-radius: 8px;
        color: white;
        font-weight: 500;
        z-index: 3000;
        max-width: 300px;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.2);
        animation: slideIn 0.3s ease;
    `;
    
    // Definir cor baseada no tipo
    const colors = {
        'success': '#28a745',
        'error': '#dc3545',
        'warning': '#ffc107',
        'info': '#17a2b8'
    };
    
    notification.style.backgroundColor = colors[type] || colors.info;
    notification.textContent = message;
    
    // Adicionar ao DOM
    document.body.appendChild(notification);
    
    // Remover após 4 segundos
    setTimeout(() => {
        notification.style.animation = 'slideOut 0.3s ease';
        setTimeout(() => {
            if (notification.parentNode) {
                notification.parentNode.removeChild(notification);
            }
        }, 300);
    }, 4000);
}

// Adicionar estilos de animação para notificações
const style = document.createElement('style');
style.textContent = `
    @keyframes slideIn {
        from {
            transform: translateX(100%);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }
    
    @keyframes slideOut {
        from {
            transform: translateX(0);
            opacity: 1;
        }
        to {
            transform: translateX(100%);
            opacity: 0;
        }
    }
`;
document.head.appendChild(style);

