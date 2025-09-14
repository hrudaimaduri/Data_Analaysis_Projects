import numpy as np

def calculate(numbers):
    if len(numbers) != 9:
        raise ValueError("List must contain nine numbers.")
    arr = np.array(numbers).reshape(3,3)
    arr_flat = arr.flatten()
    calculations = {
        'mean':   [arr.mean(axis=0).tolist(), arr.mean(axis=1).tolist(), arr_flat.mean().item()],
        'variance':[arr.var(axis=0).tolist(), arr.var(axis=1).tolist(), arr_flat.var().item()],
        'standard deviation':[arr.std(axis=0).tolist(), arr.std(axis=1).tolist(), arr_flat.std().item()],
        'max':    [arr.max(axis=0).tolist(), arr.max(axis=1).tolist(), arr_flat.max().item()],
        'min':    [arr.min(axis=0).tolist(), arr.min(axis=1).tolist(), arr_flat.min().item()],
        'sum':    [arr.sum(axis=0).tolist(), arr.sum(axis=1).tolist(), arr_flat.sum().item()]
    }
    return calculations
