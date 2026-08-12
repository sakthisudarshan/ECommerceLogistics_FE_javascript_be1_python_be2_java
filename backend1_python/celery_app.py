from __future__ import print_function
import json,os
try:
 from BaseHTTPServer import BaseHTTPRequestHandler,HTTPServer
 from urllib2 import Request,urlopen
except ImportError:
 from http.server import BaseHTTPRequestHandler,HTTPServer
 from urllib.request import Request,urlopen
URL=os.environ.get('BACKEND2_URL','http://127.0.0.1:5002')+'/api/routes/plan'
def fulfill(order):
 response=urlopen(Request(URL,json.dumps(order).encode('utf-8'),{'Content-Type':'application/json'}),timeout=5)
 try:route=json.loads(response.read().decode('utf-8'))
 finally:response.close()
 return {'order_id':order.get('order_id'),'warehouse':order.get('warehouse','BLR-01'),'fulfillment_status':'ALLOCATED','shipment_status':'READY_FOR_CARRIER','route':route}
class Handler(BaseHTTPRequestHandler):
 def reply(self,status,value):
  body=json.dumps(value).encode('utf-8');self.send_response(status);self.send_header('Content-Type','application/json');self.send_header('Content-Length',str(len(body)));self.end_headers();self.wfile.write(body)
 def do_GET(self):self.reply(200,{'status':'ok','service':'backend1'}) if self.path=='/health' else self.reply(404,{'error':'not found'})
 def do_POST(self):
  if self.path!='/api/orders/fulfill':return self.reply(404,{'error':'not found'})
  try:self.reply(200,fulfill(json.loads(self.rfile.read(int(self.headers.get('Content-Length','0'))).decode('utf-8'))))
  except Exception as error:self.reply(502,{'error':str(error)})
if __name__=='__main__':HTTPServer(('0.0.0.0',5001),Handler).serve_forever()
