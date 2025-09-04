import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from typing import Dict, List, Any, Tuple
import json

class FinancialAnalyzer:
    """
    Classe para análise avançada de dados financeiros
    """
    
    def __init__(self):
        self.data = None
        
    def load_data_from_records(self, financial_records: List[Dict]) -> pd.DataFrame:
        """
        Carrega dados financeiros de registros do banco de dados
        """
        if not financial_records:
            return pd.DataFrame()
            
        df = pd.DataFrame(financial_records)
        
        # Converter data para datetime
        if 'date' in df.columns:
            df['date'] = pd.to_datetime(df['date'])
            
        # Converter amount para float
        if 'amount' in df.columns:
            df['amount'] = pd.to_numeric(df['amount'], errors='coerce')
            
        self.data = df
        return df
    
    def calculate_basic_metrics(self) -> Dict[str, Any]:
        """
        Calcula métricas básicas dos dados financeiros
        """
        if self.data is None or self.data.empty:
            return {}
            
        metrics = {}
        
        # Separar por tipo de dados
        income_data = self.data[self.data['data_type'] == 'income']
        expense_data = self.data[self.data['data_type'] == 'expense']
        asset_data = self.data[self.data['data_type'] == 'asset']
        liability_data = self.data[self.data['data_type'] == 'liability']
        
        # Receitas
        if not income_data.empty:
            metrics['total_income'] = income_data['amount'].sum()
            metrics['avg_income'] = income_data['amount'].mean()
            metrics['income_count'] = len(income_data)
        else:
            metrics['total_income'] = 0
            metrics['avg_income'] = 0
            metrics['income_count'] = 0
            
        # Despesas
        if not expense_data.empty:
            metrics['total_expenses'] = expense_data['amount'].sum()
            metrics['avg_expense'] = expense_data['amount'].mean()
            metrics['expense_count'] = len(expense_data)
        else:
            metrics['total_expenses'] = 0
            metrics['avg_expense'] = 0
            metrics['expense_count'] = 0
            
        # Ativos
        if not asset_data.empty:
            metrics['total_assets'] = asset_data['amount'].sum()
        else:
            metrics['total_assets'] = 0
            
        # Passivos
        if not liability_data.empty:
            metrics['total_liabilities'] = liability_data['amount'].sum()
        else:
            metrics['total_liabilities'] = 0
            
        # Métricas derivadas
        metrics['net_income'] = metrics['total_income'] - metrics['total_expenses']
        metrics['net_worth'] = metrics['total_assets'] - metrics['total_liabilities']
        
        if metrics['total_income'] > 0:
            metrics['expense_ratio'] = (metrics['total_expenses'] / metrics['total_income']) * 100
        else:
            metrics['expense_ratio'] = 0
            
        return metrics
    
    def analyze_by_category(self) -> Dict[str, Any]:
        """
        Analisa dados por categoria
        """
        if self.data is None or self.data.empty:
            return {}
            
        category_analysis = {}
        
        # Análise por categoria e tipo
        for data_type in self.data['data_type'].unique():
            type_data = self.data[self.data['data_type'] == data_type]
            
            if 'category' in type_data.columns and not type_data['category'].isna().all():
                category_totals = type_data.groupby('category')['amount'].agg(['sum', 'count', 'mean']).round(2)
                category_analysis[data_type] = category_totals.to_dict('index')
            
        return category_analysis
    
    def analyze_trends(self) -> Dict[str, Any]:
        """
        Analisa tendências temporais
        """
        if self.data is None or self.data.empty or 'date' not in self.data.columns:
            return {}
            
        trends = {}
        
        # Análise mensal
        self.data['year_month'] = self.data['date'].dt.to_period('M')
        monthly_data = self.data.groupby(['year_month', 'data_type'])['amount'].sum().unstack(fill_value=0)
        
        trends['monthly_totals'] = monthly_data.to_dict('index')
        
        # Crescimento mensal
        if len(monthly_data) > 1:
            growth_rates = {}
            for col in monthly_data.columns:
                if len(monthly_data[col]) > 1:
                    pct_change = monthly_data[col].pct_change().dropna()
                    if not pct_change.empty:
                        growth_rates[col] = {
                            'avg_growth': pct_change.mean() * 100,
                            'last_growth': pct_change.iloc[-1] * 100 if len(pct_change) > 0 else 0
                        }
            trends['growth_rates'] = growth_rates
            
        return trends
    
    def identify_patterns(self) -> Dict[str, Any]:
        """
        Identifica padrões nos dados
        """
        if self.data is None or self.data.empty:
            return {}
            
        patterns = {}
        
        # Padrões de gastos por categoria
        expense_data = self.data[self.data['data_type'] == 'expense']
        if not expense_data.empty and 'category' in expense_data.columns:
            category_expenses = expense_data.groupby('category')['amount'].sum().sort_values(ascending=False)
            
            if len(category_expenses) > 0:
                total_expenses = category_expenses.sum()
                patterns['top_expense_categories'] = []
                
                for category, amount in category_expenses.head(5).items():
                    percentage = (amount / total_expenses) * 100 if total_expenses > 0 else 0
                    patterns['top_expense_categories'].append({
                        'category': category,
                        'amount': float(amount),
                        'percentage': round(percentage, 2)
                    })
        
        # Padrões temporais
        if 'date' in self.data.columns:
            self.data['day_of_week'] = self.data['date'].dt.day_name()
            self.data['month'] = self.data['date'].dt.month_name()
            
            # Gastos por dia da semana
            expense_by_day = expense_data.groupby('day_of_week')['amount'].sum() if not expense_data.empty else pd.Series()
            if not expense_by_day.empty:
                patterns['expenses_by_day'] = expense_by_day.to_dict()
                
            # Gastos por mês
            expense_by_month = expense_data.groupby('month')['amount'].sum() if not expense_data.empty else pd.Series()
            if not expense_by_month.empty:
                patterns['expenses_by_month'] = expense_by_month.to_dict()
        
        return patterns
    
    def generate_alerts(self) -> List[Dict[str, str]]:
        """
        Gera alertas baseados na análise dos dados
        """
        alerts = []
        
        if self.data is None or self.data.empty:
            alerts.append({
                'type': 'warning',
                'message': 'Nenhum dado financeiro disponível para análise.'
            })
            return alerts
            
        metrics = self.calculate_basic_metrics()
        
        # Alerta de gastos altos
        if metrics.get('expense_ratio', 0) > 80:
            alerts.append({
                'type': 'danger',
                'message': f'Atenção: Seus gastos representam {metrics["expense_ratio"]:.1f}% da sua receita. Considere revisar seus gastos.'
            })
        elif metrics.get('expense_ratio', 0) > 60:
            alerts.append({
                'type': 'warning',
                'message': f'Seus gastos representam {metrics["expense_ratio"]:.1f}% da sua receita. Monitore seus gastos de perto.'
            })
            
        # Alerta de patrimônio líquido negativo
        if metrics.get('net_worth', 0) < 0:
            alerts.append({
                'type': 'danger',
                'message': f'Seu patrimônio líquido é negativo (R$ {metrics["net_worth"]:,.2f}). Considere reduzir passivos ou aumentar ativos.'
            })
            
        # Alerta de receita baixa
        if metrics.get('net_income', 0) < 0:
            alerts.append({
                'type': 'warning',
                'message': f'Suas despesas excedem suas receitas em R$ {abs(metrics["net_income"]):,.2f}.'
            })
            
        # Alerta de concentração de gastos
        patterns = self.identify_patterns()
        top_categories = patterns.get('top_expense_categories', [])
        if top_categories and len(top_categories) > 0:
            top_category = top_categories[0]
            if top_category['percentage'] > 50:
                alerts.append({
                    'type': 'info',
                    'message': f'A categoria "{top_category["category"]}" representa {top_category["percentage"]:.1f}% dos seus gastos. Considere diversificar.'
                })
                
        return alerts
    
    def generate_recommendations(self) -> List[str]:
        """
        Gera recomendações baseadas na análise
        """
        recommendations = []
        
        if self.data is None or self.data.empty:
            recommendations.append("Comece adicionando seus dados financeiros para receber recomendações personalizadas.")
            return recommendations
            
        metrics = self.calculate_basic_metrics()
        patterns = self.identify_patterns()
        
        # Recomendações baseadas em métricas
        if metrics.get('expense_ratio', 0) > 70:
            recommendations.append("Considere criar um orçamento detalhado para controlar melhor seus gastos.")
            recommendations.append("Identifique gastos desnecessários que podem ser cortados.")
            
        if metrics.get('net_income', 0) > 0:
            recommendations.append("Você tem uma margem positiva! Considere investir o excedente.")
            
        # Recomendações baseadas em padrões
        top_categories = patterns.get('top_expense_categories', [])
        if len(top_categories) > 0:
            top_category = top_categories[0]
            recommendations.append(f"Sua maior categoria de gastos é '{top_category['category']}'. Analise se há oportunidades de economia nesta área.")
            
        if len(top_categories) >= 3:
            recommendations.append("Diversifique seus investimentos e fontes de receita para reduzir riscos.")
            
        # Recomendações gerais
        recommendations.append("Mantenha uma reserva de emergência equivalente a 3-6 meses de gastos.")
        recommendations.append("Revise regularmente seus dados financeiros para acompanhar seu progresso.")
        
        return recommendations
    
    def get_comprehensive_analysis(self) -> Dict[str, Any]:
        """
        Retorna uma análise completa dos dados
        """
        return {
            'basic_metrics': self.calculate_basic_metrics(),
            'category_analysis': self.analyze_by_category(),
            'trends': self.analyze_trends(),
            'patterns': self.identify_patterns(),
            'alerts': self.generate_alerts(),
            'recommendations': self.generate_recommendations()
        }

