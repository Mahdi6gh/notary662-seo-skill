"""Local summary only. Usage: python scripts/gsc.py export.xlsx"""
import sys
from openpyxl import load_workbook
w=load_workbook(sys.argv[1],read_only=True,data_only=True)
def rows(k):
 data=iter(w[k].values)
 if list(next(data))[1:5]!=['Clicks','Impressions','CTR','Position']:
  raise ValueError('Expected English GSC performance export: '+k)
 return [r for r in data if r[0] is not None and r[2]]
def show(key,c,i,p):
 print(key,int(c),int(i),f'{100*c/i:.2f}%',round(p,2),sep=' | ')
a=sorted(rows('Chart'))
print('Period',a[0][0],a[-1][0],len(a))
print('Label | Clicks | Impressions | CTR | Position')
i=sum(r[2] for r in a)
show('Chart',sum(r[1] for r in a),i,sum(r[2]*r[4] for r in a)/i)
for k in ('Devices','Queries','Pages'):
 print(k,'(independent dimensions)')
 for key,c,i,_,p,*rest in sorted(rows(k),key=lambda r:-r[2])[:20]:
  show(str(key).replace('\n',' '),c,i,p)
