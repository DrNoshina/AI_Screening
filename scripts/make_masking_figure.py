import pandas as pd,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':'serif','font.serif':['Liberation Serif'],'mathtext.fontset':'stix','font.size':8,'axes.labelsize':8,'xtick.labelsize':7,'ytick.labelsize':7,'legend.fontsize':7,'axes.linewidth':.6,'axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42})
m=pd.read_csv('results/mirror_fix/masking_metrics.csv'); m=m[m.eval_set=='T1+T2'].set_index(['version','model'])
M=['DAHF-Net','ERM convnext','ERM facenet','ERM swin','ERM deit','A1 w/o CDSM','A2 w/o DANN','Edge student (FP32)','Edge student (INT8 ONNX)']
L=['DAHF-Net','ERM\nConvNeXt\nTiny','ERM\nInception\nResNet V1','ERM\nSwin Tiny','ERM\nDeiT III\nSmall','A1: without\nCDSM','A2: without\ndomain\nclassifier','Student,\nPyTorch\nFP32','Student,\nfirst ONNX\nINT8']
V=[('original','Original','#2a78d6'),('mirror_removed','Mirrored removed','#6250d6'),('face_only','Face only','#1baf7a'),('background_only','Background only','#eb6834'),('mirror_only','Mirrored only','#eda100')]
x=np.arange(9);w=.165
f,A=plt.subplots(2,1,figsize=(7.2,4.4),sharex=True)
for ax,k,l in zip(A,['accuracy','auc'],['Pooled accuracy','Pooled AUC']):
    for i,(v,n,c) in enumerate(V):
        r=m.loc[v].loc[M]
        ax.bar(x+(i-2)*w,r[k],w*.92,color=c,label=n,yerr=[r[k]-r[k+'_ci_low'],r[k+'_ci_high']-r[k]],error_kw=dict(lw=.6,capsize=1.2))
    ax.axhline(.5,color='#52514e',ls='--',lw=.8); ax.set_ylim(.3,1.02); ax.set_ylabel(l); ax.grid(axis='y',alpha=.25,lw=.5); ax.set_axisbelow(True)
A[0].legend(frameon=False,ncol=5,loc='upper center',bbox_to_anchor=(.5,1.2)); A[1].set_xticks(x,L,fontsize=6.5)
f.savefig('figures/RevFig_A4_background_masking_corrected.pdf',bbox_inches='tight')
