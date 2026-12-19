# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv
r={int(x['year']):x for x in csv.DictReader(open('data/canada-wildfires.csv'))}
m=lambda a,b,k: sum(int(r[y][k]) for y in range(a,b+1))/(b-a+1)
print('2023', r[2023]['hectares'], '2025', r[2025]['hectares'], 'next', sorted((int(x['hectares']),y) for y,x in r.items())[-4:])
print('1996-2025 avg ha', m(1996,2025,'hectares'), '1980s fires/ha', m(1980,1989,'fires'), m(1980,1989,'hectares'), '2016-25', m(2016,2025,'fires'), m(2016,2025,'hectares'))
T=lambda k: sum(int(x[k]) for x in r.values())
print('large share fires', T('large_fires')/T('fires'), 'area', T('large_fire_hectares')/T('hectares'))
print('largest fire', max((int(x['largest_fire_hectares']),y) for y,x in r.items()), r[2023]['largest_fire_hectares'], 'nbac 2023', r[2023]['nbac_hectares'])
c=list(csv.DictReader(open('data/by-cause.csv'))); S=lambda k: sum(int(x[k]) for x in c)
print('human share of fires', S('human_fires')/(S('human_fires')+S('natural_fires')+S('undetermined_fires')), 'natural share of area', S('natural_hectares')/(S('human_hectares')+S('natural_hectares')+S('undetermined_hectares')))
PY
```

Expected: 2023 17,606,547 ha; 2025 8,707,253; previous record 1989 7,597,267. 1996-2025 average 3,108,640 ha (the workbook's own 30-year average row: 3,108,639.6). 1980s: 8,743 fires and 2,746,267 ha a year; 2016-2025: 5,736 fires and 4,658,308 ha (the workbook's 10-year average row: 5,736.4 and 4,658,307). Large fires 4.8% of fires, 98.9% of area. Largest fire 1,050,000 ha in 1995; 2023's largest 885,388. NBAC 2023 14,796,428. Since 1970, human-caused 52.7% of fires; natural 87.1% of area.
