"""Job-posting data cleaning, salary imputation and remote-work analysis."""
import argparse
from pathlib import Path
import re
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

REQUIRED={"Salary","Level","Collaboration Type","Publish Time","Title","Offers Remote"}
KEYWORDS=r"machine\s*learning|deep\s*learning|data\s*(?:scientist|science|engineer|analyst|analysis)|artificial\s*intelligence|داده|هوش مصنوعی|یادگیری ماشین|پردازش تصویر|بینایی ماشین"
def clean(raw):
    if REQUIRED-set(raw):raise ValueError(f"Missing columns: {sorted(REQUIRED-set(raw))}")
    df=raw.dropna(how="all",subset=["Salary","Level","Collaboration Type"]).copy()
    df["Salary"]=pd.to_numeric(df.Salary.astype("string").str.replace(r"[<>]|MT","",regex=True).str.strip(),errors="coerce").astype(float)
    df["SalaryImputed"]=df.Salary.isna() & df.Level.map(df.groupby("Level").Salary.mean()).notna()
    df["Salary"]=df.Salary.fillna(df.Level.map(df.groupby("Level").Salary.mean()))
    df["Published"]=pd.to_datetime(df["Publish Time"],errors="coerce")
    df["Remote"]=df["Offers Remote"].astype("string").str.strip().str.lower().map({"true":True,"false":False,"1":True,"0":False,"1.0":True,"0.0":False})
    df["Period"]=pd.cut(df.Published.dt.hour,bins=[0,6,12,18,24],labels=["Dawn","Morning","Noon","Night"],right=False)
    df["DataRole"]=df.Title.fillna("").str.contains(KEYWORDS,case=False,regex=True)
    return df

def analyze(df,out,cutoff):
    out.mkdir(parents=True,exist_ok=True)
    salary=df.groupby("Level").Salary.agg(["count","mean","median"])
    salary.to_csv(out/"salary_by_level.csv")
    df[df.DataRole].groupby("Level").Salary.agg(["count","mean","median"]).to_csv(out/"data_roles_by_level.csv")
    valid=df.dropna(subset=["Published","Remote"]).copy()
    valid["Era"]=valid.Published.ge(cutoff).map({True:"On/after cutoff",False:"Before cutoff"})
    rates=valid.groupby("Era").Remote.agg(["count","sum","mean"]);rates["rate_pct"]=rates["mean"]*100;rates.to_csv(out/"remote_rates.csv")
    fig,axes=plt.subplots(1,2,figsize=(10,4));df.Period.value_counts(sort=False).plot.bar(ax=axes[0],color="#246b9f")
    axes[0].set(title="Posting time distribution",ylabel="Listings",xlabel="")
    rates["rate_pct"].plot.bar(ax=axes[1],color="#278b78");axes[1].set(title="Remote-offer share",ylabel="Percent of postings",xlabel="",ylim=(0,100))
    fig.tight_layout();fig.savefig(out/"job_market_patterns.png",dpi=150);plt.close(fig)
    if not salary.empty:
        fig,ax=plt.subplots(figsize=(6,4));salary["median"].plot.bar(ax=ax,color="#246b9f")
        ax.set(title="Median salary by experience level",xlabel="Level",ylabel="Salary (source units; imputation included)")
        fig.tight_layout();fig.savefig(out/"salary_levels.png",dpi=150);plt.close(fig)

def main():
    p=argparse.ArgumentParser();p.add_argument("--input",type=Path,default=Path("data/demo.csv"));p.add_argument("--output",type=Path,default=Path("outputs"));p.add_argument("--cutoff",default="2020-02-19");args=p.parse_args()
    raw=pd.read_csv(args.input);df=clean(raw)
    print(f"Input rows: {len(raw):,}; retained: {len(df):,}; salary values imputed: {df.SalaryImputed.sum():,}")
    analyze(df,args.output,pd.Timestamp(args.cutoff))
if __name__=="__main__":main()
