import boto3
import json
import os

# Configurar credenciais
os.environ["AWS_ACCESS_KEY_ID"] = "test"
os.environ["AWS_SECRET_ACCESS_KEY"] = "test"
os.environ["AWS_DEFAULT_REGION"] = "us-east-1"

s3 = boto3.client("s3", endpoint_url="http://localhost:4566")

print(" Consultando metadados...")

try:
    # Listar todos os metadados
    response = s3.list_objects_v2(Bucket="meu-bucket-imagens", Prefix="metadados/")
    
    if "Contents" in response:
        print(f" Encontrados {len(response['Contents'])} arquivos de metadados:")
        
        for obj in response["Contents"]:
            print(f"\n {obj['Key']}:")
            
            # Ler conteúdo do metadado
            metadata_obj = s3.get_object(Bucket="meu-bucket-imagens", Key=obj["Key"])
            content = metadata_obj["Body"].read().decode()
            
            # Mostrar formatado
            data = json.loads(content)
            for key, value in data.items():
                print(f"   {key}: {value}")
    else:
        print(" Nenhum metadado encontrado")
        
    # Mostrar também lista geral do bucket
    print(f"\n Todos os arquivos no bucket:")
    all_objects = s3.list_objects_v2(Bucket="meu-bucket-imagens")
    if "Contents" in all_objects:
        for obj in all_objects["Contents"]:
            tipo = " " if obj["Key"].startswith("imagens/") else " "
            print(f"   {tipo} {obj['Key']} ({obj['Size']} bytes)")
        
except Exception as e:
    print(f" Erro: {e}")
