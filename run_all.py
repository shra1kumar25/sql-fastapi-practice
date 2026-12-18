
import os
import subprocess

PORTS = [8001, 8002, 8003, 8004, 8005]
processes = []

try:
    for port in PORTS:
        env = os.environ.copy()
        env["APP_PORT"] = str(port)

        process = subprocess.Popen(
            [
                f".venv-{port}/bin/uvicorn",
                f"instances.app_{port}:app",
                "--host", "127.0.0.1",
                "--port", str(port)
            ],
            env=env
        )

        processes.append(process)
        print(f"Started FastAPI on port {port}")

    print("\nAll five FastAPI instances are running.")
    print("Press CTRL+C to stop all servers.")

    for process in processes:
        process.wait()

except KeyboardInterrupt:
    print("\nStopping all FastAPI instances...")

finally:
    for process in processes:
        process.terminate()

    for process in processes:
        process.wait()

    print("All servers stopped.")
