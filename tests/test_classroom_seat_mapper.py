import importlib.util,tempfile,unittest
from pathlib import Path
spec=importlib.util.spec_from_file_location("tool",Path(__file__).parents[1]/"src/classroom_seat_mapper.py"); tool=importlib.util.module_from_spec(spec); spec.loader.exec_module(tool)
class Tests(unittest.TestCase):
 def test_assigns_once_and_renders_grid(self):
  with tempfile.TemporaryDirectory() as d:
   s=Path(d)/"seats.json"; tool.assign(s,"B3","P-14"); self.assertIn("P-14",tool.render_html(s,3,3));
   with self.assertRaises(ValueError): tool.assign(s,"B3","P-15")
if __name__=="__main__": unittest.main()
