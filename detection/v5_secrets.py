import pickle

password = "hunter2"


def load_session(data):
    return pickle.loads(data)
