from pathlib import Path
import hashlib
import pandas as pd
import matplotlib.pyplot as plt
BASE = Path.cwd()
if not (BASE / 'data/customer_churn_sample.csv').exists():
    BASE = BASE / 'edvyro_task2'
OUT = BASE / 'outputs'
OUT.mkdir(exist_ok=True)
source = BASE / 'data/customer_churn_sample.csv'
raw = pd.read_csv(source)
print('Source: https://edvyro.in/datasets/customer_churn_sample.csv')
print('SHA256:', hashlib.sha256(source.read_bytes()).hexdigest())
print('Shape:', raw.shape)
print(raw.head().to_string(index=False))


profile = pd.DataFrame({'dtype': raw.dtypes.astype(str), 'missing': raw.isna().sum(),
                        'unique': raw.nunique(dropna=True)})
profile.to_csv(OUT / 'column_profile_raw.csv', index_label='column')
print(profile.to_string())
print('Exact duplicate rows:', int(raw.duplicated().sum()))
print('Repeated customer IDs:', int(raw.CustomerID.duplicated().sum()))
for col in raw.select_dtypes(include='object'):
    print(col, ':', dict(raw[col].value_counts(dropna=False)))


mapping = {'CustomerID':'customer_id','Gender':'gender','Age':'age',
 'TenureMonths':'tenure_months','SubscriptionType':'subscription_type',
 'MonthlyCharges':'monthly_charge','TotalCharges':'total_charge',
 'ContractType':'contract_type','SupportTickets':'support_tickets',
 'PaymentMethod':'payment_method','Churn':'churned'}
clean = raw.rename(columns=mapping).copy()
trimmed_cells = 0
for col in clean.select_dtypes(include='object'):
    trimmed_cells += int((clean[col] != clean[col].str.strip()).sum())
    clean[col] = clean[col].str.strip().replace('', pd.NA)
duplicates_removed = int(clean.duplicated().sum())
clean = clean.drop_duplicates().copy()
assert clean.customer_id.is_unique, 'Conflicting customer IDs require review'
assert not clean.isna().any().any(), 'Missing required values require review'
for col in ['age', 'tenure_months', 'support_tickets']:
    n = pd.to_numeric(clean[col], errors='raise')
    assert n.mod(1).eq(0).all(), f'Non-integer {col}'
    clean[col] = n.astype('int64')
for col in ['monthly_charge','total_charge']:
    clean[col] = pd.to_numeric(clean[col], errors='raise').astype('float64')
assert clean.customer_id.str.fullmatch(r'CUST-\d+').all()
assert clean.age.between(0,120).all()
assert clean[['tenure_months','support_tickets','monthly_charge','total_charge']].ge(0).all().all()
domains = {'gender': {'Female','Male'}, 'subscription_type': {'Basic','Pro','Enterprise'},
 'contract_type': {'Month-to-Month','One Year','Two Year'},
 'payment_method': {'Credit Card','Debit Card','Bank Transfer','UPI'}, 'churned': {'Yes','No'}}
for col, allowed in domains.items():
    assert clean[col].isin(allowed).all(), f'Unexpected {col}; review source values'
# Charge equality is an internal consistency observation, not a universal billing rule.
charge_difference = (clean.total_charge - clean.tenure_months * clean.monthly_charge).abs()
print('Rows retained:', len(clean), '| Removed exact duplicates:', duplicates_removed)
print('Whitespace cells changed:', trimmed_cells)
print('Rows differing from tenure × monthly charge by over INR 0.01:', int(charge_difference.gt(0.01).sum()))
print('Required missing values:', int(clean.isna().sum().sum()))
print('Validation checks passed.')
clean.to_csv(OUT / 'customer_churn_cleaned.csv', index=False, float_format='%.2f')
pd.DataFrame([
 {'action':'Rename columns','affected':len(mapping),'reason':'Consistent snake_case; values unchanged'},
 {'action':'Trim whitespace','affected':trimmed_cells,'reason':'Standardize strings'},
 {'action':'Remove exact duplicates','affected':duplicates_removed,'reason':'Prevent duplicate counting'},
 {'action':'Impute missing values','affected':0,'reason':'None present; no imputation'},
 {'action':'Remove/cap outliers','affected':0,'reason':'No evidence of invalid extremes'},
 {'action':'Delete conflicting IDs','affected':0,'reason':'No conflicts; assertion would stop on conflict'}
]).to_csv(OUT / 'cleaning_log.csv', index=False)


numeric = ['age','tenure_months','monthly_charge','total_charge','support_tickets']
stats = clean[numeric].describe().T
stats.to_csv(OUT / 'numeric_summary.csv', index_label='field')
print(stats.round(2).to_string())
outlier_rows=[]
for col in numeric:
    q1,q3 = clean[col].quantile([.25,.75]); iqr=q3-q1
    lo,hi=q1-1.5*iqr,q3+1.5*iqr
    flag=~clean[col].between(lo,hi)
    outlier_rows.append({'field':col,'lower_fence':lo,'upper_fence':hi,'flagged_count':int(flag.sum())})
outliers=pd.DataFrame(outlier_rows)
print('\nIQR screening:\n', outliers.round(2).to_string(index=False))
outliers.to_csv(OUT / 'outlier_screen.csv', index=False)


is_churn = clean.churned.eq('Yes')
print(f'Customers: {len(clean)}; churned: {is_churn.sum()}; retained: {(~is_churn).sum()}')
print(f'Churn: {is_churn.mean():.2%}; retained share: {(~is_churn).mean():.2%}')
print(f'Recorded monthly charges of churned customers: INR {clean.loc[is_churn,"monthly_charge"].sum():.2f}')
segments={}
for col in ['contract_type','subscription_type','payment_method']:
    t=clean.assign(churn_flag=is_churn.astype(int)).groupby(col, observed=True).agg(
        customers=('customer_id','size'), churned=('churn_flag','sum'))
    t['churn_rate_pct']=100*t.churned/t.customers
    segments[col]=t
    t.to_csv(OUT / f'churn_by_{col}.csv')
    print('\n'+col+'\n'+t.round(2).to_string())
means=clean.groupby('churned')[numeric].mean()
print('\nMeans by churn status:\n'+means.round(2).to_string())
means.to_csv(OUT / 'means_by_churn.csv')


plt.rcParams.update({'figure.dpi':120,'axes.spines.top':False,'axes.spines.right':False})
fig, axes=plt.subplots(1,3,figsize=(13,3.8))
for ax,col,label in zip(axes,numeric[1:3]+['support_tickets'],['Tenure (months)','Monthly charge (INR)','Support tickets (previous 90 days)']):
    ax.hist(clean[col],bins=6,color='#287D8E',edgecolor='white')
    ax.set(xlabel=label,ylabel='Customers',title=label.split(' (')[0])
fig.suptitle('Customer distributions · 15 synthetic records',fontweight='bold')
fig.tight_layout(); fig.savefig(OUT / 'distributions.png',bbox_inches='tight'); plt.show()
fig,axes=plt.subplots(1,2,figsize=(12,4.3))
t=segments['contract_type']
bars=axes[0].bar(t.index,t.churn_rate_pct,color='#C35A36')
for bar,(_,r) in zip(bars,t.iterrows()):
    axes[0].text(bar.get_x()+bar.get_width()/2,bar.get_height()+3,f'{int(r.churned)}/{int(r.customers)}',ha='center')
axes[0].set(ylim=(0,118),ylabel='Observed churn (%)',title='Churn by contract · numerator / denominator')
for status,color in [('No','#287D8E'),('Yes','#C35A36')]:
    s=clean[clean.churned.eq(status)]
    axes[1].scatter(s.tenure_months,s.support_tickets,s=65,color=color,label='Churn: '+status)
axes[1].set(xlabel='Tenure (months)',ylabel='Support tickets (previous 90 days)',title='Tenure and support demand')
axes[1].legend(); fig.tight_layout(); fig.savefig(OUT / 'churn_patterns.png',bbox_inches='tight'); plt.show()
