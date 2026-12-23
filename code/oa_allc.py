import json,urllib.request,time,pandas as pd
B="https://api.openalex.org/works?filter="
def g(f):
    for i in range(5):
        try: return {x['key'].split('/')[-1]:x['count'] for x in json.load(urllib.request.urlopen(B+f+"&group_by=authorships.countries",timeout=60))['group_by']}
        except Exception: time.sleep(3)
rows=[]
for y in range(2015,2027):
    t=g(f"publication_year:{y},type:article"); e=g(f"publication_year:{y},type:article,primary_location.source.host_organization_lineage:P4310320990")
    for c,v in t.items(): rows.append((c,y,v,e.get(c,0)))
pd.DataFrame(rows,columns=['country','year','total','els']).to_csv('data/oa_allc.csv',index=False)
