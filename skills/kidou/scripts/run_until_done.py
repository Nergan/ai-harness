import argparse
import pathlib
import subprocess
import threading
import time


def main():
    parser = argparse.ArgumentParser(
        description="Start the server through Kidou in the current folder, wait for Done, then send stop.")
    parser.add_argument("--java", default="java", help="path to the Java that the Minecraft version needs")
    parser.add_argument("--memory", default="4G")
    parser.add_argument("--log", default="kidou-run.log", help="file for the full output")
    parser.add_argument("--timeout", type=int, default=1800, help="seconds to wait for Done")
    parser.add_argument("--keep", type=int, default=10, help="seconds to keep the server up after Done")
    args = parser.parse_args()

    process = subprocess.Popen([args.java, f"-Xmx{args.memory}", "-jar", "kidou.jar", "nogui"],
                               stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    lines = []

    def read():
        for raw in iter(process.stdout.readline, b""):
            lines.append(raw.decode("utf-8", "replace").rstrip())

    threading.Thread(target=read, daemon=True).start()
    deadline = time.time() + args.timeout
    while time.time() < deadline and process.poll() is None and not any("Done (" in line for line in lines):
        time.sleep(1)
    done = any("Done (" in line for line in lines)
    if done:
        time.sleep(args.keep)
    if process.poll() is None:
        process.stdin.write(b"stop\n")
        process.stdin.flush()
        try:
            process.wait(240)
        except subprocess.TimeoutExpired:
            process.kill()
    time.sleep(1)
    pathlib.Path(args.log).write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"done={done} exit={process.returncode} lines={len(lines)} log={args.log}")


if __name__ == "__main__":
    main()
