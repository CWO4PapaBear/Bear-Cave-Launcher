import unittest
from contextlib import ExitStack
from unittest.mock import patch
from test_connection import test_directory
from test_play_flow import ImmediateThread
from launcher.app import Application


class ItemCacheFlowTests(unittest.TestCase):
    def test_skip_play_refreshes_but_connection_only_does_not(self):
        for env in ('cloud','development'):
            for action in ('play','connection','item-cache'):
                with self.subTest(env=env,action=action),test_directory() as root,ExitStack() as stack:
                    (root/'Ascension.exe').write_bytes(b'fixture')
                    app=Application(root/'settings');app.channel='area52';app.client=str(root)
                    app.skip_client_updates=True;app.environment=env
                    stack.enter_context(patch('launcher.app.threading.Thread',ImmediateThread))
                    stack.enter_context(patch('launcher.app.updater.ensure_closed'))
                    stack.enter_context(patch.object(app,'configure_realm'))
                    stack.enter_context(patch('launcher.selfupdate.startup',return_value=False))
                    stack.enter_context(patch('launcher.app.updater.latest',side_effect=AssertionError('Client download')))
                    refresh=stack.enter_context(patch('launcher.app.item_cache.prepare',return_value=2))
                    launch=stack.enter_context(patch('launcher.app.subprocess.Popen'))
                    app.start(action)
                    self.assertEqual(app.error,'')
                    self.assertEqual(refresh.call_count,int(action!='connection'))
                    self.assertEqual(launch.call_count,int(action=='play'))
                    if refresh.called:
                        self.assertEqual(refresh.call_args.args[3],env)
                        self.assertEqual(refresh.call_args.kwargs.get('manual',False),action=='item-cache')

    def test_refresh_error_prevents_launch(self):
        with test_directory() as root:
            (root/'Ascension.exe').write_bytes(b'fixture')
            app=Application(root/'settings');app.channel='area52';app.client=str(root);app.skip_client_updates=True
            with patch('launcher.app.threading.Thread',ImmediateThread),patch('launcher.app.updater.ensure_closed'),patch.object(app,'configure_realm'),patch('launcher.selfupdate.startup',return_value=False),patch('launcher.app.item_cache.prepare',side_effect=OSError('Cache locked')),patch('launcher.app.subprocess.Popen') as launch:
                app.start('play')
                self.assertIn('Cache locked',app.error);launch.assert_not_called()

    def test_manual_rejects_ptr(self):
        with test_directory() as root:
            app=Application(root/'settings')
            with self.assertRaisesRegex(ValueError,'Area 52'):app.start('item-cache')
