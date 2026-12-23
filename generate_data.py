"""Generate reproducible synthetic retail sales data and a portable dashboard."""
import csv, json, random, calendar, datetime as dt
from pathlib import Path
from decimal import Decimal
from collections import Counter
ROOT=Path(__file__).resolve().parent
DATA=ROOT/'data'; DATA.mkdir(exist_ok=True)
rng=random.Random(42)
products=[('P01','Laptop stand','Accessories',32,13),('P02','USB-C hub','Accessories',45,20),('P03','Wireless mouse','Accessories',24,9),('P04','Desk lamp','Office',58,26),('P05','Document tray','Office',18,8),('P06','Desk mat','Office',29,12),('P07','Notebook set','Stationery',12,4),('P08','Planner','Stationery',19,7),('P09','Pen set','Stationery',15,5)]
regions=[('R01','North'),('R02','Central'),('R03','South'),('R04','West')]
channels=['Online','Retail','Wholesale']
def write(name,headers,rows):
    with (DATA/name).open('w',encoding='utf-8-sig',newline='') as f:
        wr=csv.writer(f); wr.writerow(headers); wr.writerows(rows)
write('DimProduct.csv',['ProductID','Product','Category'],[p[:3] for p in products]);write('DimRegion.csv',['RegionID','Region'],regions)
dates=[]
for n in range(365):
    d=dt.date(2025,1,1)+dt.timedelta(days=n);dates.append([d.isoformat(),d.year,d.month,calendar.month_abbr[d.month],f'{d.year}-{d.month:02d}'])
write('DimDate.csv',['Date','Year','MonthNumber','Month','YearMonth'],dates)
rows=[];view=[];revenue=Decimal(0);cost=Decimal(0)
for i in range(1200):
    # Mild seasonality: demand rises into the fourth quarter.
    month=rng.choices(range(1,13),weights=[7,7,8,8,9,9,9,10,10,11,13,15])[0]
    date=dt.date(2025,month,rng.randint(1,calendar.monthrange(2025,month)[1])).isoformat()
    p=rng.choice(products);r=rng.choices(regions,weights=[31,37,17,15])[0];ch=rng.choices(channels,weights=[50,35,15])[0]
    qty=rng.randint(3,12) if ch=='Wholesale' else rng.randint(1,4)
    discount=rng.choice([0,0,0,5,10,15])
    net=Decimal(qty*p[3])*(Decimal(100-discount)/100);c=Decimal(qty*p[4]);revenue+=net;cost+=c
    rows.append([f'O{i+1:05d}',date,p[0],r[0],ch,qty,p[3],p[4],f'{discount/100:.2f}'])
    view.append([date,p[1],p[2],r[1],ch,qty,float(net),float(c)])
write('FactSales.csv',['OrderID','Date','ProductID','RegionID','Channel','Quantity','UnitPrice','UnitCost','Discount'],rows)
assert len({r[0] for r in rows})==1200
assert all(r[1] in {d[0] for d in dates} and r[2] in {p[0] for p in products} and r[3] in {v[0] for v in regions} for r in rows)
metrics={'orders':len(rows),'units':sum(r[5] for r in rows),'net_sales_usd':float(revenue),'cost_usd':float(cost),'gross_profit_usd':float(revenue-cost),'gross_margin_pct':float((revenue-cost)/revenue*100)}
(ROOT/'expected-results.json').write_text(json.dumps(metrics,indent=2)+'\n')
html=(ROOT/'dashboard-template.html').read_text(encoding='utf-8').replace('__DATA__',json.dumps(view,separators=(',',':')))
(ROOT/'SalesPulse-preview.html').write_text(html,encoding='utf-8');print(metrics)
