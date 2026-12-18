import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from launcher import item_cache


class ItemCacheTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)/'client'
        self.state = Path(self.temp.name)/'state'
        self.state.mkdir()
        self.folder = self.root/'Cache/WDB/enUS/Area 52 - Free-Pick'
        self.folder.mkdir(parents=True)
        self.file = self.folder/'itemcache.wdb'
        self.file.write_bytes(b'old items')
        (self.folder/'creaturecache.wdb').write_bytes(b'keep')

    def refresh(self, environment='development', revision=1, manual=False, guard=lambda: None):
        return item_cache.refresh(self.root, self.state, environment, revision, manual=manual, guard=guard)

    def test_initial_revision_repeat_change_and_switch(self):
        self.assertEqual(self.refresh(), 1)
        self.assertFalse(self.file.exists())
        self.file.write_bytes(b'new items')
        self.assertEqual(self.refresh(), 0)
        self.assertEqual(self.file.read_bytes(), b'new items')
        self.assertEqual(self.refresh(revision=2), 1)
        self.file.write_bytes(b'development data')
        self.assertEqual(self.refresh('cloud', 1), 1)
        self.file.write_bytes(b'cloud data')
        self.assertEqual(self.refresh('development', 2), 1)
        self.assertEqual((self.folder/'creaturecache.wdb').read_bytes(), b'keep')
        self.assertTrue(any(p.read_bytes()==b'old items' for p in self.state.rglob('itemcache.wdb')))

    def test_manual_no_download_and_all_item_caches(self):
        for name in item_cache.FILES:
            (self.root/'Cache/WDB/enUS'/name).write_bytes(b'global')
        other=self.root/'Cache/WDB/enUS/Other Realm';other.mkdir()
        (other/'itemcache.wdb').write_bytes(b'other')
        self.assertEqual(self.refresh(manual=True),4)
        self.assertEqual((other/'itemcache.wdb').read_bytes(),b'other')

    def test_running_game_leaves_everything(self):
        def guard():raise RuntimeError('Game open')
        with self.assertRaisesRegex(RuntimeError,'Game open'):self.refresh(guard=guard)
        self.assertEqual(self.file.read_bytes(),b'old items')
        self.assertFalse((self.state/'item-cache.json').exists())

    def test_failure_rolls_back_and_does_not_acknowledge(self):
        second=self.folder/'itemnamecache.wdb';second.write_bytes(b'names')
        unlink=Path.unlink
        def fail(path,*args,**kwargs):
            if path==second:raise OSError('fixture')
            return unlink(path,*args,**kwargs)
        with patch.object(Path,'unlink',fail),self.assertRaises(OSError):self.refresh()
        self.assertEqual(self.file.read_bytes(),b'old items')
        self.assertEqual(second.read_bytes(),b'names')
        self.assertFalse((self.state/'item-cache.json').exists())

    def test_bad_revision_and_symlink(self):
        for bad in (True,0,-1,'2'):
            with self.assertRaises(ValueError):self.refresh(revision=bad)
        with patch('launcher.item_cache.safe_path',side_effect=ValueError('Linked path')):
            with self.assertRaises(ValueError):self.refresh()
        self.assertTrue(self.file.exists())

    def test_remote_revision_validation_and_offline_fallback(self):
        resources=Path(self.temp.name)/'resources';(resources/'config').mkdir(parents=True)
        (resources/'config/item-cache.json').write_text('{"cloud":1,"development":3}')
        with patch('launcher.item_cache.remote_revision',return_value=4):
            self.assertEqual(item_cache.revision(resources,self.state,'cloud'),4)
        with patch('launcher.item_cache.remote_revision',side_effect=OSError('offline')):
            self.assertEqual(item_cache.revision(resources,self.state,'cloud'),4)
            self.assertEqual(item_cache.revision(resources,self.state,'development'),3)
        with patch('launcher.item_cache.remote_revision',return_value=2):
            self.assertEqual(item_cache.revision(resources,self.state,'cloud'),4)

if __name__=='__main__':unittest.main()
