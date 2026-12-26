def distance(a, b):
    import numpy as np
    a=np.array(a)
    b=np.array(b)
    d=np.linalg.norm(a-b)
    return d