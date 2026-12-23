import json,urllib.request,time,pandas as pd,calendar
B="https://api.openalex.org/works?per_page=1&filter="
def cnt(f):
    for i in range(5):
        try: return json.load(urllib.request.urlopen(B+f,timeout=40))['meta']['count']
        except Exception: time.sleep(3)
rows=[]
for c in ['KP','IR','CU','SY']:
    for y in range(2021,2027):
        for m in range(1,13):
            if (y,m)>(2026,11): break
            a=f"{y}-{m:02d}-01"; b=f"{y}-{m:02d}-{calendar.monthrange(y,m)[1]}"
            f=f"authorships.countries:{c},type:article,from_publication_date:{a},to_publication_date:{b}"
            rows.append((c,y,m,cnt(f),cnt(f+",primary_location.source.host_organization_lineage:P4310320990")))
pd.DataFrame(rows,columns=['country','year','month','total','els']).to_csv('data/oa_month.csv',index=False)
