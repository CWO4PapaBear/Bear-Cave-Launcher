import unittest
from unittest.mock import patch
from types import SimpleNamespace
from test_connection import test_directory
import test_fullclient as f
from launcher import updater

class SpaceTests(unittest.TestCase):
    def test_resume(self):
        with test_directory() as root:
            m,p=f.fixture()
            f.FullClientTests().client(root,m)
            calls=[]
            def download(url,target,**kw):
                calls.append(url)
                if len(calls)==4:raise OSError('offline')
                target.write_bytes(p[url])
            def install(mode):
                return updater.install(root,m,channel='area52',guard=lambda:None,download=download,low_space=mode)
            with self.assertRaises(OSError):install(True)
            marker=updater.state_path(root)/'rolling.json'
            self.assertTrue(marker.exists())
            self.assertFalse(list(root.glob('.area52-update-*')))
            import json
            work=root/('.area52-update-'+json.loads(marker.read_text())['transaction'])
            work.mkdir()
            (work/'replacement.tmp').write_bytes(b'interrupted')
            previous=calls[:2]
            calls.clear()
            def finish(url,target,**kw):
                calls.append(url)
                target.write_bytes(p[url])
            download=finish
            install(False)
            self.assertFalse(marker.exists())
            self.assertFalse(set(previous)&set(calls))
            self.assertEqual((root/'WTF/Config.wtf').read_bytes(),b'personal')

    def test_chunk_reuse_and_limit(self):
        with test_directory() as root:
            m,p=f.fixture()
            f.FullClientTests().client(root,m)
            for part in m['components']:
                (root/part['files'][0]['path']).write_bytes(p[part['chunks'][0]['url']]+b'x'*part['chunks'][1]['bytes'])
            calls=[]
            def download(url,target,**kw):
                calls.append(url)
                self.assertLessEqual(len(list(target.parent.iterdir())),1)
                target.write_bytes(p[url])
            with patch('launcher.updater.shutil.disk_usage',return_value=SimpleNamespace(free=128*1024**2+120)):
                with self.assertRaisesRegex(RuntimeError,'free space'):
                    updater.install(root,m,channel='area52',guard=lambda:None,download=download)
                updater.install(root,m,channel='area52',guard=lambda:None,download=download,low_space=True)
            self.assertEqual(len(calls),4)
            self.assertTrue(all(x.endswith('001.bin') for x in calls))

    def test_corruption(self):
        with test_directory() as root:
            m,p=f.fixture()
            f.FullClientTests().client(root,m)
            def bad(url,target,**kw):target.write_bytes(b'x'*len(p[url]))
            with self.assertRaisesRegex(ValueError,'checksum'):
                updater.install(root,m,channel='area52',guard=lambda:None,download=bad,low_space=True)
            for row in m['baseline']:self.assertEqual((root/row['path']).read_bytes(),b'old')

    def test_quarantine_extra_and_preserve_personal_files(self):
        with test_directory() as root:
            m,p=f.fixture()
            f.FullClientTests().client(root,m)
            extra=root/'Data/patch-X.MPQ'
            extra.write_bytes(b'custom')
            def download(url,target,**kw):target.write_bytes(p[url])
            updater.install(root,m,channel='area52',guard=lambda:None,download=download,low_space=True)
            self.assertFalse(extra.exists())
            backups=list(updater.state_path(root).glob('transactions/*/backup/*'))
            self.assertEqual([x.read_bytes() for x in backups],[b'custom'])

    def test_insufficient_space_never_starts(self):
        with test_directory() as root:
            m,p=f.fixture()
            f.FullClientTests().client(root,m)
            with patch('launcher.updater.shutil.disk_usage',return_value=SimpleNamespace(free=128*1024**2)):
                with self.assertRaisesRegex(RuntimeError,'Low-space repair needs'):
                    updater.install(root,m,channel='area52',guard=lambda:None,download=lambda *a,**kw:self.fail(),low_space=True)
            self.assertFalse((updater.state_path(root)/'rolling.json').exists())
