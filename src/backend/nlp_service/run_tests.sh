#!/bin/bash
# 🧪 Script para executar testes do NLP Service
# Facilita a execução de diferentes tipos de teste

set -e

# Cores para output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Função para print colorido
print_colored() {
    color=$1
    message=$2
    echo -e "${color}${message}${NC}"
}

# Banner
print_colored $BLUE "🧪 NLP Service Test Runner"
print_colored $BLUE "=========================="

# Verificar se pytest está instalado
if ! command -v pytest &> /dev/null; then
    print_colored $RED "❌ pytest não encontrado! Instalando..."
    pip install pytest pytest-asyncio pytest-mock pytest-cov
    print_colored $GREEN "✅ pytest instalado!"
fi

# Verificar se estamos no diretório correto
if [ ! -f "tests/README.md" ]; then
    print_colored $RED "❌ Execute este script no diretório nlp_service/"
    exit 1
fi

# Função de ajuda
show_help() {
    print_colored $YELLOW "Uso: $0 [OPÇÃO]"
    echo ""
    echo "Opções disponíveis:"
    echo "  unit          Executar apenas testes unitários (rápido)"
    echo "  integration   Executar testes de integração (lento)"
    echo "  api           Executar testes de API endpoints"
    echo "  database      Executar testes que requerem banco"
    echo "  coverage      Executar com relatório de cobertura"
    echo "  verbose       Executar em modo verbose"
    echo "  specific      Executar teste específico (requer arquivo)"
    echo "  all           Executar todos os testes"
    echo "  help          Mostrar esta ajuda"
    echo ""
    echo "Exemplos:"
    echo "  $0 unit                    # Testes rápidos"
    echo "  $0 coverage                # Com cobertura"
    echo "  $0 specific test_repo.py   # Arquivo específico"
}

# Processar argumentos
case "${1:-all}" in
    unit)
        print_colored $GREEN "🏃‍♂️ Executando testes unitários..."
        pytest -m unit -v
        ;;
    
    integration)
        print_colored $YELLOW "🔗 Executando testes de integração..."
        print_colored $YELLOW "⚠️  Estes testes podem ser lentos e requerem serviços externos"
        pytest -m integration --integration -v
        ;;
    
    api)
        print_colored $BLUE "🌐 Executando testes de API..."
        pytest -m api -v
        ;;
    
    database)
        print_colored $YELLOW "🗄️ Executando testes de banco de dados..."
        print_colored $YELLOW "⚠️  Certifique-se de ter banco de teste configurado"
        pytest -m database --database -v
        ;;
    
    coverage)
        print_colored $GREEN "📊 Executando testes com cobertura..."
        pytest --cov=api --cov-report=html --cov-report=term-missing -v
        print_colored $GREEN "📄 Relatório HTML gerado em htmlcov/index.html"
        ;;
    
    verbose)
        print_colored $BLUE "🔍 Executando todos os testes em modo verbose..."
        pytest -v -s
        ;;
    
    specific)
        if [ -z "$2" ]; then
            print_colored $RED "❌ Especifique o arquivo de teste!"
            echo "Exemplo: $0 specific tests/unit/test_repository.py"
            exit 1
        fi
        print_colored $GREEN "🎯 Executando teste específico: $2"
        pytest "$2" -v
        ;;
    
    all)
        print_colored $GREEN "🚀 Executando todos os testes..."
        pytest -v
        ;;
    
    help|--help|-h)
        show_help
        exit 0
        ;;
    
    *)
        print_colored $RED "❌ Opção inválida: $1"
        show_help
        exit 1
        ;;
esac

# Status final
exit_code=$?
if [ $exit_code -eq 0 ]; then
    print_colored $GREEN "✅ Testes concluídos com sucesso!"
else
    print_colored $RED "❌ Alguns testes falharam (código: $exit_code)"
    print_colored $YELLOW "💡 Dicas para debug:"
    print_colored $YELLOW "   - Use '$0 verbose' para mais detalhes"
    print_colored $YELLOW "   - Use '$0 specific arquivo.py' para teste individual"
    print_colored $YELLOW "   - Verifique logs acima para erros específicos"
fi

exit $exit_code