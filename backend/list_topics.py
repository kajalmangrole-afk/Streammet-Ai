import os
from kafka.admin import KafkaAdminClient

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

admin = KafkaAdminClient(
    bootstrap_servers=bootstrap.split(','),
    security_protocol='SASL_SSL',
    sasl_mechanism='PLAIN',
    sasl_plain_username=user,
    sasl_plain_password=password,
    ssl_check_hostname=True,
    ssl_cafile=ca,
    ssl_certfile=cert,
    ssl_keyfile=key,
)
print('admin created')
print('topics:', admin.list_topics())
admin.close()
