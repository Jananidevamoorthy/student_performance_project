"""Generate PNG files even when running without a desktop."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from loader import OUT, ATT, HOURS, SUBJECTS

NAVY = "#132E49"
TEAL = "#007D74"
BLUE = "#4174AC"
PALE = "#EFF5F7"
plt.rcParams.update({"text.color": NAVY, "axes.labelcolor": NAVY,
                     "axes.spines.top": False, "axes.spines.right": False,
                     "axes.edgecolor": "#B2C3CF", "xtick.color": NAVY, "ytick.color": NAVY})


def save(fig, name):
    fig.savefig(OUT / name, dpi=180)
    plt.close(fig)


def dashboard(df, raw):
    fig, panels = plt.subplots(2, 3, figsize=(16, 9))
    fig.subplots_adjust(left=.06, right=.97, top=.83, bottom=.1, hspace=.55, wspace=.29)
    fig.text(.06,.92,"Student performance", weight="bold", fontsize=26)
    fig.text(.06,.876,f"{len(df)} students   /   Five subjects   /   Average scores out of 100", fontsize=13)
    a,b,c,d,e,f = panels.flat
    titles = ["Department averages", "Distribution of scores", "Study time and scores",
              "Subject marks", "Grade distribution", "Average by exam date"]
    for ax, title in zip(panels.flat, titles):
        ax.set_title(title, loc="left", pad=14, weight="bold", fontsize=14)
        if ax != e:
            ax.set_axisbelow(True)
            ax.grid(axis="y", color=PALE, linewidth=1.4)
    means = df.groupby("Department").Average.mean().sort_values(ascending=False)
    bars = a.bar(means.index, means, color=[TEAL]+[BLUE]*(len(means)-1))
    a.bar_label(bars, fmt="%.2f", padding=4)
    a.set_ylim(0,73)
    a.tick_params(axis="x", labelsize=9)
    b.hist(df.Average, bins=range(0,106,5), color=BLUE, edgecolor="white")
    b.set(xlabel="Average mark", ylabel="Students")
    c.scatter(df[HOURS],df.Average,s=16,alpha=.48,color=TEAL,edgecolors="none")
    c.set(xlabel="Study hours per week", ylabel="Average mark")
    d.boxplot(df[SUBJECTS].to_numpy(), patch_artist=True, boxprops=dict(facecolor="#AFDDD6"),
              medianprops=dict(color=NAVY,linewidth=2))
    d.set_xticks(range(1,6), SUBJECTS)
    d.set_ylabel("Mark out of 100")
    counts = df.Grade.value_counts().sort_index()
    wedges, _ = e.pie(counts, radius=1.12, colors=[NAVY, BLUE, TEAL,"#71BDB1","#E7AF53","#C65747","#96403C"],
                      wedgeprops=dict(edgecolor="white"))
    e.legend(wedges,[f"{g}   {n}  ({n/len(df):.1%})" for g,n in counts.items()],
             loc="center left",bbox_to_anchor=(.97,.5),frameon=False)
    daily = df.groupby("Exam_Date").Average.mean()
    f.plot(daily.index.strftime("%d %b"),daily,marker="o",color=TEAL)
    f.tick_params(axis="x",rotation=45,labelsize=8)
    f.set_ylabel("Average mark")
    save(fig,"dashboard.png")

    fig, axes = plt.subplots(1,2,figsize=(9,5),constrained_layout=True)
    for ax, col, title in zip(axes,[HOURS,"Statistics"],["Weekly study hours","Statistics marks"]):
        ax.boxplot([raw.drop_duplicates()[col].dropna(),df[col]])
        ax.set_xticks([1,2],["Before","After"])
        ax.set_title(title,weight="bold")
    save(fig,"outliers.png")


def report(df):
    fig = plt.figure(figsize=(9,12))
    def block(x,y,w,h,color):
        fig.add_artist(Rectangle((x,y),w,h,transform=fig.transFigure,color=color,zorder=-1))
    def label(x,y,text,size=12,color=NAVY,bold=False):
        fig.text(x,y,text,fontsize=size,color=color,weight="bold" if bold else "normal",va="center")

    block(0,.825,1,.175,NAVY)
    label(.065,.957,"EXAM ANALYSIS    /    NOVEMBER 2025",11,"#83DFCA",True)
    label(.065,.904,"Student performance",30,"white",True)
    label(.065,.857,"Five subjects across five departments",14,"white")
    block(0,.72,1,.105,PALE)
    for x,value,title in [(.065,str(len(df)),"Students"),(.37,f"{df.Average.mean():.2f} / 100","Mean score"),
                          (.71,f"{(df.Result=='Pass').mean():.1%}","Pass rate")]:
        label(x,.785,value,21,TEAL,True)
        label(x,.747,title,11)
    dept = df.groupby("Department").Average.mean().sort_values(ascending=False)
    marks = df[SUBJECTS].mean()
    net = df.groupby("Internet_Access").Average.mean()
    low = df.Average < 40
    absent = df[ATT] < 65
    findings = [
        ("Attendance and marks tend to rise together",
         f"Attendance and average marks have a correlation of {df[ATT].corr(df.Average):.2f}.\nWeekly study time has a stronger correlation with marks ({df[HOURS].corr(df.Average):.2f})."),
        (f"{dept.index[0]} leads by {dept.iloc[0]-dept.iloc[1]:.2f} points",
         f"{dept.index[0]} averaged {dept.iloc[0]:.2f}, just ahead of {dept.index[1]} at {dept.iloc[1]:.2f}.\nOnly {dept.max()-dept.min():.2f} points separate the highest and lowest department means."),
        (f"{marks.idxmin()} has the lowest subject average",
         f"Students averaged {marks.min():.2f} in {marks.idxmin()} and {marks.max():.2f} in {marks.idxmax()}, the highest.\nA short {marks.idxmin()} review session could help identify difficult topics."),
        (f"Internet access groups differ by {net.Yes-net.No:.2f} points",
         f"Students with internet access averaged {net.Yes:.2f}. Those without averaged\n{net.No:.2f}. The comparison alone cannot explain the difference."),
        (f"{df.At_Risk.sum()} students meet the at-risk rule",
         f"{low.sum()} averaged below 40 and {absent.sum()} had attendance below 65%. "
         f"{(absent & low).sum()} met both\nconditions. Check attendance records and offer individual follow-up.")]
    for i,(title,body) in enumerate(findings):
        y = .674-i*.118
        label(.064,y,f"0{i+1}",14,TEAL,True)
        label(.135,y,title,15,NAVY,True)
        label(.135,y-.047,body,11.6)
        block(.065,y-.088,.87,.001,"#D7E4E9")
    label(.065,.078,"METHOD",10,TEAL,True)
    label(.065,.043,"Duplicate rows removed. Missing marks and attendance use column medians.\nEach subject has equal weight. An average of 40 or higher counts as a pass.",10)
    save(fig,"project_report.png")
