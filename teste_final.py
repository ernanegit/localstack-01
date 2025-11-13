import boto3
import json
import os
import time

# Configurar credenciais
os.environ["AWS_ACCESS_KEY_ID"] = "test"
os.environ["AWS_SECRET_ACCESS_KEY"] = "test"
os.environ["AWS_DEFAULT_REGION"] = "us-east-1"

print(" Teste final da aplicação LocalStack...")

s3 = boto3.client("s3", endpoint_url="http://localhost:4566")
lam = boto3.client("lambda", endpoint_url="http://localhost:4566")

try:
    # Garantir que bucket existe
    try:
        s3.create_bucket(Bucket="meu-bucket-imagens")
    except:
        pass  # Bucket já existe
    
    print(" 1. Upload de arquivo...")
    s3.put_object(
        Bucket="meu-bucket-imagens", 
        Key="imagens/teste-final.jpg", 
        Body="conteúdo de teste final",
        ContentType="image/jpeg"
    )
    
    print(" 2. Invocando Lambda...")
    event = {
        "Records": [{
            "s3": {
                "bucket": {"name": "meu-bucket-imagens"},
                "object": {"key": "imagens/teste-final.jpg", "size": 21}
            }
        }]
    }
    
    response = lam.invoke(
        FunctionName="processar-imagem",
        Payload=json.dumps(event)
    )
    
    result = json.loads(response["Payload"].read().decode())
    print(f"    Resposta: {result}")
    
    print(" 3. Aguardando processamento...")
    time.sleep(3)
    
    print(" 4. Verificando resultados...")
    objects = s3.list_objects_v2(Bucket="meu-bucket-imagens")
    
    arquivos_encontrados = []
    for obj in objects.get("Contents", []):
        arquivos_encontrados.append(obj["Key"])
        print(f"    {obj['Key']} ({obj['Size']} bytes)")
    
    # Verificar se metadados foram criados
    metadata_key = "metadados/imagens_teste-final.jpg_metadata.json"
    if metadata_key in arquivos_encontrados:
        metadata_obj = s3.get_object(Bucket="meu-bucket-imagens", Key=metadata_key)
        metadata_content = metadata_obj["Body"].read().decode()
        
        print("\n 5. Metadados criados:")
        print("="*50)
        print(metadata_content)
        print("="*50)
        print("\n APLICAÇÃO LOCALSTACK FUNCIONANDO 100%!")
        print(" Resumo do que aconteceu:")
        print("    Upload para S3 simulado")
        print("    Lambda processou o arquivo")
        print("    Metadados foram salvos")
        print("    Tudo local, zero custos AWS!")
    else:
        print("  Metadados não foram criados ainda")
        
except Exception as e:
    print(f" Erro: {e}")
    import traceback
    traceback.print_exc()
