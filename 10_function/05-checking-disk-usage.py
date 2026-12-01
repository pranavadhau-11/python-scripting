import shutil

def disk_usage():
    usage=shutil.disk_usage("/")

    print("total", usage.total)
    print("Used",usage.used)
    print("Free:",usage.free)

disk_usage()