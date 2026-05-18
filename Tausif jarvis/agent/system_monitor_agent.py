import psutil
import GPUtil

class SystemMonitorAgent:

    def get_system_info(self):

        cpu = psutil.cpu_percent()
        ram = psutil.virtual_memory().percent

        gpus = GPUtil.getGPUs()

        gpu_usage = 0

        if gpus:
            gpu_usage = gpus[0].load * 100

        return {
            "cpu": cpu,
            "ram": ram,
            "gpu": gpu_usage
        }