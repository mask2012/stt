import torch


def check_cuda():
    if not torch.cuda.is_available():
        print("CUDA is not available. Please check your NVIDIA driver installation.")
        return

    print(f"CUDA is available.")
    print(f"PyTorch version: {torch.__version__}")

    # Get CUDA version used by PyTorch
    cuda_version_pytorch = torch.version.cuda
    if cuda_version_pytorch:
        print(f"PyTorch was built with CUDA version: {cuda_version_pytorch}")
    else:
        print("PyTorch was not built with CUDA support.")

    # Get the current CUDA driver version
    try:
        import subprocess

        result = subprocess.run(
            ["nvidia-smi", "--query-gpu=driver_version", "--format=csv,noheader"],
            capture_output=True,
            text=True,
        )
        driver_version = result.stdout.strip()
        print(f"NVIDIA Driver Version: {driver_version}")
    except (FileNotFoundError, Exception) as e:
        print(f"Could not run 'nvidia-smi'. Error: {e}")
        print(
            "Please ensure NVIDIA drivers are installed and 'nvidia-smi' is in your PATH."
        )


if __name__ == "__main__":
    check_cuda()
