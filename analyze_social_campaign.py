
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('social_campaign_sample.csv')

df['ctr'] = df['clicks'] / df['impressions']
df['cpc'] = df['spend'] / df['clicks']
df['cpm'] = (df['spend'] / df['impressions']) * 1000
df['conversion_rate'] = df['conversions'] / df['clicks']
df['roi'] = (df['revenue'] - df['spend']) / df['spend']

df.to_csv('social_campaign_enriched.csv', index=False)

pivot_platform = df.groupby('platform').agg({
    'impressions':'sum',
    'clicks':'sum',
    'spend':'sum',
    'conversions':'sum',
    'revenue':'sum'
}).reset_index()
pivot_platform.to_csv('agg_by_platform.csv', index=False)

pivot_campaign = df.groupby('campaign').agg({
    'impressions':'sum',
    'clicks':'sum',
    'spend':'sum',
    'conversions':'sum',
    'revenue':'sum'
}).reset_index()
pivot_campaign.to_csv('agg_by_campaign.csv', index=False)

plt.figure()
pivot_platform.plot(x='platform', y='spend', kind='bar')
plt.title('Spend by Platform')
plt.savefig('spend_by_platform.png')

plt.figure()
pivot_platform.plot(x='platform', y='revenue', kind='bar')
plt.title('Revenue by Platform')
plt.savefig('revenue_by_platform.png')

print("Processing complete.")
