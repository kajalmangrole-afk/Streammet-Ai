from confluent_kafka import Consumer

import json

from chroma_db import store_transcript

# =========================
# KAFKA CONFIG
# =========================

conf = {
    "bootstrap.servers":
    "",

    "security.protocol": "SSL",

    "ssl.ca.location": "",

    "ssl.certificate.location": "",

    "ssl.key.location": "",

    "group.id": "meeting-consumer-group",

    "auto.offset.reset": "earliest"
}

# =========================
# CREATE CONSUMER
# =========================

consumer = Consumer(conf)

TOPIC_NAME = "meeting-transcripts"

consumer.subscribe([TOPIC_NAME])

print(" Waiting for transcript messages...")

# =========================
# CONSUME MESSAGES
# =========================

while True:

    msg = consumer.poll(1.0)

    # NO MESSAGE
    if msg is None:
        continue

    # ERROR
    if msg.error():

        print("Consumer Error:", msg.error())

        continue

    try:

        # =========================
        # DECODE MESSAGE
        # =========================

        data = json.loads(
            msg.value().decode("utf-8")
        )

        print("\n Message Received")

        print(data)

        # =========================
        # GET TRANSCRIPT
        # =========================

        transcript = data.get(
            "transcript",
            ""
        )

        # EMPTY CHECK
        if not transcript:

            print("Empty transcript")

            continue

        print("\n TRANSCRIPT:")

        print(transcript)

        # =========================
        # STORE IN CHROMADB
        # =========================

        store_transcript(transcript)

        print("Stored in ChromaDB")

    except Exception as e:

        print("Processing Error:", str(e))