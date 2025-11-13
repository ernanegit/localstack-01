# LocalStack S3 + Lambda Application

🚀 **Aplicação serverless completa rodando localmente com LocalStack**

Uma demonstração prática de como desenvolver aplicações AWS (S3 + Lambda) localmente sem custos, usando LocalStack para simular os serviços da AWS.

## 📋 **O que faz**

Esta aplicação simula um sistema de processamento automático de arquivos:

1. **📤 Upload** → Arquivo enviado para bucket S3 simulado
2. **⚡ Processamento** → Lambda executa automaticamente
3. **📊 Metadados** → Informações do arquivo são extraídas e salvas
4. **🔄 Resultado** → Fluxo completo S3 → Lambda → Armazenamento

## 🏗️ **Arquitetura**

```
┌─────────────┐    ┌──────────────┐    ┌─────────────────┐
│   Upload    │───▶│   S3 Bucket  │───▶│ Lambda Function │
│  Arquivo    │    │              │    │ (processar-img) │
└─────────────┘    └──────────────┘    └─────────────────┘
                                                │
                                                ▼
                                     ┌─────────────────┐
                                     │   Metadados     │
                                     │  (JSON no S3)   │
                                     └─────────────────┘
```

## 🛠️ **Tecnologias utilizadas**

- **LocalStack Pro** - Simulação de serviços AWS
- **Docker** - Containerização do LocalStack
- **Python 3** - Linguagem da função Lambda
- **Boto3** - SDK AWS para Python
- **AWS S3** - Armazenamento de objetos (simulado)
- **AWS Lambda** - Computação serverless (simulada)
- **AWS IAM** - Gerenciamento de permissões (simulado)

## 📁 **Estrutura do projeto**

```
localstack-01/
├── docker-compose.yml          # Configuração do container LocalStack
├── .env                        # Token de autenticação LocalStack
├── lambda/
│   └── lambda_function.py      # Código da função Lambda
├── setup.py                    # Script para configurar recursos AWS
├── teste_final.py             # Demonstração da aplicação
├── consultar_tudo.py          # Script para consultar metadados
└── README.md                   # Este arquivo
```

## 🚀 **Como usar**

### **Pré-requisitos**

- Docker Desktop instalado e rodando
- Python 3.8+ 
- Conta LocalStack (gratuita) para obter token

### **1. Clone o repositório**

```bash
git clone https://github.com/ernanegit/localstack-01.git
cd localstack-01
```

### **2. Configure o token LocalStack**

1. Acesse [app.localstack.cloud](https://app.localstack.cloud)
2. Faça login/cadastro (gratuito)
3. Copie seu Auth Token
4. Edite o arquivo `.env` e substitua pelo seu token:

```env
LOCALSTACK_AUTH_TOKEN=seu-token-aqui
```

### **3. Instale dependências**

```bash
pip install boto3
```

### **4. Inicie a aplicação**

```bash
# Iniciar LocalStack
docker-compose up -d

# Aguardar 30-60 segundos para inicialização

# Configurar recursos AWS (executar apenas uma vez)
python setup.py

# Testar aplicação
python teste_final.py
```

### **5. Consultar resultados**

```bash
# Ver todos os metadados criados
python consultar_tudo.py
```

## 📊 **Exemplo de resultado**

```json
{
  "arquivo_original": "imagens/teste-final.jpg",
  "bucket": "meu-bucket-imagens",
  "tamanho_bytes": 21,
  "processado_em": "2025-11-13T03:18:19.699519",
  "status": "processado_com_sucesso"
}
```

## 🎯 **Comandos úteis**

```bash
# Verificar status do LocalStack
docker-compose ps

# Ver logs do LocalStack
docker-compose logs -f localstack

# Parar aplicação
docker-compose down

# Limpar volumes (reset completo)
docker-compose down -v
```

## 🌐 **URLs úteis**

- **Health Check**: http://localhost:4566/_localstack/health
- **Dashboard**: http://localhost:4566/_localstack/cockpit
- **LocalStack Docs**: https://docs.localstack.cloud

## ✨ **Funcionalidades**

- ✅ **Simulação completa AWS** localmente
- ✅ **S3 Bucket** para armazenamento
- ✅ **Lambda Function** para processamento
- ✅ **IAM Roles** para permissões
- ✅ **CloudWatch Logs** para monitoramento
- ✅ **Zero custos** de desenvolvimento
- ✅ **Código reutilizável** para AWS real

## 🔧 **Desenvolvimento**

### **Adicionar novos serviços**

Para usar outros serviços AWS, edite o `docker-compose.yml`:

```yaml
environment:
  - SERVICES=s3,lambda,iam,logs,dynamodb,apigateway,sqs,sns
```

### **Deploy para AWS real**

O código é 100% compatível. Apenas mude:
- `endpoint_url='http://localhost:4566'` → remover
- Usar credenciais AWS reais
- Configurar recursos na AWS real

## 📚 **Casos de uso**

- **🧪 Prototipação** de soluções serverless
- **📖 Aprendizado** de AWS sem custos
- **🔬 Testes** de integração local
- **⚡ Desenvolvimento** rápido de APIs
- **🎓 Educação** em cloud computing

## 🤝 **Contribuindo**

1. Fork o projeto
2. Crie uma branch para sua feature
3. Commit suas mudanças
4. Push para a branch
5. Abra um Pull Request

## 📄 **Licença**

MIT License - veja [LICENSE](LICENSE) para detalhes.

## 👨‍💻 **Autor**

**Ernane Freitas** - [GitHub](https://github.com/ernanegit)

## 🎉 **Agradecimentos**

- [LocalStack](https://localstack.cloud) pela ferramenta incrível
- Comunidade AWS por documentação e exemplos
- Docker pela containerização simplificada

---

⭐ **Se este projeto foi útil, deixe uma estrela no repositório!**