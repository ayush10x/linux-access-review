"""Read-only LAB-01 summary. No raw logs, account names or network identifiers."""
import datetime
import json
import platform
import shutil
import subprocess
from pathlib import Path


def read(*args):
    try:
        return subprocess.check_output(args, stderr=subprocess.DEVNULL,
                                       timeout=5, text=True).strip()
    except (OSError, subprocess.SubprocessError):
        return ''


def inventory():
    if platform.system() != 'Linux' or 'ID=ubuntu' not in Path('/etc/os-release').read_text().splitlines():
        raise SystemExit('Run only inside the intended Ubuntu lab guest')
    data = dict(case='NATIVE-01', evidence='LAB-01', host='lab-a',
                role='operator to confirm', method='local read-only inventory',
                utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
                ubuntu=platform.freedesktop_os_release()['VERSION_ID'],
                architecture=platform.machine(), root_bytes=shutil.disk_usage('/').total,
                clock_error='unknown', hardware='confirm separately')
    cpu = read('nproc')
    data['cpu'] = int(cpu) if cpu.isdigit() else 'unknown'
    data['ram_kib'] = int(Path('/proc/meminfo').read_text().splitlines()[0].split()[1])
    sync = read('timedatectl','show','-p','NTPSynchronized','--value')
    data['synchronized'] = sync if sync in ('yes','no') else 'unknown'
    stamp = read('journalctl','-n','1','--no-pager','-o','json','--output-fields=__REALTIME_TIMESTAMP')
    try:
        data['latest_visible_journal_epoch_us'] = int(json.loads(stamp)['__REALTIME_TIMESTAMP'])
    except (ValueError, KeyError, TypeError):
        data['latest_visible_journal_epoch_us'] = 'unknown'
    return data


if __name__ == '__main__':
    print(json.dumps(inventory(),indent=2))
