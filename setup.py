import boto3
import json
import zipfile
import os

# Configurar credenciais
os.environ['AWS_ACCESS_KEY_ID'] = 'test'
os.environ['AWS_SECRET_ACCESS_KEY'] = 'test'
os.environ['AWS_DEFAULT_REGION'] = 'us-east-1'

print("🔧 Configurando LocalStack...")

# Clientes AWS
s3 = boto3.client('s3', endpoint_url='http://localhost:4566')
iam = boto3.client('iam', endpoint_url='http://localhost:4566')
lam = boto3.client('lambda', endpoint_url='http://localhost:4566')

try:
    # 1. Criar bucket S3
    print("📦 Criando bucket...")
    s3.create_bucket(Bucket='meu-bucket-imagens')
    
    # 2. Criar role IAM
    print("🔐 Criando role...")
    trust_policy = {
        "Version": "2012-10-17",
        "Statement": [{"Effect": "Allow", "Principal": {"Service": "lambda.amazonaws.com"}, "Action": "sts:AssumeRole"}]
    }
    iam.create_role(RoleName='lambda-role', AssumeRolePolicyDocument=json.dumps(trust_policy))
    
    # 3. Criar Lambda
    print("⚡ Criando Lambda...")
    with zipfile.ZipFile('lambda.zip', 'w') as zip_file:
        zip_file.write('lambda/lambda_function.py', 'lambda_function.py')
    
    with open('lambda.zip', 'rb') as zip_file:
        lam.create_function(
            FunctionName='processar-imagem',
            Runtime='python3.9',
            Role='arn:aws:iam::000000000000:role/lambda-role',
            Handler='lambda_function.lambda_handler',
            Code={'ZipFile': zip_file.read()},
            Timeout=30
        )
    
    os.remove('lambda.zip')
    print("✅ LocalStack configurado!")
    
except Exception as e:
    print(f"❌ Erro: {e}")