"""Local CSV profiling, transparent type inference and aggregate statistics."""
from io import BytesIO
import numpy as np
import pandas as pd
def load(raw):
    if len(raw)>8*1024*1024:raise ValueError("CSV exceeds 8 MiB.")
    # CSV parser is used instead of evaluating expressions or executing formulas.
    df=pd.read_csv(BytesIO(raw),encoding="utf-8-sig",dtype=str,nrows=50001,keep_default_na=False)
    if not 1<=len(df)<=50000 or not 1<=len(df.columns)<=80:raise ValueError("CSV requires 1–50,000 rows and up to 80 columns.")
    for col in df:df[col]=df[col].str.strip().replace("",None)
    return df
def profile(df,group="",measure=""):
    numeric={};columns=[]
    for col in df:
        s=df[col];parsed=pd.to_numeric(s,errors="coerce").replace([np.inf,-np.inf],np.nan)
        non=int(s.notna().sum());valid=int(parsed.notna().sum())
        item={"name":str(col),"missing":int(s.isna().sum()),"unique":int(s.nunique()),"type":"numeric" if non and valid==non else "categorical"}
        if item["type"]=="numeric":
            numeric[col]=parsed;v=parsed.dropna().to_numpy(dtype=float)
            item.update(mean=float(v.mean()),median=float(np.median(v)),std=float(v.std()),min=float(v.min()),max=float(v.max()),q1=float(np.quantile(v,.25)),q3=float(np.quantile(v,.75)))
            counts,edges=np.histogram(v,bins=min(12,max(1,int(np.sqrt(len(v))))));item["histogram"]=[{"range":f"{a:.3g}–{b:.3g}","count":int(c)} for a,b,c in zip(edges,edges[1:],counts)]
        else:item["top_values"]=[{"value":str(k),"count":int(v)} for k,v in s.value_counts().head(8).items()]
        columns.append(item)
    corr=[]
    for i,(a,x) in enumerate(numeric.items()):
        for b,y in list(numeric.items())[i+1:]:
            good=x.notna()&y.notna();count=int(good.sum())
            if count>=3 and x[good].nunique()>1 and y[good].nunique()>1:
                value=float(x[good].corr(y[good]))
                if np.isfinite(value):corr.append({"a":a,"b":b,"pearson_r":round(value,5),"n":count})
    corr.sort(key=lambda c:abs(c["pearson_r"]),reverse=True)
    groups=[]
    if group or measure:
        if group not in df or measure not in numeric:raise ValueError("Choose a valid grouping column and numeric measure.")
        g=pd.DataFrame({"group":df[group],"value":numeric[measure]}).dropna()
        result=g.groupby("group")["value"].agg(["count","mean","sum"]).sort_values("count",ascending=False).head(30)
        groups=[{"group":str(k),"count":int(v["count"]),"mean":float(v["mean"]),"sum":float(v["sum"])} for k,v in result.iterrows()]
    # convert numeric extremes that overflow a moment into explicit nulls
    def clean(x):
        if isinstance(x,float) and not np.isfinite(x):return None
        if isinstance(x,list):return [clean(v) for v in x]
        if isinstance(x,dict):return {k:clean(v) for k,v in x.items()}
        return x
    return clean({"rows":len(df),"column_count":len(df.columns),"missing_cells":int(df.isna().sum().sum()),"duplicate_rows":int(df.duplicated().sum()),"columns":columns,"correlations":corr[:60],"group_by":group,"measure":measure,"groups":groups,"preview":df.head(15).fillna("").values.tolist(),"notes":"Blank fields count as missing. Numeric columns require all present values to parse; Pearson correlations are descriptive, not causal. Group results limited to top 30 by count."})
