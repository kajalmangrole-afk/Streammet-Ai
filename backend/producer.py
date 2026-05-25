from confluent_kafka import Producer
import json

conf = {
    "bootstrap.servers": "",

    "security.protocol": "SSL",

    "ssl.ca.location": "",

    "ssl.certificate.location": "",

    "ssl.key.location": "",
}

producer = Producer(conf)

TOPIC_NAME = "meeting-transcripts"


def delivery_report(err, msg):

    if err is not None:

        print("Delivery failed:", err)

    else:

        print(" Message delivered")

        print("Topic:", msg.topic())

        print("Partition:", msg.partition())

        print("Offset:", msg.offset())


# ===================================
# SEND TRANSCRIPT FUNCTION
# ===================================

def send_transcript(transcript):

    message = {
        "transcript": transcript
    }

    producer.produce(
        TOPIC_NAME,
        json.dumps(message).encode("utf-8"),
        callback=delivery_report
    )

    producer.flush()


# ===================================
# TEST
# ===================================

if __name__ == "__main__":

    send_transcript(
        "Hello team today we are discussing Kafka deployment"
    )