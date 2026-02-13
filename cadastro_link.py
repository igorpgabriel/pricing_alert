import boto3
import json

def lambda_handler(event, context):
    # Pega os dados enviados pelo usuário
    corpo = json.loads(event['body'])
    url = corpo['url']
    preco_alvo = corpo['preco_alvo']
    email = corpo['email']

    # Salva no DynamoDB
    dynamo = boto3.resource('dynamodb')
    table = dynamo.Table('MonitoramentoPrecos')
    
    table.put_item(
        Item={
            'url_produto': url,
            'email_usuario': email,
            'preco_alvo': preco_alvo,
            'status': 'ativo'
        }
    )
    
    return {
        'statusCode': 200,
        'headers': {
            'Access-Control-Allow-Origin': '*',
            'Access-Control-Allow-Headers': 'Content-Type',
            'Access-Control-Allow-Methods': 'OPTIONS,POST'
        },
        'body': json.dumps({'mensagem': 'Dados recebidos com sucesso!'})
    }