from collections import deque

history = deque(maxlen=5)

def add_history(label):
    history.appendleft(label)

def get_history():
    return list(history)
