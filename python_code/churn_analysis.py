

import os
import warnings
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
from matplotlib.gridspec import GridSpec
import seaborn as sns

warnings.filterwarnings('ignore')

# -- paths --
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
if os.path.exists(os.path.join(CURRENT_DIR, 'dataset')):
    BASE_DIR = CURRENT_DIR
else:
    BASE_DIR = os.path.dirname(CURRENT_DIR)
DATA_PATH = os.path.join(BASE_DIR, 'dataset', 'WA_Fn-UseC_-Telco-Customer-Churn.csv')
IMG_DIR = os.path.join(BASE_DIR, 'images')
os.makedirs(IMG_DIR, exist_ok=True)

# ============================================
# 1. LOAD & CLEAN
# ============================================
print("Loading dataset...")
df = pd.read_csv(DATA_PATH)

df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')
df['TotalCharges'] = df['TotalCharges'].fillna(df['TotalCharges'].median())
df['SeniorCitizen_Label'] = df['SeniorCitizen'].map({0: 'No', 1: 'Yes'})
df['Churn_Flag'] = (df['Churn'] == 'Yes').astype(int)

def tenure_grp(t):
    if t <= 12: return '0-12'
    elif t <= 24: return '13-24'
    elif t <= 36: return '25-36'
    elif t <= 48: return '37-48'
    elif t <= 60: return '49-60'
    else: return '60+'
df['TenureGroup'] = df['tenure'].apply(tenure_grp)

# stats
total = len(df)
churned = int(df['Churn_Flag'].sum())
retained = total - churned
churn_rate = churned / total * 100
retention_rate = 100 - churn_rate
avg_monthly = df['MonthlyCharges'].mean()
avg_tenure = df['tenure'].mean()
avg_total = df['TotalCharges'].mean()

print(f"Total: {total}, Churned: {churned} ({churn_rate:.1f}%)")

# ============================================
# LIGHT THEME SETUP
# ============================================
BG_COLOR = '#F3F4F6' # Light gray background
CARD_BG = '#FFFFFF'  # White cards
GRID_COLOR = '#E5E7EB'
TEXT_COLOR = '#1F2937' # Dark text for headings
TEXT_MUTED = '#6B7280' # Gray text for labels
WHITE = '#FFFFFF'

# chart colors
C_RED = '#EF4444'
C_BLUE = '#3B82F6'
C_GREEN = '#10B981'
C_AMBER = '#F59E0B'
C_PURPLE = '#8B5CF6'
C_CYAN = '#06B6D4'
C_PINK = '#EC4899'
C_LIME = '#84CC16'

def save(fig, name):
    path = os.path.join(IMG_DIR, name)
    fig.savefig(path, dpi=180, bbox_inches='tight', pad_inches=0.4, facecolor=BG_COLOR)
    plt.close(fig)
    print(f"  Saved: {name}")

def style_ax(ax, title='', xlabel='', ylabel=''):
    """apply theme to an axis"""
    ax.set_facecolor(CARD_BG)
    ax.set_title(title, color=TEXT_COLOR, fontsize=11, fontweight='bold', pad=10, loc='left')
    ax.set_xlabel(xlabel, color=TEXT_MUTED, fontsize=8)
    ax.set_ylabel(ylabel, color=TEXT_MUTED, fontsize=8)
    ax.tick_params(colors=TEXT_MUTED, labelsize=8)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_color(GRID_COLOR)
    ax.spines['bottom'].set_color(GRID_COLOR)
    ax.grid(axis='y', color=GRID_COLOR, alpha=0.5, linewidth=0.5)
    for spine in ax.spines.values():
        spine.set_linewidth(0.5)

# ============================================
# IMAGE 1: MAIN CHURN DASHBOARD
# ============================================
print("\nGenerating Dashboard Image 1...")

fig = plt.figure(figsize=(16, 10), facecolor=BG_COLOR)
gs = GridSpec(3, 3, figure=fig, hspace=0.45, wspace=0.3,
             top=0.82, bottom=0.05, left=0.05, right=0.97)

# ── HEADER: Title + KPIs ──
fig.text(0.5, 0.96, 'CUSTOMER RETENTION & CHURN ANALYSIS DASHBOARD',
         ha='center', va='center', fontsize=18, fontweight='bold',
         color=TEXT_COLOR, fontfamily='sans-serif')

# KPI boxes
kpi_data = [
    ('Total Customers', f'{total/1000:.2f}k', C_CYAN),
    ('Churn Rate', f'{churn_rate:.2f}%', C_RED),
    ('Avg Monthly Charges', f'${avg_monthly:.1f}', C_GREEN),
]

for i, (label, value, color) in enumerate(kpi_data):
    x_pos = 0.18 + i * 0.32
    fig.text(x_pos, 0.90, label, ha='center', va='center',
             fontsize=9, color=TEXT_MUTED, fontweight='500')
    fig.text(x_pos, 0.86, value, ha='center', va='center',
             fontsize=22, color=color, fontweight='bold')

# ── ROW 1 ──

# 1. Churn by Contract Type (grouped bar)
ax1 = fig.add_subplot(gs[0, 0])
contract_ct = pd.crosstab(df['Contract'], df['Churn'])
contract_order = ['Month-to-month', 'One year', 'Two year']
contract_ct = contract_ct.reindex(contract_order, fill_value=0)
x_pos1 = np.arange(len(contract_order))
w1 = 0.35
bars_stayed = ax1.bar(x_pos1 - w1/2, contract_ct['No'], w1, color=C_BLUE, edgecolor='none', label='Stayed')
bars_churned = ax1.bar(x_pos1 + w1/2, contract_ct['Yes'], w1, color=C_RED, edgecolor='none', label='Churned')
ax1.set_xticks(x_pos1)
ax1.set_xticklabels(contract_order, fontsize=7, color=TEXT_MUTED, rotation=15)
style_ax(ax1, title='Churn by Contract Type')
ax1.legend(fontsize=7, frameon=False, labelcolor=TEXT_MUTED)
for b in bars_stayed:
    ax1.text(b.get_x() + b.get_width()/2., b.get_height() + 25, str(int(b.get_height())), ha='center', fontsize=7, color=TEXT_COLOR)
for b in bars_churned:
    ax1.text(b.get_x() + b.get_width()/2., b.get_height() + 25, str(int(b.get_height())), ha='center', fontsize=7, color=TEXT_COLOR, fontweight='bold')

# 2. Charges vs Tenure (scatter)
ax2 = fig.add_subplot(gs[0, 1])
stayed = df[df['Churn'] == 'No']
churned_df = df[df['Churn'] == 'Yes']
ax2.scatter(stayed['tenure'], stayed['MonthlyCharges'], c=C_GREEN, alpha=0.3, s=8, edgecolors='none')
ax2.scatter(churned_df['tenure'], churned_df['MonthlyCharges'], c=C_RED, alpha=0.5, s=8, edgecolors='none')
style_ax(ax2, title='Charges vs Tenure')
ax2.grid(False)

# 3. Churn by Internet Service (stacked bar)
ax3 = fig.add_subplot(gs[0, 2])
internet_ct = pd.crosstab(df['InternetService'], df['Churn'])
internet_order = ['DSL', 'Fiber optic', 'No']
internet_ct = internet_ct.reindex(internet_order, fill_value=0)
x_pos3 = np.arange(len(internet_order))
bars_i_no = ax3.bar(x_pos3, internet_ct['No'], color=C_BLUE, width=0.55, edgecolor='none', label='Stayed')
bars_i_yes = ax3.bar(x_pos3, internet_ct['Yes'], bottom=internet_ct['No'], color=C_RED, width=0.55, edgecolor='none', label='Churned')
ax3.set_xticks(x_pos3)
ax3.set_xticklabels(internet_order, fontsize=7, color=TEXT_MUTED)
style_ax(ax3, title='Churn by Internet Service')
ax3.legend(fontsize=7, frameon=False, labelcolor=TEXT_MUTED)
for i in range(len(internet_order)):
    total_val = internet_ct.loc[internet_order[i], 'No'] + internet_ct.loc[internet_order[i], 'Yes']
    yes_val = internet_ct.loc[internet_order[i], 'Yes']
    ax3.text(i, total_val + 25, f"{total_val}", ha='center', fontsize=7, color=TEXT_COLOR)
    ax3.text(i, internet_ct.loc[internet_order[i], 'No'] + yes_val/2, f"{(yes_val/total_val*100):.1f}%", ha='center', va='center', fontsize=7, color='white', fontweight='bold')

# ── ROW 2 ──

# 4. Churn by Payment Method (grouped bar)
ax4 = fig.add_subplot(gs[1, 0])
pay_ct = pd.crosstab(df['PaymentMethod'], df['Churn'])
pay_order = ['Credit card (automatic)', 'Bank transfer (automatic)', 'Mailed check', 'Electronic check']
pay_ct = pay_ct.reindex(pay_order, fill_value=0)
x_pos4 = np.arange(len(pay_order))
w4 = 0.35
bars_p_no = ax4.bar(x_pos4 - w4/2, pay_ct['No'], w4, color=C_BLUE, edgecolor='none', label='Stayed')
bars_p_yes = ax4.bar(x_pos4 + w4/2, pay_ct['Yes'], w4, color=C_RED, edgecolor='none', label='Churned')
ax4.set_xticks(x_pos4)
short_pay = ['Credit Card\n(Auto)', 'Bank Transfer\n(Auto)', 'Mailed\nCheck', 'Electronic\nCheck']
ax4.set_xticklabels(short_pay, fontsize=7, color=TEXT_MUTED)
style_ax(ax4, title='Churn by Payment Method')
ax4.legend(fontsize=7, frameon=False, labelcolor=TEXT_MUTED)
for b in bars_p_no:
    ax4.text(b.get_x() + b.get_width()/2., b.get_height() + 15, str(int(b.get_height())), ha='center', fontsize=6, color=TEXT_COLOR)
for b in bars_p_yes:
    ax4.text(b.get_x() + b.get_width()/2., b.get_height() + 15, str(int(b.get_height())), ha='center', fontsize=6, color=TEXT_COLOR, fontweight='bold')

# 5. Senior Citizen Churn (grouped bar)
ax5 = fig.add_subplot(gs[1, 1])
senior_ct = pd.crosstab(df['SeniorCitizen_Label'], df['Churn'])
senior_order = ['No', 'Yes']
senior_ct = senior_ct.reindex(senior_order, fill_value=0)
x_pos5 = np.arange(len(senior_order))
w5 = 0.35
bars_s_no = ax5.bar(x_pos5 - w5/2, senior_ct['No'], w5, color=C_BLUE, edgecolor='none', label='Stayed')
bars_s_yes = ax5.bar(x_pos5 + w5/2, senior_ct['Yes'], w5, color=C_RED, edgecolor='none', label='Churned')
ax5.set_xticks(x_pos5)
ax5.set_xticklabels(['Non-Senior', 'Senior'], fontsize=8, color=TEXT_MUTED)
style_ax(ax5, title='Senior Citizen Churn')
ax5.legend(fontsize=7, frameon=False, labelcolor=TEXT_MUTED)
for b in bars_s_no:
    ax5.text(b.get_x() + b.get_width()/2., b.get_height() + 30, str(int(b.get_height())), ha='center', fontsize=7, color=TEXT_COLOR)
for b in bars_s_yes:
    ax5.text(b.get_x() + b.get_width()/2., b.get_height() + 30, str(int(b.get_height())), ha='center', fontsize=7, color=TEXT_COLOR, fontweight='bold')

# 6. Overall Churn Distribution (donut)
ax6 = fig.add_subplot(gs[1, 2])
colors_dist = [C_BLUE, C_RED]
wedges, texts, autotexts = ax6.pie(
    [retained, churned], labels=None, colors=colors_dist,
    autopct='%1.1f%%', startangle=90, pctdistance=0.75,
    wedgeprops={'width': 0.4, 'linewidth': 2, 'edgecolor': CARD_BG}
)
for t in autotexts:
    t.set_fontsize(9)
    t.set_color(WHITE)
    t.set_fontweight('bold')
ax6.legend(['Stayed', 'Churned'], loc='center', bbox_to_anchor=(0.5, 0.5),
           fontsize=7, frameon=False, labelcolor=TEXT_MUTED)
ax6.set_title('Overall Churn Distribution', color=TEXT_COLOR, fontsize=11, fontweight='bold', pad=10, loc='left')
ax6.set_facecolor(CARD_BG)

# ── ROW 3 ──

# 7. Gender churn comparison
ax7 = fig.add_subplot(gs[2, 0])
gender_ct = pd.crosstab(df['gender'], df['Churn'])
x_pos = np.arange(len(gender_ct.index))
w = 0.3
bars_no = ax7.bar(x_pos - w/2, gender_ct['No'], w, color=C_BLUE, edgecolor='none', label='Stayed')
bars_yes = ax7.bar(x_pos + w/2, gender_ct['Yes'], w, color=C_RED, edgecolor='none', label='Churned')
ax7.set_xticks(x_pos)
ax7.set_xticklabels(gender_ct.index, fontsize=9, color=TEXT_MUTED)
style_ax(ax7, title='Gender vs Churn')
ax7.legend(fontsize=7, frameon=False, labelcolor=TEXT_MUTED)

# 8. Partner & Dependents churn rate
ax8 = fig.add_subplot(gs[2, 1])
partner_rate = df.groupby('Partner')['Churn_Flag'].mean() * 100
dep_rate = df.groupby('Dependents')['Churn_Flag'].mean() * 100
x_pos2 = np.arange(2)
w2 = 0.3
bars_p = ax8.bar(x_pos2 - w2/2, [partner_rate['No'], partner_rate['Yes']], w2,
                 color=C_PINK, edgecolor='none', label='Partner')
bars_d = ax8.bar(x_pos2 + w2/2, [dep_rate['No'], dep_rate['Yes']], w2,
                 color=C_CYAN, edgecolor='none', label='Dependents')
ax8.set_xticks(x_pos2)
ax8.set_xticklabels(['No', 'Yes'], fontsize=9, color=TEXT_MUTED)
style_ax(ax8, title='Partner/Dependents Churn Rate %')
ax8.legend(fontsize=7, frameon=False, labelcolor=TEXT_MUTED)
for bar in list(bars_p) + list(bars_d):
    h = bar.get_height()
    ax8.text(bar.get_x() + bar.get_width()/2., h + 0.5,
             f'{h:.1f}%', ha='center', fontsize=7, color=TEXT_COLOR, fontweight='bold')

# 9. Churn rate by contract (percentage view)
ax9 = fig.add_subplot(gs[2, 2])
contract_rates = df.groupby('Contract')['Churn_Flag'].mean().reindex(contract_order) * 100
bars9 = ax9.bar(range(len(contract_rates)), contract_rates.values,
                color=[C_RED, C_AMBER, C_GREEN], width=0.55, edgecolor='none')
ax9.set_xticks(range(len(contract_rates)))
ax9.set_xticklabels(contract_order, fontsize=7, color=TEXT_MUTED, rotation=15)
style_ax(ax9, title='Churn Rate % by Contract')
for bar, val in zip(bars9, contract_rates.values):
    ax9.text(bar.get_x() + bar.get_width()/2., bar.get_height() + 0.5,
             f'{val:.1f}%', ha='center', fontsize=9, color=TEXT_COLOR, fontweight='bold')

save(fig, 'dashboard_churn_analysis.png')


# ============================================
# IMAGE 2: RETENTION & LIFETIME DASHBOARD
# ============================================
print("Generating Dashboard Image 2...")

fig2 = plt.figure(figsize=(16, 10), facecolor=BG_COLOR)
gs2 = GridSpec(3, 3, figure=fig2, hspace=0.45, wspace=0.3,
              top=0.82, bottom=0.05, left=0.05, right=0.97)

# ── HEADER ──
fig2.text(0.5, 0.96, 'RETENTION DRIVERS & CUSTOMER LIFETIME DASHBOARD',
          ha='center', va='center', fontsize=18, fontweight='bold',
          color=TEXT_COLOR, fontfamily='sans-serif')

# KPIs
kpi2 = [
    ('Retained', f'{retained:,}', C_GREEN),
    ('Retention Rate', f'{retention_rate:.1f}%', C_GREEN),
    ('Avg Tenure', f'{avg_tenure:.1f} mo', C_CYAN),
]
for i, (label, value, color) in enumerate(kpi2):
    x_pos = 0.18 + i * 0.32
    fig2.text(x_pos, 0.90, label, ha='center', fontsize=9, color=TEXT_MUTED, fontweight='500')
    fig2.text(x_pos, 0.86, value, ha='center', fontsize=22, color=color, fontweight='bold')

# ── ROW 1 ──

# 1. Tenure Group Distribution
ax21 = fig2.add_subplot(gs2[0, 0])
tenure_order = ['0-12', '13-24', '25-36', '37-48', '49-60', '60+']
tg_counts = df.groupby('TenureGroup').size().reindex(tenure_order, fill_value=0)
bars21 = ax21.bar(range(len(tg_counts)), tg_counts.values,
                  color=[C_RED, C_AMBER, C_AMBER, C_GREEN, C_GREEN, C_CYAN], width=0.6, edgecolor='none')
ax21.set_xticks(range(len(tg_counts)))
ax21.set_xticklabels(tenure_order, fontsize=8, color=TEXT_MUTED)
style_ax(ax21, title='Customers by Tenure Group')
for bar, val in zip(bars21, tg_counts.values):
    ax21.text(bar.get_x() + bar.get_width()/2., bar.get_height() + 15,
             str(val), ha='center', fontsize=8, color=TEXT_COLOR, fontweight='bold')

# 2. Churn Rate by Tenure (line chart)
ax22 = fig2.add_subplot(gs2[0, 1])
tenure_churn = df.groupby('TenureGroup')['Churn_Flag'].mean().reindex(tenure_order) * 100
ax22.plot(range(len(tenure_churn)), tenure_churn.values, color=C_RED,
          linewidth=2.5, marker='o', markersize=7, markerfacecolor=CARD_BG,
          markeredgecolor=C_RED, markeredgewidth=2, zorder=3)
ax22.fill_between(range(len(tenure_churn)), tenure_churn.values, alpha=0.15, color=C_RED)
ax22.set_xticks(range(len(tenure_churn)))
ax22.set_xticklabels(tenure_order, fontsize=8, color=TEXT_MUTED)
style_ax(ax22, title='Churn Rate % by Tenure')
for i, val in enumerate(tenure_churn.values):
    ax22.text(i, val + 1.5, f'{val:.1f}%', ha='center', fontsize=7, color=C_RED, fontweight='bold')

# 3. Paperless Billing
ax23 = fig2.add_subplot(gs2[0, 2])
bill_churn = df.groupby('PaperlessBilling')['Churn_Flag'].mean() * 100
bars23 = ax23.bar(['No', 'Yes'], bill_churn.values,
                  color=[C_GREEN, C_RED], width=0.45, edgecolor='none')
style_ax(ax23, title='Paperless Billing Churn %')
for bar, val in zip(bars23, bill_churn.values):
    ax23.text(bar.get_x() + bar.get_width()/2., bar.get_height() + 0.5,
             f'{val:.1f}%', ha='center', fontsize=10, color=TEXT_COLOR, fontweight='bold')

# ── ROW 2 ──

# 4. Service Adoption (security, support, backup, protection)
ax24 = fig2.add_subplot(gs2[1, 0])
services = ['OnlineSecurity', 'TechSupport', 'OnlineBackup', 'DeviceProtection']
short_svc = ['Security', 'Tech\nSupport', 'Backup', 'Device\nProtect']
svc_yes = [df[df[s]=='Yes']['Churn_Flag'].mean()*100 for s in services]
svc_no = [df[df[s]=='No']['Churn_Flag'].mean()*100 for s in services]
x_svc = np.arange(len(services))
w_svc = 0.3
ax24.bar(x_svc - w_svc/2, svc_yes, w_svc, color=C_GREEN, edgecolor='none', label='Subscribed')
ax24.bar(x_svc + w_svc/2, svc_no, w_svc, color=C_RED, edgecolor='none', label='Not Subscribed')
ax24.set_xticks(x_svc)
ax24.set_xticklabels(short_svc, fontsize=7, color=TEXT_MUTED)
style_ax(ax24, title='Service Adoption vs Churn %')
ax24.legend(fontsize=7, frameon=False, labelcolor=TEXT_MUTED, loc='upper left')

# 5. Monthly Charges Distribution
ax25 = fig2.add_subplot(gs2[1, 1])
ax25.hist(df[df['Churn']=='No']['MonthlyCharges'], bins=25, alpha=0.6, color=C_BLUE,
          edgecolor='none', label='Stayed')
ax25.hist(df[df['Churn']=='Yes']['MonthlyCharges'], bins=25, alpha=0.7, color=C_RED,
          edgecolor='none', label='Churned')
style_ax(ax25, title='Monthly Charges Distribution')
ax25.legend(fontsize=7, frameon=False, labelcolor=TEXT_MUTED)

# 6. Total Charges Box
ax26 = fig2.add_subplot(gs2[1, 2])
bp_data = [df[df['Churn']=='No']['TotalCharges'], df[df['Churn']=='Yes']['TotalCharges']]
bp = ax26.boxplot(bp_data, labels=['Stayed', 'Churned'], patch_artist=True, widths=0.4,
                  boxprops=dict(linewidth=0.5), whiskerprops=dict(color=TEXT_MUTED),
                  capprops=dict(color=TEXT_MUTED), medianprops=dict(color=TEXT_COLOR, linewidth=1.5),
                  flierprops=dict(marker='.', markersize=2, markerfacecolor=TEXT_MUTED))
bp['boxes'][0].set_facecolor(C_BLUE)
bp['boxes'][0].set_alpha(0.7)
bp['boxes'][1].set_facecolor(C_RED)
bp['boxes'][1].set_alpha(0.7)
style_ax(ax26, title='Total Charges Comparison')

# ── ROW 3 ──

# 7. Customer Lifetime Scatter (full width style)
ax27 = fig2.add_subplot(gs2[2, 0:2])
ax27.scatter(stayed['tenure'], stayed['TotalCharges'], s=stayed['MonthlyCharges']*0.4,
             c=C_GREEN, alpha=0.2, edgecolors='none', label='Stayed')
ax27.scatter(churned_df['tenure'], churned_df['TotalCharges'], s=churned_df['MonthlyCharges']*0.4,
             c=C_RED, alpha=0.45, edgecolors='none', label='Churned')
style_ax(ax27, title='Customer Lifetime Value (Bubble = Monthly Charges)', xlabel='Tenure (months)', ylabel='Total Charges ($)')
ax27.legend(fontsize=8, frameon=False, labelcolor=TEXT_MUTED, loc='upper left')
ax27.grid(True, color=GRID_COLOR, alpha=0.3)

# 8. Streaming services
ax28 = fig2.add_subplot(gs2[2, 2])
stream_svcs = ['StreamingTV', 'StreamingMovies', 'PhoneService', 'MultipleLines']
stream_short = ['Streaming\nTV', 'Streaming\nMovies', 'Phone\nService', 'Multiple\nLines']
stream_yes = [df[df[s]=='Yes']['Churn_Flag'].mean()*100 for s in stream_svcs]
bars28 = ax28.bar(range(len(stream_svcs)), stream_yes,
                  color=[C_PURPLE, C_PINK, C_CYAN, C_LIME], width=0.55, edgecolor='none')
ax28.set_xticks(range(len(stream_svcs)))
ax28.set_xticklabels(stream_short, fontsize=7, color=TEXT_MUTED)
style_ax(ax28, title='Churn % by Other Services')
for bar, val in zip(bars28, stream_yes):
    ax28.text(bar.get_x() + bar.get_width()/2., bar.get_height() + 0.3,
             f'{val:.1f}%', ha='center', fontsize=8, color=TEXT_COLOR, fontweight='bold')

save(fig2, 'dashboard_retention_lifetime.png')


# ============================================
# FULL ANALYSIS CONSOLE PRINTOUT & DONE
# ============================================
print("\n" + "="*70)
print("              TELCO CUSTOMER CHURN ANALYSIS & RETENTION REPORT         ")
print("="*70)
print(f"  Total Analyzed Customers : {total:,}")
print(f"  Retained Customers       : {retained:,} ({retention_rate:.1f}%)")
print(f"  Churned Customers        : {churned:,} ({churn_rate:.1f}%)")
print(f"  Average Customer Tenure  : {avg_tenure:.1f} months")
print(f"  Average Monthly Billing  : ${avg_monthly:.2f} / month")
print(f"  Average Total Billing    : ${avg_total:.2f}")

print("\n" + "-"*70)
print("  1. CONTRACT TYPE ANALYSIS (Single Strongest Churn Predictor)")
print("-"*70)
contract_totals = df.groupby('Contract').size()
for c in contract_order:
    c_churn = df[(df['Contract'] == c) & (df['Churn'] == 'Yes')].shape[0]
    c_total = contract_totals[c]
    c_rate = c_churn / c_total * 100
    print(f"    {c:<15} : Churn Rate = {c_rate:.1f}% | Total = {c_total:,} (Churned = {c_churn:,})")

print("\n" + "-"*70)
print("  2. INTERNET SERVICE ANALYSIS (Value vs Cost Check)")
print("-"*70)
internet_totals = df.groupby('InternetService').size()
for i_srv in ['DSL', 'Fiber optic', 'No']:
    i_churn = df[(df['InternetService'] == i_srv) & (df['Churn'] == 'Yes')].shape[0]
    i_total = internet_totals[i_srv]
    i_rate = i_churn / i_total * 100
    print(f"    {i_srv:<15} : Churn Rate = {i_rate:.1f}% | Total = {i_total:,} (Churned = {i_churn:,})")

print("\n" + "-"*70)
print("  3. PAYMENT METHOD ANALYSIS (Auto-Pay Friction Check)")
print("-"*70)
pay_totals = df.groupby('PaymentMethod').size()
for p in pay_totals.index:
    p_churn = df[(df['PaymentMethod'] == p) & (df['Churn'] == 'Yes')].shape[0]
    p_total = pay_totals[p]
    p_rate = p_churn / p_total * 100
    print(f"    {p:<30} : Churn Rate = {p_rate:.1f}% | Total = {p_total:,}")

print("\n" + "-"*70)
print("  4. TENURE COHORT ANALYSIS (First Year onboarding window)")
print("-"*70)
tenure_totals = df.groupby('TenureGroup').size()
for tg in tenure_order:
    tg_churn = df[(df['TenureGroup'] == tg) & (df['Churn'] == 'Yes')].shape[0]
    tg_total = tenure_totals[tg]
    tg_rate = tg_churn / tg_total * 100
    print(f"    Tenure {tg:<10} : Churn Rate = {tg_rate:.1f}% | Total = {tg_total:,} (Churned = {tg_churn:,})")

print("\n" + "-"*70)
print("  5. CORE SUPPORT ADD-ON SERVICES vs CHURN")
print("-"*70)
for s in services:
    s_yes_total = df[df[s] == 'Yes'].shape[0]
    s_yes_churn = df[(df[s] == 'Yes') & (df['Churn'] == 'Yes')].shape[0]
    s_yes_rate = s_yes_churn / s_yes_total * 100 if s_yes_total > 0 else 0
    
    s_no_total = df[df[s] == 'No'].shape[0]
    s_no_churn = df[(df[s] == 'No') & (df['Churn'] == 'Yes')].shape[0]
    s_no_rate = s_no_churn / s_no_total * 100 if s_no_total > 0 else 0
    
    print(f"    {s:<18} -> Subscribed Churn = {s_yes_rate:.1f}% | Not Subscribed Churn = {s_no_rate:.1f}%")

print("\n" + "-"*70)
print("  6. DEMOGRAPHIC GROUPS HIGHLIGHTS")
print("-"*70)
gender_totals = df.groupby('gender').size()
for g in gender_totals.index:
    g_churn = df[(df['gender'] == g) & (df['Churn'] == 'Yes')].shape[0]
    g_total = gender_totals[g]
    g_rate = g_churn / g_total * 100
    print(f"    Gender {g:<8} : Churn Rate = {g_rate:.1f}% | Total = {g_total:,}")

print("")
senior_totals = df.groupby('SeniorCitizen_Label').size()
for sr in ['No', 'Yes']:
    sr_churn = df[(df['SeniorCitizen_Label'] == sr) & (df['Churn'] == 'Yes')].shape[0]
    sr_total = senior_totals[sr]
    sr_rate = sr_churn / sr_total * 100
    print(f"    Senior Citizen {sr:<3} : Churn Rate = {sr_rate:.1f}% | Total = {sr_total:,}")

print("\n" + "-"*70)
print("  7. FINANCIAL IMPACT SUMMARY")
print("-"*70)
churned_monthly = df[df['Churn'] == 'Yes']['MonthlyCharges'].sum()
churned_total_lost = df[df['Churn'] == 'Yes']['TotalCharges'].sum()
print(f"    Avg Monthly Charge for Churned Customers : ${df[df['Churn'] == 'Yes']['MonthlyCharges'].mean():.2f}")
print(f"    Avg Monthly Charge for Retained Customers: ${df[df['Churn'] == 'No']['MonthlyCharges'].mean():.2f}")
print(f"    Total Monthly Revenue Lost from Churn    : ${churned_monthly:,.2f} / month")
print(f"    Estimated Total TotalCharges Revenue Lost : ${churned_total_lost:,.2f}")

print("\n" + "="*70)
print("  Images saved to: " + IMG_DIR)
print("  All analysis compiled successfully!")
print("="*70)
