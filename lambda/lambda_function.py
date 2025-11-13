import json
import boto3
import os
from datetime import datetime
from urllib.parse import unquote_plus

def lambda_handler(event, context):
    """Processa arquivos enviados ao S3"""
    
    try:
        for record in event['Records']:
            bucket_name = record['s3']['bucket']['name']
            object_key = unquote_plus(record['s3']['object']['key'])
            object_size = record['s3']['object']['size']
            
            print(f"📷 Processando: {object_key}")
            
            # Cliente S3
            s3_client = boto3.client(
                's3',
                endpoint_url='http://localstack:4566',
                aws_access_key_id='test',
                aws_secret_access_key='test',
                region_name='us-east-1'
            )
            
            # Criar metadados
            metadados = {
                'arquivo_original': object_key,
                'bucket': bucket_name,
                'tamanho_bytes': object_size,
                'processado_em': datetime.now().isoformat(),
                'status': 'processado_com_sucesso'
            }
            
            # Salvar metadados
            metadata_key = f"metadados/{object_key.replace('/', '_')}_metadata.json"
            s3_client.put_object(
                Bucket=bucket_name,
                Key=metadata_key,
                Body=json.dumps(metadados, indent=2),
                ContentType='application/json'
            )
            
            print(f"✅ Metadados salvos: {metadata_key}")
            
        return {
            'statusCode': 200,
            'body': json.dumps({'message': 'Processamento concluído'})
        }
        
    except Exception as e:
        print(f"❌ Erro: {e}")
        return {
            'statusCode': 500,
            'body': json.dumps({'error': str(e)})
        }