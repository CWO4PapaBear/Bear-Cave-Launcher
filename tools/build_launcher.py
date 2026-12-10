"""Build on the target OS; requires pip install pyinstaller==6.22.3."""
from pathlib import Path
import subprocess,sys,shutil,json
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
output = Path(sys.argv[sys.argv.index('--output')+1]).resolve() if '--output' in sys.argv else root/'dist'
output.mkdir(parents=True,exist_ok=True)
from launcher import connection
# Deployment-only file: never commit the real address to source history.
connection_file=root/'connection.json'
if not connection_file.exists():connection_file=root/'local/connection.json'
connection_args=[]
if '--endpoint-migrations' in sys.argv:
    migration_file=Path(sys.argv[sys.argv.index('--endpoint-migrations')+1]).resolve()
    connection.route(migration_file.parent,'area52','example.invalid:3725')
    if migration_file.name!='endpoint-migrations.json':raise ValueError('Unexpected endpoint migration filename')
    connection_args+=['--add-data',str(migration_file)+':.']
if '--unconfigured' not in sys.argv:
    connection.load(root)
    connection_args+=['--add-data',str(connection_file)+':.']
connection_args+=['--add-data',str(root/'config/item-cache.json')+':config']
status_file=root/'config/realm-status.json'
if status_file.exists():connection_args+=['--add-data',str(status_file)+':config']
area52_file=root/'local/connection-area52.json'
if '--area52-local' in sys.argv:
    connection.load(root,'area52')
    connection_args+=['--add-data',str(area52_file)+':.']
subprocess.run([sys.executable,'-m','PyInstaller','--noconfirm','--clean','--onedir',('--console' if '--diagnostic' in sys.argv else '--windowed'),
                '--icon',str(root/'ui/assets/bear-cave-app-icon.ico'),'--name','BearCaveLauncher','--paths',str(root/'tools'),
                '--add-data',str(root/'ui')+':ui',
                '--add-data',str(root/'config/account-discord.json')+':config',*connection_args,'--distpath',str(output/'launcher'),
                '--workpath',str(output/'build'),'--specpath',str(output),str(root/'Launch.py')],cwd=root,check=True)
folder=output/'launcher/BearCaveLauncher'
exe=folder/('BearCaveLauncher.exe'if sys.platform=='win32'else'BearCaveLauncher')
subprocess.run([str(exe),'--self-test'],check=True,timeout=60)
if sys.platform=='win32':
    (folder/'Start Compatibility Mode.cmd').write_text('@echo off\nstart "" "%~dp0BearCaveLauncher.exe" --compatibility\n',encoding='ascii')
from launcher.selfupdate import VERSION,BUILD
(folder/'launcher-version.json').write_text(json.dumps({'version':VERSION,'build':BUILD}))
archive=shutil.make_archive(str(output/('BearCaveLauncher-'+sys.platform)),'zip',root_dir=folder.parent,base_dir=folder.name)
print('Built launcher bundle:',archive)
