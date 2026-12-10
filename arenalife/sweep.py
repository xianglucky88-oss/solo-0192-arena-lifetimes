from collections import defaultdict

def demand(tensors):
    events=defaultdict(int)
    for tensor in tensors:
        events[tensor.first]+=tensor.size
        events[tensor.stop]-=tensor.size
    running=0
    for step,delta in sorted(events.items()):
        running+=delta
        yield step,running
