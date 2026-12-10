import psutil
import torch
import json


def get_system_metrics():

    memory = psutil.virtual_memory()

    metrics = {
        "cpu_usage": psutil.cpu_percent(interval=1),
        "ram_usage": memory.percent,
        "available_ram_gb": round(
            memory.available / 1024**3, 2
        ),
        "cuda_available": torch.cuda.is_available()
    }

    if torch.cuda.is_available():

        metrics["gpu_name"] = (
            torch.cuda.get_device_name(0)
        )

        metrics["gpu_allocated_mb"] = round(
            torch.cuda.memory_allocated(0) / 1024**2,
            2
        )

    return metrics


if __name__ == "__main__":

    print(json.dumps(get_system_metrics(), indent=4))