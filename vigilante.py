import json
import boto3
import uuid

dynamodb = boto3.resource('dynamodb')
tabela = dynamodb.Table('MonitoramentoPrecos')

def lambda_handler(event, context):
    try:
        corpo = json.loads(event['body'])
        
        tabela.put_item(
            Item={
                'id_monitoramento': str(uuid.uuid4()),
                'url': corpo['url'],
                'email': corpo['email'],
                'preco_alvo': float(corpo['preco']),
                'status': 'ativo'
            }
        )
        
        # ESSA PARTE ABAIXO É OBRIGATÓRIA PARA MATAR O ERRO 403
        return {
            'statusCode': 200,
            'headers': {
                'Access-Control-Allow-Origin': '*', # Libera para o navegador
                'Access-Control-Allow-Headers': 'Content-Type',
                'Access-Control-Allow-Methods': 'OPTIONS,POST'
            },
            'body': json.dumps({'mensagem': 'Sucesso!'})
        }
    except Exception as e:
        print(e)
        return {
            'statusCode': 500,
            'headers': { 'Access-Control-Allow-Origin': '*' },
            'body': json.dumps({'erro': str(e)})
        }