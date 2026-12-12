import shutil
import subprocess
from pathlib import Path

root = Path.cwd()

# Create .env from the example (the .env itself is git-ignored)
env_example = root / ".env.example"
env_file = root / ".env"
if env_example.exists() and not env_file.exists():
    shutil.copyfile(env_example, env_file)

# Initialize a git repository
if shutil.which("git"):
    subprocess.run(["git", "init", "-q", "-b", "main"], cwd=root, check=False)
