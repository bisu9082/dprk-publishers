import json,urllib.request,time,pandas as pd
B="https://api.openalex.org/works?filter="
def get(u):
    for i in range(4):
        try: return json.load(urllib.request.urlopen(u,timeout=30))
        except Exception as e: time.sleep(2)
rows=[]
for c in ['KP','IR','CU','SY']:
    for y in range(2015,2027):
        f=f"authorships.countries:{c},publication_year:{y},type:article"
        tot=get(B+f)['meta']['count']
        g=get(B+f+"&group_by=primary_location.source.host_organization_lineage")['group_by']
        for x in g: rows.append((c,y,tot,x['key'],x['key_display_name'],x['count']))
        time.sleep(0.2)
pd.DataFrame(rows,columns=['country','year','total','pub_id','pub','n']).to_csv('data/oa_country_pub.csv',index=False)
