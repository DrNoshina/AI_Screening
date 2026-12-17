"""Checks reported in Section 7.6. Run from the repository root: python scripts/shortcut_check.py"""
import pandas as pd

geo = pd.read_csv('results/mirror_retrain/geometry_only_predictions.csv').set_index('uid')
pred = pd.read_csv('results/mirror_fix/predictions.csv')
dahf = pred[(pred.model == 'DAHF-Net') & (pred.version == 'original')].set_index('uid').loc[geo.index]

# 1) DAHF-Net (seed 42) on images that the mirrored-area classifier gets right or wrong
dahf_ok = dahf.pred == dahf.y_true
geo_ok = geo.pred == geo.y_true
print(f'Mirrored area alone: accuracy {geo_ok.mean():.3f}, wrong on {(~geo_ok).sum()} of {len(geo)} images')
print(f'DAHF-Net accuracy on these images: {dahf_ok[~geo_ok].mean():.3f}')
print(f'DAHF-Net accuracy on the other images: {dahf_ok[geo_ok].mean():.3f}')

# 2) Mean mirrored share of the test images by collection and label (0 = TD, 1 = ASD)
area = pd.read_csv('results/mirror_retrain/mirrored_area_all_images.csv').set_index('uid').loc[geo.index]
print(area.groupby(['dataset', 'label']).mirrored_share.mean().round(3).to_string())

# 3) Holm adjustment of the pooled McNemar tests of the retrained models
t = pd.read_csv('results/mirror_retrain/retrain_tests.csv')
t = t[t.eval_set == 'T1+T2'].sort_values('mcnemar_p').reset_index(drop=True)
t['p_holm'] = [min(1, p * (len(t) - i)) for i, p in enumerate(t.mcnemar_p)]
t['p_holm'] = t.p_holm.cummax()
print(t[['comparison', 'mcnemar_p', 'p_holm']].round(4).to_string(index=False))
