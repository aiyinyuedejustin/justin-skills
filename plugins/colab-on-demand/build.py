"""Build the portable Colab plugin in an external directory, without secrets."""
import argparse
import io
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from mcp_config import config

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def build(client_id: str, output: Path) -> None:
    mcp = config(client_id)
    output = output.resolve()
    if output == ROOT or ROOT in output.parents or output.suffix != ".zip":
        raise ValueError("Use a new .zip outside the source tree.")
    entries = {
        "plugin.json": (HERE / "plugin.json").read_bytes(),
        "mcp.json": (json.dumps(mcp, indent=2) + "\n").encode(),
    }
    for suffix in ("SKILL.md", "agents/openai.yaml"):
        name = f"skills/use-colab/{suffix}"
        entries[name] = (ROOT / name).read_bytes()
    if json.loads(entries["plugin.json"])["name"] != "colab-on-demand":
        raise ValueError("Unexpected plugin manifest.")
    buffer = io.BytesIO()
    with ZipFile(buffer, "w", compression=ZIP_DEFLATED) as archive:
        for name, data in entries.items():
            archive.writestr(name, data)
    with ZipFile(buffer) as check:
        if check.testzip() is not None or set(check.namelist()) != entries.keys():
            raise ValueError("Invalid archive.")
    with output.open("xb") as stream:
        stream.write(buffer.getvalue())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--client-id", required=True, help="Google Web client ID only")
    parser.add_argument("--output", type=Path, required=True)
    options = parser.parse_args()
    try:
        build(options.client_id, options.output)
    except (OSError, ValueError) as error:
        parser.error(str(error))
