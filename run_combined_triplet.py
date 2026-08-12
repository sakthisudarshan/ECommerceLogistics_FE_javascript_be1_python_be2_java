from __future__ import print_function
import json,sys
try:from urllib.request import Request,urlopen
except ImportError:from urllib2 import Request,urlopen
data={'order_id':'ORD-100','warehouse':'BLR-01','distance_km':850,'weight_kg':12.5}
try:
 result=json.loads(urlopen(Request('http://127.0.0.1:3000/api/orders/fulfill',json.dumps(data).encode('utf-8'),{'Content-Type':'application/json'}),timeout=10).read().decode('utf-8'))
 if result.get('fulfillment_status')!='ALLOCATED' or result.get('route',{}).get('tracking_status')!='LABEL_CREATED':raise RuntimeError(str(result))
 print('VERIFIED: frontend -> fulfillment orchestration -> Java routing workflow')
except Exception as error:print('FAILED: integration workflow: %s'%error);sys.exit(1)
