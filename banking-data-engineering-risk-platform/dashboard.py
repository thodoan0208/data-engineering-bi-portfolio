"""Render a reproducible SVG from the SQL mart CSVs."""
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parent
def render():
    daily=pd.read_csv(ROOT/"reports/mart_daily_cashflow.csv",parse_dates=["event_date"])
    loans=pd.read_csv(ROOT/"reports/mart_portfolio.csv")
    audit=pd.read_csv(ROOT/"reports/pipeline_audit.csv")
    monthly=daily.set_index("event_date")[["inflow_vnd","outflow_vnd"]].resample("MS").sum()/1e9
    plt.rcParams.update({"font.size":11,"axes.spines.top":False,"axes.spines.right":False,"axes.titleweight":"bold","svg.fonttype":"none"})
    fig,ax=plt.subplots(2,2,figsize=(12,7),layout="constrained",facecolor="#f5f8fb")
    fig.suptitle("BANKING DATA PLATFORM | Synthetic risk & operations",fontsize=17,fontweight="bold",color="#17364d")
    monthly.index=monthly.index.strftime("%b")
    monthly.plot.bar(ax=ax[0,0],color=["#168c81","#597ea1"],rot=0);ax[0,0].set(title="Monthly cash movement",ylabel="VND billions",xlabel="")
    ax[0,1].plot(loans.snapshot_date,loans.outstanding_vnd/1e9,marker="o",color="#17364d");ax[0,1].set(title="Loan outstanding",ylabel="VND billions");ax[0,1].tick_params(axis="x",rotation=20)
    ax[1,0].plot(loans.snapshot_date,loans.dpd30_ratio*100,marker="o",label="30+ DPD",color="#d28e35");ax[1,0].plot(loans.snapshot_date,loans.dpd90_ratio*100,marker="o",label="90+ DPD",color="#a54a48");ax[1,0].set(title="Delinquent balance share",ylabel="% outstanding");ax[1,0].legend();ax[1,0].tick_params(axis="x",rotation=20)
    audit.set_index("batch_id")[["duplicate","rejected"]].plot.bar(ax=ax[1,1],color=["#597ea1","#a54a48"],rot=0);ax[1,1].set(title="Ingestion exceptions",ylabel="Records",xlabel="")
    fig.savefig(ROOT/"reports/dashboard.svg",bbox_inches="tight");plt.close(fig)
if __name__=="__main__":render()
