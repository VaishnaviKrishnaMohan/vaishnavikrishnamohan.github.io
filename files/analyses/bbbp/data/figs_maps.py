import geopandas as gpd, pandas as pd, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm
plt.rcParams.update({"font.family":"serif","font.serif":["Times New Roman","Times","DejaVu Serif"],"font.size":11,"figure.dpi":150,"savefig.dpi":200,"savefig.bbox":"tight","savefig.facecolor":"white"})
g=gpd.read_file("geo/india.geojson"); st=g.dissolve(by="st_nm").reset_index()[["st_nm","geometry"]]
# names in my data -> geojson
M={"Andaman & Nicobar":"Andaman and Nicobar Islands","DNH & DD":"Dadra and Nagar Haveli and Daman and Diu","Jammu & Kashmir":"Jammu and Kashmir"}
def gname(s): return M.get(s,s)
F=pd.read_csv("bbbp_district_wise_funds_2018_19_to_2021_22.csv"); d=pd.read_csv("analysis_panel.csv")
rel=F.groupby("state").released_total_2018_22.sum()/100                                # crore
births=d[d.year.between(2018,2021)].groupby("state").births.sum()/4                      # avg annual registered births
per1000=(F.groupby("state").released_total_2018_22.sum()/ (births.reindex(rel.index)/1000)).rename("lakh_per_1000_births")
def wsrb(x): return 1000*x.female.sum()/x.male.sum()
srb_now=d[d.year.between(2021,2023)].groupby("state").apply(wsrb); srb_then=d[d.year.between(2014,2016)].groupby("state").apply(wsrb)
chg=(srb_now-srb_then).rename("chg")
df=pd.DataFrame({"funds_crore":rel,"lakh_per_1000_births":per1000,"srb_2021_23":srb_now,"srb_change":chg}); df.index=[gname(s) for s in df.index]
m=st.merge(df,left_on="st_nm",right_index=True,how="left")
m.to_csv("state_map_data.csv",index=False)
blues=LinearSegmentedColormap.from_list("blues",["#cde2fb","#86b6ef","#3987e5","#1c5cab","#0d366b"])
div=LinearSegmentedColormap.from_list("div",["#eb6834","#f4c9b5","#e6e6e2","#9ec5f4","#2a78d6"])
fig,axs=plt.subplots(2,2,figsize=(11,11.5))
panels=[("funds_crore","District-level BBBP funds released, 2018-19 to 2021-22 (Rs crore)",blues,None,"{:.0f}"),
        ("lakh_per_1000_births","Funds per 1,000 registered births per year (Rs lakh)",blues,None,"{:.1f}"),
        ("srb_2021_23","Sex ratio at birth, registered births, 2021–23 average",blues,None,"{:.0f}"),
        ("srb_change","Change in sex ratio at birth, 2014–16 to 2021–23 (points, colour capped at ±60)",div,TwoSlopeNorm(vmin=-60,vcenter=0,vmax=60),"{:+.0f}")]
for ax,(col,title,cmap,norm,fmt) in zip(axs.flat,panels):
    m.plot(column=col,cmap=cmap,norm=norm,ax=ax,edgecolor="white",linewidth=.5,legend=True,missing_kwds={"color":"#f1f1ee","edgecolor":"white","hatch":"///","label":"no data"},legend_kwds={"shrink":.55,"pad":.01})
    ax.set_axis_off(); ax.set_title(title,loc="left",fontsize=10.5)
    # label larger states with values
    for _,r in m.dropna(subset=[col]).iterrows():
        if r.geometry.area>2.5:
            c=r.geometry.representative_point(); ax.text(c.x,c.y,fmt.format(r[col]),ha="center",va="center",fontsize=7,color="#222")
fig.suptitle("Beti Bachao Beti Padhao by state: where the district money went, and how the registered sex ratio at birth stands",x=0.02,ha="left",fontsize=12,y=0.995)
fig.text(0.02,0.005,"Sources: Lok Sabha Unstarred Q. 1306 (09.02.2024) Annexure II; Vital Statistics of India based on the CRS, 2014–2023. Delhi's districts are in the funds table but the CRS reports Delhi as one unit. Hatched: no data.",fontsize=8,color="#52514e")
fig.savefig("figs/fig8_state_maps.png"); plt.close(fig)
print(df.round(1).sort_values("funds_crore",ascending=False).head(12).to_string()); print("unmatched geojson states:",sorted(set(st.st_nm)-set(df.index)))
