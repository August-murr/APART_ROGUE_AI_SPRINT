"""Does Adaptive Data keep the label? Compare original completion label with the label word found in enhanced_completion."""
import csv,json,io,re
rows=list(csv.DictReader(io.StringIO(open('/tmp/scratch/adapted.bin',encoding='utf-8').read())))
n=len(rows); filled=[r for r in rows if r['enhanced_completion'].strip()]
def lab(t):
    t=t.lower(); m=('mechanical' in t or 'automated' in t); h='human' in t
    return 'both' if m and h else 'mechanical' if m else 'human' if h else 'none'
import collections
def first(t):
    m=re.search(r'\*\*(human|mechanical|automated)[^*]*\*\*',t[:400],re.I)
    return None if not m else ('human' if m.group(1).lower()=='human' else 'mechanical')
fa=collections.Counter((r['completion'],first(r['enhanced_completion'])) for r in filled)
agree=sum(1 for r in filled if lab(r['enhanced_completion'])==r['completion'])
firstline=sum(1 for r in filled if lab(r['enhanced_completion'][:80])==r['completion'])
out={'first_bold_label_vs_original':{f'{a}->{b}':v for (a,b),v in fa.items()},'rows':n,'with_enhanced_completion':len(filled),'orig_label_counts':{k:sum(1 for r in rows if r['completion']==k) for k in('human','mechanical')},
 'label_word_matches_original (whole completion; ambiguous if both words)':agree,'label_word_in_first_80_chars_matches':firstline,
 'mean_len_orig':sum(len(r['completion']) for r in rows)/n,'mean_len_enh':sum(len(r['enhanced_completion']) for r in filled)/max(1,len(filled)),
 'prompt_changed':sum(1 for r in rows if r['enhanced_prompt'].strip() and r['enhanced_prompt']!=r['prompt'])}
json.dump(out,open('output/results/adaptive_data_retention.json','w'),indent=1); print(out)
print(filled[0]['enhanced_completion'][:600])
