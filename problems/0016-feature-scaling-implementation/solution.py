import numpy as np

def feature_scaling(data: np.ndarray) -> (np.ndarray, np.ndarray):
    dta_mean=np.mean(data,axis=0)
    dta_std=np.std(data,axis=0)
    standardized_data=(data-dta_mean)/dta_std
    standardized_data=np.round(standardized_data,4)
    dta_min=np.min(data,axis=0)
    dta_max=np.max(data,axis=0)
    normalized_data=(data-dta_min)/(dta_max-dta_min)
    normalized_data=np.round(normalized_data,4)
    return standardized_data, normalized_data