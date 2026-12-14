import numpy as np
def gapscore(ink):
    # ink: bool 2D (rows x cols). returns min over x in 35-65% of fraction-of-rows with ink in a 6%-wide window
    h,w=ink.shape
    if h<10 or w<20: return None
    pres=ink.any(axis=1) if False else None
    colfrac=ink.mean(axis=0)   # density per x
    k=max(3,int(w*0.06))
    sm=np.convolve(colfrac,np.ones(k)/k,mode='same')
    lo,hi=int(w*.33),int(w*.67)
    return float(sm[lo:hi].min()), float(sm[:lo].max()), float(sm[hi:].max())
