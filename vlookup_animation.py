import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, FFMpegWriter
from matplotlib.patches import FancyBboxPatch, Rectangle
from pathlib import Path

rows = [['101','Keyboard','Electronics','$45.00'],['102','Mouse','Electronics','$25.00'],['103','Monitor','Electronics','$249.00'],['104','Desk','Furniture','$180.00'],['105','Chair','Furniture','$120.00']]
fig, ax = plt.subplots(figsize=(8,10),dpi=90)
fig.patch.set_facecolor('#eaf1f5')
ax.set_xlim(0,100); ax.set_ylim(0,125); ax.axis('off')

def box(x,y,w,h,c,edge='none',r=1.5):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f'round,pad=0,rounding_size={r}',facecolor=c,edgecolor=edge,linewidth=1.4))
def txt(x,y,s,size=14,color='#152b3b',weight='normal',ha='left'):
    ax.text(x,y,s,fontsize=size,color=color,weight=weight,ha=ha,va='center')

def draw(frame):
    ax.clear(); ax.set_xlim(0,100); ax.set_ylim(0,125); ax.axis('off')
    t=frame/8; stage=min(int(t//3),5); p=(t%3)/3
    box(3,3,94,119,'white'); box(3,110,94,12,'#107c41')
    txt(7,117,'X',26,'white','bold'); txt(15,117,'Excel  /  Formula Lab',19,'white','bold')
    txt(7,105,'How VLOOKUP works',26,weight='bold'); txt(7,99,'Find a product price by its ID',15,'#536779')
    box(7,88,86,7,'#edf5f0','#c6ded0'); txt(9,91.5,'fx',16,'#107c41','bold')
    parts=[('=VLOOKUP(', '#263b49'),('103','#0078d4'),(',A2:D6','#107c41'),(',4','#a04ac5'),(',FALSE','#c45b14'),(')','#263b49')]
    x=16
    for i,(s,c) in enumerate(parts):
        txt(x,91.5,s,13,c,'bold'); x+=len(s)*1.86
    xs=[12,28,51,75,93]; top=79; rh=6.5
    for j,l in enumerate('ABCD'): txt((xs[j]+xs[j+1])/2,83,l,12,'#657787','bold','center')
    for i,row in enumerate([['ID','Product','Category','Price']]+rows):
        y=top-i*rh; txt(8,y-rh/2,str(i+1),11,'#657787',ha='center')
        for j,v in enumerate(row):
            c='#107c41' if i==0 else ('#f1f7f4' if i%2 else 'white')
            if i>0 and stage==1: c='#dcefe4'
            if stage==2 and j==0 and i==min(3,1+int(p*3)): c='#a9d8ff'
            if stage>=3 and i==3: c='#ccebd7'
            if stage>=4 and i==3 and j==3: c='#ffe09a'
            ax.add_patch(Rectangle((xs[j],y-rh),xs[j+1]-xs[j],rh,facecolor=c,edgecolor='#c5d5d0',linewidth=.8))
            txt((xs[j]+xs[j+1])/2,y-rh/2,v,11,'white' if i==0 else '#17372b','bold' if i==0 or (stage>=3 and i==3) else 'normal','center')
    if stage==1: ax.add_patch(Rectangle((12,40),81,32.5,fill=False,edgecolor='#107c41',linewidth=2.8))
    if stage>=3:
        ax.add_patch(Rectangle((12,53),16,6.5,fill=False,edgecolor='#0078d4',linewidth=2.8))
    if stage==4:
        x=20+(84-20)*min(p*1.5,1); ax.annotate('',xy=(x,52),xytext=(20,52),arrowprops=dict(arrowstyle='->',color='#a04ac5',lw=3))
    titles=['Enter the lookup value','Select the table range','Search the first column','Exact match found!','Move to column 4','Return the result']
    details=['103 is the product ID to find.','A2:D6 contains the product data.','Compare IDs until 103 is found.','FALSE requires an exact match.','Count columns from the left: A, B, C, D.','The price of the monitor is $249.00.']
    colors=['#0078d4','#107c41','#0078d4','#107c41','#a04ac5','#107c41']
    box(7,22,86,14,'#eef4fa'); txt(10,32,f'STEP {stage+1} / 6',11,colors[stage],'bold'); txt(10,27.8,titles[stage],20,weight='bold'); txt(10,24,details[stage],12)
    box(7,9,86,10,'#153b32'); txt(11,14,'LOOKUP RESULT',12,'#b7e6cc','bold'); txt(89,14,rows[2][3] if stage==5 else '...',23,'#ffffff','bold','right')
    for i in range(6): box(7+i*14.5,5,13,0.8,colors[stage] if i<=stage else '#dce4e9',r=.3)

if __name__=='__main__':
    ani=FuncAnimation(fig,draw,frames=144,interval=1000/8,repeat=True)
    ani.save(Path(__file__).with_name('vlookup_animation.mp4'),writer=FFMpegWriter(fps=8,codec='libx264',extra_args=['-pix_fmt','yuv420p','-crf','20']))
