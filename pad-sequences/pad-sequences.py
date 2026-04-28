# import numpy as np

# def pad_sequences(seqs, pad_value=0, max_len=None):
#     """
#     Returns: np.ndarray of shape (N, L) where:
#       N = len(seqs)
#       L = max_len if provided else max(len(seq) for seq in seqs) or 0
#     """
#     # Your code here
    
#     pass
import numpy as np

def pad_sequences(seqs, pad_value=0, max_len=None):
    # Handle empty input
    if len(seqs) == 0:
        return np.zeros((0, 0), dtype=int)
    
    # Determine max_len
    if max_len is None:
        max_len = max((len(seq) for seq in seqs), default=0)
    
    N = len(seqs)
    
    # Initialize result with pad_value
    result = np.full((N, max_len), pad_value, dtype=int)
    
    # Fill in values
    for i, seq in enumerate(seqs):
        length = min(len(seq), max_len)
        result[i, :length] = seq[:length]
    
    return result