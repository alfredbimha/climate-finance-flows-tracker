"""
===============================================================================
PROJECT 14: Global Climate Finance Flows Tracker
===============================================================================
RESEARCH QUESTION:
    How have global climate finance flows evolved, and where are the gaps?
METHOD:
    Aggregate data from CPI/OECD/GCF, create interactive visualizations
DATA:
    Climate Policy Initiative Global Landscape data (aggregated)
===============================================================================
"""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings, os

warnings.filterwarnings('ignore')
sns.set_theme(style="whitegrid")
for d in ['output/figures','output/tables','data']:
    os.makedirs(d, exist_ok=True)

print("STEP 1: Building climate finance dataset...")

# CPI Global Landscape of Climate Finance data (published figures)
years = list(range(2013, 2024))
cpi_data = {
    'year': years,
    'total_bn': [342, 392, 437, 455, 510, 546, 571, 632, 653, 665, 1300],
    'mitigation_bn': [290, 335, 375, 390, 436, 467, 486, 539, 557, 568, 1100],
    'adaptation_bn': [22, 25, 28, 30, 34, 36, 40, 46, 49, 52, 63],
    'dual_bn': [30, 32, 34, 35, 40, 43, 45, 47, 47, 45, 137],
    'public_bn': [148, 172, 199, 210, 235, 253, 269, 303, 321, 340, 700],
    'private_bn': [194, 220, 238, 245, 275, 293, 302, 329, 332, 325, 600],
}

cf = pd.DataFrame(cpi_data)

# Regional breakdown (latest year shares)
regions = pd.DataFrame({
    'region': ['East Asia & Pacific','Western Europe','North America','South Asia',
               'Latin America','Sub-Saharan Africa','Middle East & N. Africa','Eastern Europe'],
    'share_pct': [46, 18, 14, 6, 5, 3, 2, 6],
    'need_gap_bn': [200, 50, 100, 300, 250, 350, 150, 100]
})

# Instrument breakdown
instruments = pd.DataFrame({
    'instrument': ['Project Debt','Market-rate Equity','Grants','Low-cost Debt',
                   'Balance Sheet','Unknown'],
    'share_pct': [40, 25, 10, 12, 8, 5]
})

# Sector breakdown
sectors = pd.DataFrame({
    'sector': ['Renewable Energy','Energy Efficiency','Transport','Land Use',
               'Water & Waste','Buildings','Industry','Agriculture'],
    'flow_bn': [495, 230, 170, 80, 40, 25, 15, 10],
    'need_bn': [650, 500, 400, 200, 150, 300, 250, 100]
})
sectors['gap_pct'] = ((sectors['need_bn'] - sectors['flow_bn'])/sectors['need_bn'] * 100).round(1)

cf.to_csv('data/climate_finance_flows.csv', index=False)
regions.to_csv('data/regional_breakdown.csv', index=False)
sectors.to_csv('data/sector_breakdown.csv', index=False)

print(f"  Climate finance data: {len(years)} years, ${cf['total_bn'].iloc[-1]}B latest")

print("\nSTEP 2: Creating visualizations...")

# Fig 1: Total flows over time (stacked area)
fig, ax = plt.subplots(figsize=(14, 7))
ax.fill_between(cf['year'], 0, cf['mitigation_bn'], alpha=0.7, color='#2ecc71', label='Mitigation')
ax.fill_between(cf['year'], cf['mitigation_bn'], cf['mitigation_bn']+cf['adaptation_bn'], 
                alpha=0.7, color='#3498db', label='Adaptation')
ax.fill_between(cf['year'], cf['mitigation_bn']+cf['adaptation_bn'], cf['total_bn'],
                alpha=0.7, color='#9b59b6', label='Dual Purpose')
ax.set_title('Global Climate Finance Flows ($ Billions)', fontweight='bold', fontsize=14)
ax.set_xlabel('Year'); ax.set_ylabel('$ Billions')
ax.legend(fontsize=11)
plt.tight_layout()
plt.savefig('output/figures/fig1_climate_finance_flows.png', dpi=150, bbox_inches='tight')
plt.close()

# Fig 2: Public vs Private
fig, ax = plt.subplots(figsize=(12, 6))
w = 0.35; x = np.arange(len(cf))
ax.bar(x-w/2, cf['public_bn'], w, label='Public', color='steelblue')
ax.bar(x+w/2, cf['private_bn'], w, label='Private', color='coral')
ax.set_xticks(x); ax.set_xticklabels(cf['year'], rotation=45)
ax.set_title('Public vs Private Climate Finance', fontweight='bold')
ax.set_ylabel('$ Billions'); ax.legend()
plt.tight_layout()
plt.savefig('output/figures/fig2_public_vs_private.png', dpi=150, bbox_inches='tight')
plt.close()

# Fig 3: Regional distribution
fig, axes = plt.subplots(1, 2, figsize=(14, 6))
axes[0].pie(regions['share_pct'], labels=regions['region'], autopct='%1.0f%%',
            colors=plt.cm.Set3(np.linspace(0, 1, len(regions))))
axes[0].set_title('Climate Finance by Region', fontweight='bold')

# Financing gap
axes[1].barh(regions['region'], regions['need_gap_bn'], color='#e74c3c', edgecolor='white')
axes[1].set_title('Climate Finance Gap by Region ($B)', fontweight='bold')
axes[1].set_xlabel('Financing Gap ($ Billions)')
plt.tight_layout()
plt.savefig('output/figures/fig3_regional.png', dpi=150, bbox_inches='tight')
plt.close()

# Fig 4: Sector flows vs needs
fig, ax = plt.subplots(figsize=(12, 7))
y = np.arange(len(sectors))
ax.barh(y-0.2, sectors['flow_bn'], 0.35, label='Current Flows', color='#2ecc71')
ax.barh(y+0.2, sectors['need_bn'], 0.35, label='Estimated Need', color='#e74c3c', alpha=0.7)
ax.set_yticks(y); ax.set_yticklabels(sectors['sector'])
ax.set_title('Climate Finance: Flows vs Needs by Sector', fontweight='bold')
ax.set_xlabel('$ Billions')
ax.legend()
plt.tight_layout()
plt.savefig('output/figures/fig4_sector_gap.png', dpi=150, bbox_inches='tight')
plt.close()

print("  COMPLETE!")
