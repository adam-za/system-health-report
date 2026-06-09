import os
import psutil
import platform
from datetime import datetime
# import required modules.
# pip install -r required.txt before continuing.

def bytes_to_gbytes(b):
    return round(b / (1024**3), 2) # convert bytes to gigabytes.

def gen_report():
    lines = []

    def add(text=""):
        lines.append(text)

    # basic system info.
    add ("-" * 55)
    add(f"SYSTEM HEALTH REPORT")
    add(datetime.now().strftime('%Y-%m-%d %H:%M:%S')) # date and time for report.
    add(f"  HOSTNAME: {platform.node()}")
    add(f"  OPERATING SYSTEM: {platform.system()} {platform.release()}")
    add ("-" * 55)

    # relevant CPU info.
    add("\n[ CPU ]\n")
    add(f"  BASIC USAGE: {psutil.cpu_percent(interval=1)}%")
    add(f"  PHYSICAL CORES: {psutil.cpu_count(logical=False)}")
    add(f"  LOGICAL CORES: {psutil.cpu_count()}")
    cpuFreq = psutil.cpu_freq()
    add(f"  CURRENT CLOCK SPEED: {cpuFreq.current:.0f} MHz")
    add(f"  MAX CLOCK SPEED: {cpuFreq.max:.0f} MHz\n")

    # relevant RAM info.
    add ("-" * 55)
    systemMemory = psutil.virtual_memory()
    add("\n[ SYSTEM MEMORY ]\n")
    add(f"  TOTAL MEMORY: {bytes_to_gbytes(systemMemory.total)}GB")
    add(f"  MEMORY USAGE: {bytes_to_gbytes(systemMemory.used)}GB")
    add(f"                {systemMemory.percent}%")
    add(f"  MEMORY AVAILABLE: {bytes_to_gbytes(systemMemory.available)}GB\n")
    if systemMemory.percent > 85: 
        add("CAUTION: MEMORY USAGE IS HIGH!!!\n") # possibly caused by memory leak or other issue.

    # relevant storage info.
    add ("-" * 55)
    add("\n[ SYSTEM STORAGE ]\n")
    for p in psutil.disk_partitions():
        try:
            diskUsage = psutil.disk_usage(p.mountpoint)
            add(f"{p.device} {p.fstype}")
            add(f"  DISK SIZE: {bytes_to_gbytes(diskUsage.total)}GB")
            add(f"  USED: {bytes_to_gbytes(diskUsage.used)}GB")
            add(f"        {diskUsage.percent}%")
            add(f"  AVAILABLE: {bytes_to_gbytes(diskUsage.free)}GB\n")
            if diskUsage.percent > 80:
                add(f"CAUTION: DISK NEARLY FULL!!!\n") # important system functions such as backups may fail.
        except PermissionError:
            pass

    # relevant networking info.
    add ("-" * 55)
    add("\n[ NETWORK ]\n")
    for iface, addrs in psutil.net_if_addrs().items():
        for addr in addrs:
            if addr.family.name == "AF_INET":
                add(f"  {iface:<20} {addr.address}")
    add("\n")

    # system uptime info.
    add ("-" * 55)
    add("\n[ SYSTEM UPTIME ]\n")
    lastBoot = datetime.fromtimestamp(psutil.boot_time())
    sysUptime = datetime.now() - lastBoot
    add(f"  LAST BOOT: {lastBoot.strftime('%Y-%m-%d %H:%M:%S')}")
    add(f"  SYSTEM UPTIME: {sysUptime.days} DAYS, {sysUptime.seconds // 3600} HOURS, {(sysUptime.seconds % 3600) // 60} MINUTES \n")
    add ("-" * 55)

    completedReport = "\n".join(lines) # compile recorded info.

    print(completedReport) # print to terminal for quick inspection.

    reportFilename = f"sys_health_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    with open(reportFilename, "w") as f:
        f.write(completedReport)
    print(f"\nReport saved as: {reportFilename}")

gen_report()