import sys,tempfile,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from common import REQUIRED,norm,read_jsonl,write_jsonl
class DatasetTests(unittest.TestCase):
 def test_unicode_text(self): self.assertEqual(norm('Ka ktien Khasi'),'Ka ktien Khasi')
 def test_jsonl_roundtrip(self):
  row={'id':'KHEN_000001','khasi':'Kumno phi long?','english':'How are you?'}
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/'x.jsonl'; write_jsonl(p,[row]); self.assertEqual(read_jsonl(p),[row])
 def test_empty_jsonl(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/'x.jsonl'; p.write_text('',encoding='utf-8'); self.assertEqual(read_jsonl(p),[])
 def test_schema_fields(self): self.assertTrue({'khasi','english','source_id'}<=REQUIRED)
if __name__=='__main__': unittest.main()
