import runpy, tempfile, unittest, json
from pathlib import Path
from xml.etree import ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
class Install(unittest.TestCase):
    def setUp(self):
        temp=tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.base=Path(temp.name)
        self.api=runpy.run_path(str(ROOT/'scripts/manage.py'))
        self.m=self.api['META']
        self.settings=self.api['checked'](self.api['load'](self.api['DEFAULT']))
        self.mods=self.base/self.m['mods']
        self.mods.mkdir()
        self.target=self.mods/self.m['folder']
        self.friend=self.mods/'another-mod'
        self.friend.mkdir()
        (self.friend/'test').write_text('keep')
        if 'markers' in self.m:
            for path,data in zip(self.m['markers'],['<ModMetaData><packageId>Ludeon.RimWorld</packageId></ModMetaData>','1.7.5041']):
                self.api['write'](self.base/path,data)
    def apply(self,settings=None,remove=False):
        self.api['deploy'](self.base,self.settings if settings is None else settings,remove)
    def test_install_upgrade_remove(self):
        self.apply()
        self.apply()
        self.api['owned'](self.target)
        for f in self.target.rglob('*.xml'):ET.parse(f)
        marker=self.target/self.m['identity']
        self.assertTrue(marker.is_file())
        changed=dict(self.settings)
        key=next(iter(changed))
        changed[key]=False
        self.apply(changed)
        self.assertTrue(list((self.base/'.mod-backups').rglob(self.m['identity'])))
        self.apply(remove=True)
        self.apply(remove=True)
        self.assertFalse(self.target.exists())
        self.assertEqual((self.friend/'test').read_text(),'keep')
    def test_added_files(self):
        self.apply()
        f=self.target/'mine'
        f.write_text('preserve')
        with self.assertRaises(ValueError):self.apply(remove=True)
        self.assertEqual(f.read_text(),'preserve')
    def test_unowned_and_conflicting_copy(self):
        self.target.mkdir()
        with self.assertRaises(ValueError):self.apply()
        self.target.rmdir()
        self.api['write'](self.friend/self.m['identity'],self.m['unique'])
        with self.assertRaises(ValueError):self.apply()
    def test_bad_config(self):
        check=self.api['checked']
        with self.assertRaises(ValueError):check({'typo':True})
        for key in self.settings:
            with self.assertRaises(ValueError):check({key:-10000})
    def test_all_tracks_off(self):
        off={k:(False if type(v)==bool else v) for k,v in self.settings.items()}
        with self.assertRaises(ValueError):self.apply(off)
        self.assertFalse(self.target.exists())
    def test_default_payload(self):
        self.apply()
        self.payload()


    def payload(self):
        items=ET.parse(self.target/'Config/items.xml').findall('append/item')
        recipes=ET.parse(self.target/'Config/recipes.xml').findall('append/recipe')
        self.assertEqual(len(items),6)
        self.assertEqual([x.get('name') for x in items],[x.get('name') for x in recipes])
        self.assertTrue(all(x.get('count')=='2' for x in recipes))
