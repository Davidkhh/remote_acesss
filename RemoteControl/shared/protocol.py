import json


def encode(data):
    return (json.dumps(data) + "\n").encode("utf-8")


def decode(data):
    return json.loads(data)