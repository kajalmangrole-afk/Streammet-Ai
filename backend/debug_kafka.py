import json
import os
from kafka import KafkaProducer

bootstrap = os.getenv('KAFKA_BOOTSTRAP_SERVERS')
user = os.getenv('KAFKA_USERNAME')
password = os.getenv('KAFKA_PASSWORD')
ca = os.getenv('KAFKA_SSL_CAFILE')
cert = os.getenv('KAFKA_SSL_CERTFILE')
key = os.getenv('KAFKA_SSL_KEYFILE')
print('bootstrap', bootstrap)
print('username', user)
print('ca', ca)
print('cert', cert)
print('key', key)

producer = KafkaProducer(
    bootstrap_servers=bootstrap.split(','),
    security_protocol='SASL_SSL',
    sasl_mechanism='PLAIN',
    sasl_plain_username=user,
    sasl_plain_password=password,
    ssl_check_hostname=True,
    ssl_cafile=ca,
    ssl_certfile=cert,
    ssl_keyfile=key,
    api_version=(2, 7),
    request_timeout_ms=10000,
    value_serializer=lambda v: json.dumps(v).encode('utf-8'),
)
print('created producer')
try:
    future = producer.send('default.meeting-transcripts', value={'test': 'hello'})
    print('send called')
    result = future.get(timeout=20)
    print('result', result)
except Exception as e:
    print('error', type(e), e)
finally:
    producer.close()
