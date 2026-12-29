"""Section 5.7: handling cost per call from Korean public data (KRW, Table 5)."""
H=209                          # standard paid hours per month
pers=21_302_950_000            # 2025 executed personnel spending, 120 Dasan (Seoul Shinmun 2026b)
staff=406                      # staff in post, 2025 council report
rate_call=7.9                  # calls handled per agent-hour, Jan-Sep 2026 (Seoul Shinmun 2026a)
m=60/rate_call
agent=pers/staff/12/H/60       # KRW per minute
off=5_950_000/H/60             # average official, 2026 notice
bud,pb=31_973_379_000,19_951_711_000   # 2024 total and personnel budget
tot,bot=6_530_189,1_178_965    # 2024 consultations, chatbot
print("min/call %.2f; annual/agent %.1fM; KRW/min agent %.0f official %.0f"%(m,pers/staff/1e6,agent,off))
print("per call: agent %.0f official %.0f"%(m*agent,m*off))
print("20-30 min: agent %.0f-%.0f official %.0f-%.0f"%(20*agent,30*agent,20*off,30*off))
print("average cost 2024, non-chatbot contacts %d: total %.0f personnel %.0f"%(tot-bot,bud/(tot-bot),pb/(tot-bot)))
print("616 calls: at avg %.0fh %.2fM; at 30min %.0fh %.2fM; phone share vs 9226/day*46d %.3f%%"%(616*m/60,616*m*agent/1e6,308,308*60*agent/1e6,616/(9226*46)*100))
