import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
import os

# 1. Data Collection (Extracted from Economic Times)
data = {
    'title': [
        'Why the India AI Impact Summit 2026 matters for leadership, society, and the future of artificial intelligence',
        'Inclusive AI for India in focus at AI Impact Summit 2026 official pre-event hosted by AI4India, Intel and IHFC',
        'AI Impact summit signals Google’s deepening focus on scaling India’s AI startups from pilot to global impact',
        'Building a UPI for AI: inside India’s mission to deliver population-scale impact',
        'AI education dialogue calls for urgent rethink of learning systems in AI era'
    ],
    'publish_date': [
        '2026-01-23',
        '2026-01-24',
        '2026-01-25',
        '2026-01-26',
        '2026-01-21'
    ],
    'short_summary': [
        'Strategic convergence of technology, leadership, and societal intent. Focused on seven chakras of AI impact.',
        'Pre-event hosted by AI4India, Intel, and IIT Delhi focusing on inclusive AI for India and the world.',
        'Focus on scaling AI startups from pilot to global impact with emphasis on trust and infrastructure.',
        'Roadmap for India’s Unified AI Layer vision for population-scale impact, inspired by PM Modi interaction.',
        'Roundtable at Jio Institute on rethinking learning systems in the AI era involving philanthropy and edtech.'
    ],
    'keywords': [
        ['Leadership', 'Society', 'Innovation', 'Governance', 'Enterprise', 'Public Good'],
        ['AI4India', 'Intel', 'IIT Delhi', 'Inclusive AI', 'Collaboration'],
        ['Google', 'Startups', 'Scaling', 'Infrastructure', 'Trust', 'Global Impact'],
        ['UPI for AI', 'PM Modi', 'Population-scale', 'Unified AI Layer', 'Roadmap'],
        ['AI Education', 'Learning Systems', 'Jio Institute', 'Philanthropy', 'EdTech']
    ]
}

# 2. DataFrame Creation
df = pd.DataFrame(data)
df['publish_date'] = pd.to_datetime(df['publish_date'])
print("--- Dataframe ---")
print(df)
df.to_csv('ai_insights_analysis.csv', index=False)

# 3. Generating Graphs

import numpy as np
from PIL import Image

# A) Bar Chart of Keyword Overlap (Flatten keywords and count frequencies)
all_keywords = [kw for sublist in df['keywords'] for kw in sublist]
kw_freq = pd.Series(all_keywords).value_counts()

plt.figure(figsize=(12, 6))
sns.barplot(x=kw_freq.index, y=kw_freq.values, hue=kw_freq.index, palette='viridis', legend=False)
plt.title('Keyword Frequency Across Top 5 AI Insights Articles')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('keyword_frequency.png')
print("\n[✔] Bar chart saved as keyword_frequency.png")

# B) Timeline Chart
plt.figure(figsize=(10, 4))
df_sorted = df.sort_values('publish_date')
plt.plot(df_sorted['publish_date'], range(1, 6), marker='o', linestyle='-', color='b')
for i, txt in enumerate(df_sorted['title']):
    # Shorten title for timeline
    short_title = txt[:30] + '...'
    plt.annotate(short_title, (df_sorted['publish_date'].iloc[i], i+1.1), fontsize=8)

plt.title('Article Publication Timeline (Jan 2026)')
plt.xlabel('Date')
plt.yticks([])
plt.grid(True, axis='x', linestyle='--')
plt.tight_layout()
plt.savefig('article_timeline.png')
print("[✔] Timeline chart saved as article_timeline.png")

# C) WordCloud from Summaries
all_summaries = " ".join(df['short_summary'])
wordcloud_obj = WordCloud(width=800, height=400, background_color='white').generate(all_summaries)

# Convert WordCloud to a numpy array manually to avoid asarray(copy=...) error
wc_image = wordcloud_obj.to_image()
wc_array = np.array(wc_image)

plt.figure(figsize=(10, 5))
plt.imshow(wc_array, interpolation='bilinear')
plt.axis('off')
plt.title('WordCloud of Article Summaries')
plt.savefig('summary_wordcloud.png')
print("[✔] WordCloud saved as summary_wordcloud.png")

print("\n--- Process Complete ---")
