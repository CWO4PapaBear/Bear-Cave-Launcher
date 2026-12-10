from launcher.app import main

if __name__ == '__main__':
    import sys
    if '--apply-launcher-update' in sys.argv:
        from launcher.selfupdate import apply
        apply(sys.argv[sys.argv.index('--apply-launcher-update')+1])
    elif '--desktop-smoke-test' in sys.argv:
        from pathlib import Path
        main(Path(sys.argv[sys.argv.index('--desktop-smoke-test')+1]).resolve())
    elif '--status-self-test' in sys.argv:
        from pathlib import Path
        import json
        from launcher.app import ROOT
        from launcher.realm_status import Monitor
        monitor=Monitor(ROOT);monitor.refresh('cloud')
        Path(sys.argv[sys.argv.index('--status-self-test')+1]).write_text(json.dumps(monitor.read('cloud')))
    elif '--self-test' in sys.argv:
        import webview
        import tkinter as tk
        # Validate bundled Tcl/Tk, not merely that Python can import its wrapper.
        native = tk.Tk()
        native.withdraw()
        native.update_idletasks()
        native.destroy()
        from launcher.app import ROOT
        from launcher.updater import REPOSITORY
        assert (ROOT/'ui/preview.html').is_file()
        assert (ROOT/'ui/runtime.js').is_file()
        assert (ROOT/'ui/assets/bear-cave-logo.png').is_file()
        if (ROOT/'connection.json').exists():
            from launcher.connection import load
            load(ROOT)
            from launcher.selftest import connection_check
            connection_check()
        from launcher.selftest import cache_check
        cache_check()
        from launcher import item_cache
        import tempfile, json
        assert json.loads((ROOT/'config/item-cache.json').read_text())['development'] >= 1
        with tempfile.TemporaryDirectory() as scratch:
            from pathlib import Path
            root=Path(scratch)/'client';state=Path(scratch)/'state';state.mkdir()
            folder=root/'Cache/WDB/enUS';folder.mkdir(parents=True)
            cache=folder/'itemcache.wdb';cache.write_bytes(b'fixture')
            assert item_cache.refresh(root,state,'development',1,guard=lambda:None)==1
            cache.write_bytes(b'refreshed')
            assert item_cache.refresh(root,state,'development',1,guard=lambda:None)==0
            assert cache.read_bytes()==b'refreshed'
        if (ROOT/'endpoint-migrations.json').exists():
            import json
            from launcher.connection import route
            for entry in json.loads((ROOT/'endpoint-migrations.json').read_text())['routes']:
                assert route(ROOT,entry['channel'],entry['before'])==entry['after']
                assert route(ROOT,entry['channel'],'127.0.0.1:3725')=='127.0.0.1:3725'
        print('LAUNCHER BUNDLE OK: '+REPOSITORY)
    else:
        try:
            if '--compatibility' in sys.argv:
                from launcher.compatibility import main as compatibility_main
                compatibility_main()
            else:
                main()
        except Exception as error:
            if sys.platform=='win32':
                import ctypes
                ctypes.windll.user32.MessageBoxW(None,'The launcher could not start. Microsoft Edge WebView2 Runtime is required.\n\n'+str(error),'The Bear Cave Launcher',0x10)
            raise
