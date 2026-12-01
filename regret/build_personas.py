"""Build 14-attribute demographic personas from Twin-2K-500 wave 1 (columns Q11-Q24).
Usage: python3 -I build_personas.py <wave_1_labels_anonymized.csv> <out.json>"""
import sys, json
import pandas as pd
LAB = {"Q11": "Region", "Q12": "Sex assigned at birth", "Q13": "Age group", "Q14": "Education",
       "Q15": "Race or origin", "Q16": "US citizen", "Q17": "Marital status", "Q18": "Religion",
       "Q19": "Religious service attendance", "Q20": "Party identification", "Q21": "Family income",
       "Q22": "Political views", "Q23": "Household size", "Q24": "Employment status"}
d = pd.read_csv(sys.argv[1], low_memory=False)
# the first data row of the labels file holds the question text, not a respondent
d = d[d["TWIN_ID"].astype(str).str.fullmatch(r"\d+")].copy()
out = []
for _, r in d.iterrows():
    if any(pd.isna(r[c]) for c in LAB):
        continue
    out.append("\n".join(f"- {LAB[c]}: {str(r[c]).split(' (')[0].strip()}" for c in LAB))
json.dump(out, open(sys.argv[2], "w"))
print(len(out), "personas; example:\n" + out[0])
